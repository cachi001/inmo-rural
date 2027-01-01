"""Recuperar una tarea no repite su efecto, y la revalidación no frena nada en sombra (C-20)."""

from io import BytesIO
from uuid import UUID, uuid4

import pytest
from PIL import Image
from sqlalchemy import Engine, text
from test_cola import (  # noqa: F401 # las fixtures se usan por su nombre
    Anotar,
    efectos,
    estado,
    pedir,
    tomada,
    trabajador,
    trabajadores,
    vencer,
)

from ensayo import DosAgencias
from inmorural_api.db.grupos import Grupos
from inmorural_api.db.usuarios import TRABAJADOR
from inmorural_comun.almacen import AlmacenNoDisponible, clave_de_la_copia, clave_del_original
from inmorural_comun.base import Grupo
from inmorural_worker import recuperacion
from inmorural_worker.cola import (
    MAXIMO_DE_INTENTOS,
    SEGUNDOS_ANTES_DE_REINTENTAR,
    ResultadoIncierto,
    acceso,
    atender,
    tomar,
)
from inmorural_worker.cola.acceso import Revalidacion
from inmorural_worker.fotos import PrepararCopia, huerfanos
from inmorural_worker.recuperacion.__main__ import atender as ejecutar
from inmorural_worker.recuperacion.__main__ import leer

pytestmark = pytest.mark.integracion


def agotar(grupo: Grupo, administrador: Engine, agencia: UUID, id_: UUID) -> None:
    for _ in range(MAXIMO_DE_INTENTOS):
        vencer(administrador, id_)
        tarea = Anotar(al_preparar=RuntimeError())
        atender(grupo, tomada(grupo, agencia, id_), {"preparar_copia": tarea})


def espera(administrador: Engine, id_: UUID) -> float:
    consulta = text("SELECT extract(epoch FROM disponible_en - now()) FROM trabajo WHERE id = :i")
    with administrador.connect() as conexion:
        return float(conexion.scalars(consulta, {"i": id_}).one())


def acceso_de(administrador: Engine, membresia: UUID, nuevo: str) -> None:
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE membresia SET estado = :e WHERE id = :m"), {"e": nuevo, "m": membresia}
        )


def test_el_tope_de_la_base_es_el_del_codigo(administrador: Engine) -> None:
    consulta = text(
        "SELECT column_default FROM information_schema.columns"
        " WHERE table_name = 'trabajo' AND column_name = 'tope'"
    )
    with administrador.connect() as conexion:
        assert conexion.scalar(consulta) == str(MAXIMO_DE_INTENTOS)


def test_lista_solo_las_de_la_agencia(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    propia, ajena = agencias
    assert recuperacion.en_revision(trabajador, propia.id) == []
    id_, otra, pendiente = pedir(grupos, propia), pedir(grupos, ajena), pedir(grupos, propia)
    agotar(trabajador, administrador, propia.id, id_)
    agotar(trabajador, administrador, ajena.id, otra)
    [hallada] = recuperacion.en_revision(trabajador, propia.id)
    assert (hallada.id, hallada.comando, hallada.intentos) == (id_, propia.comando, 5)
    assert estado(administrador, pendiente) == ("pendiente", 0)
    with pytest.raises(recuperacion.AgenciaInexistente):
        recuperacion.en_revision(trabajador, uuid4())


def test_reintentar_completa_con_un_solo_efecto(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    a = agencias[0]
    id_ = pedir(grupos, a)
    agotar(trabajador, administrador, a.id, id_)
    assert recuperacion.reintentar(trabajador, a.id, id_)
    # El sexto intento falla y espera como el primero; el séptimo completa.
    fallida = Anotar(al_preparar=RuntimeError())
    atender(trabajador, tomada(trabajador, a.id, id_), {"preparar_copia": fallida})
    assert estado(administrador, id_) == ("pendiente", 6)
    prevista = SEGUNDOS_ANTES_DE_REINTENTAR[0]
    assert prevista - 10 < espera(administrador, id_) <= prevista
    vencer(administrador, id_)
    atender(trabajador, tomada(trabajador, a.id, id_), {"preparar_copia": Anotar()})
    assert estado(administrador, id_) == ("completo", 7)
    assert efectos(administrador, id_) == [7]


def test_despues_de_reintentar_admite_cinco_mas(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    a = agencias[0]
    id_ = pedir(grupos, a)
    agotar(trabajador, administrador, a.id, id_)
    assert recuperacion.reintentar(trabajador, a.id, id_)
    agotar(trabajador, administrador, a.id, id_)
    assert estado(administrador, id_) == ("revision", 10)
    vencer(administrador, id_)
    assert tomar(trabajador, a.id, id_) is None


def test_solo_reintenta_lo_que_esta_en_revision(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    a, ajena = agencias
    id_ = pedir(grupos, a)
    assert not recuperacion.reintentar(trabajador, a.id, id_)  # Pendiente.
    trabajo = tomada(trabajador, a.id, id_)
    assert not recuperacion.reintentar(trabajador, a.id, id_)  # En curso.
    atender(trabajador, trabajo, {"preparar_copia": Anotar()})
    assert not recuperacion.reintentar(trabajador, a.id, id_)  # Completa.
    assert estado(administrador, id_) == ("completo", 1)
    en_revision = pedir(grupos, a)
    agotar(trabajador, administrador, a.id, en_revision)
    assert not recuperacion.reintentar(trabajador, ajena.id, en_revision)
    # Dos personas a la vez: la segunda ya no la encuentra en revisión.
    dos = [recuperacion.reintentar(trabajador, a.id, en_revision) for _ in range(2)]
    assert dos == [True, False]


def test_un_intento_trabado_no_confirma_despues_del_reintento(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajadores: tuple[Grupo, Grupo],  # noqa: F811
    administrador: Engine,
) -> None:
    a, (primero, segundo) = agencias[0], trabajadores
    id_ = pedir(grupos, a)
    trabado = tomada(primero, a.id, id_)
    vencer(administrador, id_)
    incierta = Anotar(al_confirmar=ResultadoIncierto())
    atender(segundo, tomada(segundo, a.id, id_), {"preparar_copia": incierta})
    assert recuperacion.reintentar(segundo, a.id, id_)
    nuevo = tomada(segundo, a.id, id_)
    # Si el contador volviera a cero, los dos serían el intento 1 y este confirmaría.
    atender(primero, trabado, {"preparar_copia": Anotar()})
    assert efectos(administrador, id_) == []
    atender(segundo, nuevo, {"preparar_copia": Anotar()})
    assert efectos(administrador, id_) == [3]


@pytest.mark.parametrize("perdido", ["suspendida", "revocada"])
def test_en_sombra_avisa_y_confirma(
    perdido: str,
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
    capsys: pytest.CaptureFixture[str],
) -> None:
    a = agencias[0]
    con_acceso, sin_acceso = pedir(grupos, a), pedir(grupos, a)
    atender(trabajador, tomada(trabajador, a.id, con_acceso), {"preparar_copia": Anotar()})
    assert "sombra" not in capsys.readouterr().out
    trabajo = tomada(trabajador, a.id, sin_acceso)
    acceso_de(administrador, a.membresia, perdido)
    atender(trabajador, trabajo, {"preparar_copia": Anotar()})
    assert efectos(administrador, sin_acceso) == [1]
    salida = capsys.readouterr().out
    assert "La revalidación en sombra habría frenado una tarea" in salida
    assert str(a.persona) not in salida


@pytest.mark.parametrize("perdido", ["suspendida", "revocada"])
def test_activa_frena_y_se_puede_recuperar(
    perdido: str,
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    a, modo = agencias[0], Revalidacion.ACTIVA
    con_acceso, sin_acceso = pedir(grupos, a), pedir(grupos, a)
    atender(trabajador, tomada(trabajador, a.id, con_acceso), {"preparar_copia": Anotar()}, modo)
    assert efectos(administrador, con_acceso) == [1]
    trabajo = tomada(trabajador, a.id, sin_acceso)
    acceso_de(administrador, a.membresia, perdido)
    atender(trabajador, trabajo, {"preparar_copia": Anotar()}, modo)
    assert efectos(administrador, sin_acceso) == []
    assert estado(administrador, sin_acceso) == ("revision", 1)
    assert recuperacion.reintentar(trabajador, a.id, sin_acceso)


def test_una_comprobacion_rota_no_frena_en_sombra(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    a = agencias[0]
    en_sombra, activa = pedir(grupos, a), pedir(grupos, a)
    monkeypatch.setattr(acceso, "TIENE_ACCESO", text("SELECT perfil FROM membresia"))
    atender(trabajador, tomada(trabajador, a.id, en_sombra), {"preparar_copia": Anotar()})
    assert efectos(administrador, en_sombra) == [1]
    assert "No se pudo revalidar el acceso en sombra" in capsys.readouterr().out
    trabajo = tomada(trabajador, a.id, activa)
    atender(trabajador, trabajo, {"preparar_copia": Anotar()}, Revalidacion.ACTIVA)
    assert efectos(administrador, activa) == []
    assert estado(administrador, activa) == ("pendiente", 1)


class Almacen:
    """Doble en memoria que puede caerse, y un trabajador que se corta en un paso."""

    def __init__(self) -> None:
        self.objetos: dict[str, bytes] = {}
        self.caido = False
        self.corte: str | None = None

    def _pasar(self, paso: str) -> None:
        if self.caido:
            raise AlmacenNoDisponible("No responde")
        if self.corte == paso:
            self.corte = None
            raise SystemExit  # Como un corte: nadie anota la falla.

    def guardar(self, clave: str, contenido: bytes, tipo: str) -> None:
        self._pasar("antes")
        self.objetos[clave] = contenido
        self._pasar("despues")

    def leer(self, clave: str) -> bytes:
        self._pasar("leer")
        return self.objetos[clave]

    def borrar(self, clave: str) -> None:
        self._pasar("borrar")
        self.objetos.pop(clave, None)

    def claves(self, prefijo: str = "") -> list[str]:
        self._pasar("claves")
        return [clave for clave in self.objetos if clave.startswith(prefijo)]


def foto(
    administrador: Engine, grupos: Grupos, agencias: DosAgencias, almacen: Almacen
) -> tuple[UUID, UUID]:
    """Un archivo pendiente con su original y su tarea."""
    a, id_ = agencias[0], pedir(grupos, agencias[0])
    salida = BytesIO()
    Image.new("RGB", (40, 30), "green").save(salida, "JPEG")
    with administrador.begin() as conexion:
        archivo: UUID = conexion.scalars(
            text("SELECT recurso_id FROM trabajo WHERE id = :i"), {"i": id_}
        ).one()
        clave = clave_del_original(a.id, archivo, a.revision)
        conexion.execute(
            text(
                "INSERT INTO archivo (agencia_id, id, revision_origen_id, clave, tipo, bytes,"
                " actor_id) VALUES (:a, :i, :r, :c, 'image/jpeg', 1, :m)"
            ),
            {"a": a.id, "i": archivo, "r": a.revision, "c": clave, "m": a.membresia},
        )
    almacen.objetos[clave] = salida.getvalue()
    return archivo, id_


def archivo_en(administrador: Engine, archivo: UUID) -> tuple[str, str | None, int]:
    with administrador.connect() as conexion:
        fila = conexion.execute(
            text("SELECT estado, copia, version FROM archivo WHERE id = :i"), {"i": archivo}
        ).one()
    return fila[0], fila[1], fila[2]


@pytest.mark.parametrize("paso", ["claves", "leer", "antes", "despues"])
def test_un_corte_del_trabajador_deja_una_sola_copia(
    paso: str,
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    a, almacen = agencias[0], Almacen()
    archivo, id_ = foto(administrador, grupos, agencias, almacen)
    almacen.corte = paso
    with pytest.raises(SystemExit):
        atender(
            trabajador, tomada(trabajador, a.id, id_), {"preparar_copia": PrepararCopia(almacen)}
        )
    assert estado(administrador, id_) == ("procesando", 1)
    assert archivo_en(administrador, archivo) == ("pendiente", None, 1)
    vencer(administrador, id_)
    atender(trabajador, tomada(trabajador, a.id, id_), {"preparar_copia": PrepararCopia(almacen)})
    copia = clave_de_la_copia(a.id, archivo, a.revision)
    assert estado(administrador, id_) == ("completo", 2)
    assert archivo_en(administrador, archivo) == ("listo", copia, 2)
    assert len(almacen.objetos) == 2


@pytest.mark.parametrize("modo", [Revalidacion.SOMBRA, Revalidacion.ACTIVA])
def test_perder_acceso_despues_de_guardar_la_copia(
    modo: Revalidacion,
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    """P18. El almacén ya respondió, pero la tarea todavía no confirmó la copia."""
    a, b = agencias

    class RevocarAlGuardar(Almacen):
        revocar = True

        def guardar(self, clave: str, contenido: bytes, tipo: str) -> None:
            super().guardar(clave, contenido, tipo)
            if self.revocar:
                acceso_de(administrador, a.membresia, "revocada")
                self.revocar = False

    almacen = RevocarAlGuardar()
    archivo, tarea = foto(administrador, grupos, agencias, almacen)
    acciones = {"preparar_copia": PrepararCopia(almacen)}
    atender(trabajador, tomada(trabajador, a.id, tarea), acciones, modo)
    copia = clave_de_la_copia(a.id, archivo, a.revision)
    assert len(almacen.objetos) == 2
    assert huerfanos(trabajador, almacen, b.id) == []
    if modo == Revalidacion.SOMBRA:
        assert estado(administrador, tarea) == ("completo", 1)
        assert archivo_en(administrador, archivo) == ("listo", copia, 2)
        assert huerfanos(trabajador, almacen, a.id) == []
    else:
        assert estado(administrador, tarea) == ("revision", 1)
        assert archivo_en(administrador, archivo) == ("pendiente", None, 1)
        assert huerfanos(trabajador, almacen, a.id) == [copia]
        assert recuperacion.reintentar(trabajador, a.id, tarea)
        atender(trabajador, tomada(trabajador, a.id, tarea), acciones, modo)
        assert estado(administrador, tarea)[0] == "revision"
        assert archivo_en(administrador, archivo) == ("pendiente", None, 1)
        assert len(almacen.objetos) == 2
        # Recuperar el acceso no confirma por sí solo una tarea en revisión.
        acceso_de(administrador, a.membresia, "activa")
        assert not recuperacion.reintentar(trabajador, b.id, tarea)
        assert estado(administrador, tarea) == ("revision", 2)
        assert recuperacion.reintentar(trabajador, a.id, tarea)
        atender(trabajador, tomada(trabajador, a.id, tarea), acciones, modo)
        assert estado(administrador, tarea) == ("completo", 3)
        assert archivo_en(administrador, archivo) == ("listo", copia, 2)
        assert len(almacen.objetos) == 2
        assert huerfanos(trabajador, almacen, a.id) == []
        assert not recuperacion.reintentar(trabajador, a.id, tarea)


def test_con_el_almacen_caido_espera_y_despues_completa(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    a, almacen = agencias[0], Almacen()
    archivo, id_ = foto(administrador, grupos, agencias, almacen)
    tareas = {"preparar_copia": PrepararCopia(almacen)}
    almacen.caido = True
    for _ in range(MAXIMO_DE_INTENTOS):
        vencer(administrador, id_)
        atender(trabajador, tomada(trabajador, a.id, id_), tareas)
    assert estado(administrador, id_) == ("revision", 5)
    with pytest.raises(AlmacenNoDisponible):
        recuperacion.fotos_a_medias(trabajador, almacen, a.id)
    almacen.caido = False
    assert recuperacion.reintentar(trabajador, a.id, id_)
    atender(trabajador, tomada(trabajador, a.id, id_), tareas)
    assert archivo_en(administrador, archivo)[0] == "listo"


def test_lista_las_fotos_a_medias_sin_cambiarlas(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    a, ajena, almacen = *agencias, Almacen()
    archivo, id_ = foto(administrador, grupos, agencias, almacen)
    [original] = almacen.objetos
    almacen.objetos[original] = b"cortado"
    tareas = {"preparar_copia": PrepararCopia(almacen)}
    atender(trabajador, tomada(trabajador, a.id, id_), tareas)
    foto(administrador, grupos, agencias, almacen)  # Una pendiente no es una falla.
    huerfana = clave_del_original(a.id, uuid4(), a.revision)
    almacen.objetos[huerfana] = b"x"
    almacen.objetos[clave_del_original(ajena.id, uuid4(), ajena.revision)] = b"x"
    antes = dict(almacen.objetos), archivo_en(administrador, archivo)
    fotos = recuperacion.fotos_a_medias(trabajador, almacen, a.id)
    assert (fotos.fallidas, fotos.huerfanas) == ([archivo], [huerfana])
    assert antes == (almacen.objetos, archivo_en(administrador, archivo))


def test_el_comando(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
    capsys: pytest.CaptureFixture[str],
) -> None:
    a, almacen = agencias[0], Almacen()
    id_ = pedir(grupos, a)
    agotar(trabajador, administrador, a.id, id_)

    def correr(*argumentos: object) -> tuple[int, str]:
        capsys.readouterr()
        codigo = ejecutar(leer([str(x) for x in argumentos]), trabajador, almacen)
        return codigo, "".join(capsys.readouterr())

    codigo, salida = correr("tareas", a.id)
    assert codigo == 0 and str(id_) in salida and "Tareas en revisión: 1" in salida
    assert correr("reintentar", a.id, id_)[0] == 0
    codigo, salida = correr("reintentar", a.id, id_)
    assert codigo == 1 and "No se hizo nada" in salida
    assert "Tareas en revisión: 0" in correr("tareas", a.id)[1]
    assert "Fallidas: 0. Huérfanas: 0" in correr("fotos", a.id)[1]
    with pytest.raises(SystemExit) as error:
        leer(["reintentar", str(a.id)])
    assert error.value.code == 2


def test_el_trabajador_lee_solo_lo_necesario(administrador: Engine) -> None:
    consulta = text(
        "SELECT table_name || '.' || column_name FROM information_schema.column_privileges"
        " WHERE grantee = :r AND privilege_type = 'SELECT'"
        " AND table_name IN ('comando', 'membresia') ORDER BY 1"
    )
    with administrador.connect() as conexion:
        assert list(conexion.scalars(consulta, {"r": TRABAJADOR})) == [
            "comando.agencia_id",
            "comando.id",
            "comando.persona_id",
            "membresia.agencia_id",
            "membresia.estado",
            "membresia.persona_id",
        ]
