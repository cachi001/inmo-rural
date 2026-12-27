"""Una tarea se toma y se confirma una sola vez, con los usuarios reales de la base."""

import json
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier
from uuid import UUID, uuid4

import pytest
from alembic import command
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from sqlalchemy import Connection, Engine, text
from sqlalchemy.exc import DBAPIError

import coevo_api.db
from coevo_api.db.grupos import Grupos
from coevo_api.db.migrar import configuracion, migrar
from coevo_api.db.usuarios import MIGRACIONES, TRABAJADOR
from coevo_api.trabajos import encolar
from coevo_comun import telemetria
from coevo_comun.base import Grupo, crear_motor
from coevo_worker.cola import (
    MAXIMO_DE_INTENTOS,
    SEGUNDOS_ANTES_DE_REINTENTAR,
    SEGUNDOS_POR_INTENTO,
    ResultadoIncierto,
    Trabajo,
    atender,
    tomar,
)
from ensayo import Agencia, CrearBase, DosAgencias, abrir, sembrar

pytestmark = pytest.mark.integracion

SEÑUELO = "3515550199"
SIN_PERMISO = "42501"


@pytest.fixture(scope="module")
def trabajadores(
    base: str, claves: dict[str, str], administrador: Engine
) -> Iterator[tuple[Grupo, Grupo]]:
    """Dos trabajadores y una tabla donde anotan su efecto."""
    with administrador.begin() as conexion:
        conexion.execute(
            text("CREATE TABLE efecto (agencia_id uuid, trabajo_id uuid, intento int)")
        )
        conexion.execute(text("ALTER TABLE efecto ENABLE ROW LEVEL SECURITY"))
        conexion.execute(text("ALTER TABLE efecto FORCE ROW LEVEL SECURITY"))
        conexion.execute(
            text("CREATE POLICY p ON efecto WITH CHECK (agencia_id = agencia_actual())")
        )
        conexion.execute(text("GRANT INSERT ON efecto TO coevo_trabajador"))

    def uno() -> Grupo:
        motor = crear_motor(usuario=TRABAJADOR, clave=claves[TRABAJADOR], base=base)
        return Grupo(motor, conexiones=1, cola=0, solo_lectura=False)

    dos = uno(), uno()
    yield dos
    for grupo in dos:
        grupo.motor.dispose()
    with administrador.begin() as conexion:
        conexion.execute(text("DROP TABLE efecto"))


@pytest.fixture
def trabajador(trabajadores: tuple[Grupo, Grupo]) -> Grupo:
    return trabajadores[0]


class Anotar:
    """Tarea de ensayo. Falla según el error que reciba, al preparar o al confirmar."""

    def __init__(
        self, al_preparar: Exception | None = None, al_confirmar: Exception | None = None
    ) -> None:
        self.al_preparar = al_preparar
        self.al_confirmar = al_confirmar

    def preparar(self, trabajo: Trabajo) -> int:
        if self.al_preparar:
            raise self.al_preparar
        return trabajo.intento

    def confirmar(self, conexion: Connection, trabajo: Trabajo, resultado: int) -> None:
        conexion.execute(
            text("INSERT INTO efecto VALUES (:a, :t, :i)"),
            {"a": trabajo.agencia, "t": trabajo.id, "i": resultado},
        )
        if self.al_confirmar:
            raise self.al_confirmar


def pedir(grupos: Grupos, a: Agencia) -> UUID:
    recurso = uuid4()
    with grupos.escritura.transaccion(agencia=a.id) as conexion:
        encolar(conexion, agencia=a.id, comando=a.comando, tipo="preparar_copia", recurso=recurso)
        id_: UUID = conexion.scalars(
            text("SELECT id FROM trabajo WHERE recurso_id = :r"), {"r": recurso}
        ).one()
    return id_


def estado(administrador: Engine, id_: UUID) -> tuple[str, int]:
    with administrador.connect() as conexion:
        fila = conexion.execute(
            text("SELECT estado, intentos FROM trabajo WHERE id = :i"), {"i": id_}
        ).one()
    return fila[0], fila[1]


def efectos(administrador: Engine, id_: UUID) -> list[int]:
    with administrador.connect() as conexion:
        return list(
            conexion.scalars(text("SELECT intento FROM efecto WHERE trabajo_id = :i"), {"i": id_})
        )


def vencer(administrador: Engine, id_: UUID) -> None:
    with administrador.begin() as conexion:
        conexion.execute(text("UPDATE trabajo SET disponible_en = now() WHERE id = :i"), {"i": id_})


def tomada(grupo: Grupo, agencia: UUID, id_: UUID) -> Trabajo:
    trabajo = tomar(grupo, agencia, id_)
    assert trabajo
    return trabajo


def test_se_guarda_con_el_cambio_o_no_se_guarda(grupos: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    with (
        pytest.raises(RuntimeError),
        grupos.escritura.transaccion(agencia=a.id) as conexion,
    ):
        conexion.execute(text("UPDATE oferta SET visibilidad = 'oculta'"))
        encolar(conexion, agencia=a.id, comando=a.comando, tipo="preparar_copia", recurso=uuid4())
        raise RuntimeError
    with grupos.lectura.transaccion(agencia=a.id) as conexion:
        assert conexion.scalar(text("SELECT count(*) FROM trabajo")) == 0
        assert conexion.scalar(text("SELECT visibilidad FROM oferta")) == "borrador"


def test_repetir_la_intencion_no_duplica(grupos: Grupos, agencias: DosAgencias) -> None:
    a, recurso = agencias[0], uuid4()
    for _ in range(2):
        with grupos.escritura.transaccion(agencia=a.id) as conexion:
            encolar(
                conexion, agencia=a.id, comando=a.comando, tipo="preparar_copia", recurso=recurso
            )
    with grupos.lectura.transaccion(agencia=a.id) as conexion:
        assert conexion.scalar(text("SELECT count(*) FROM trabajo")) == 1


def test_cada_agencia_por_separado(
    grupos: Grupos, agencias: DosAgencias, trabajador: Grupo
) -> None:
    a, b = agencias
    de_a, de_b = pedir(grupos, a), pedir(grupos, b)
    for grupo in (grupos.lectura, trabajador):
        with grupo.transaccion() as conexion:
            assert list(conexion.scalars(text("SELECT id FROM trabajo"))) == []
        with grupo.transaccion(agencia=a.id) as conexion:
            assert list(conexion.scalars(text("SELECT id FROM trabajo"))) == [de_a]
    assert tomar(trabajador, a.id, de_b) is None
    with (
        pytest.raises(DBAPIError) as error,
        grupos.escritura.transaccion(agencia=a.id) as conexion,
    ):
        encolar(conexion, agencia=b.id, comando=b.comando, tipo="preparar_copia", recurso=uuid4())
    assert getattr(error.value.orig, "sqlstate", None) == SIN_PERMISO


@pytest.mark.parametrize(
    "orden",
    [
        "SELECT nombre FROM agencia",
        "UPDATE agencia SET estado = 'activa'",
        "SELECT id FROM oferta",
        "SELECT id FROM persona",
        "SELECT id FROM comando",
        "UPDATE trabajo SET recurso_id = id",
        "DELETE FROM trabajo",
        "INSERT INTO trabajo (agencia_id) VALUES (agencia_actual())",
    ],
)
def test_el_trabajador_solo_cambia_el_avance(
    orden: str, trabajador: Grupo, agencias: DosAgencias
) -> None:
    with (
        pytest.raises(DBAPIError) as error,
        trabajador.transaccion(agencia=agencias[0].id) as conexion,
    ):
        conexion.execute(text(orden))
    assert getattr(error.value.orig, "sqlstate", None) == SIN_PERMISO


@pytest.mark.parametrize(
    "orden",
    [
        "UPDATE trabajo SET estado = 'completo'",
        "INSERT INTO trabajo (agencia_id, estado) VALUES (agencia_actual(), 'completo')",
    ],
)
def test_la_api_no_decide_el_avance(orden: str, grupos: Grupos, agencias: DosAgencias) -> None:
    with (
        pytest.raises(DBAPIError) as error,
        grupos.escritura.transaccion(agencia=agencias[0].id) as conexion,
    ):
        conexion.execute(text(orden))
    assert getattr(error.value.orig, "sqlstate", None) == SIN_PERMISO


def test_dos_a_la_vez_y_uno_la_toma(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajadores: tuple[Grupo, Grupo],
    administrador: Engine,
) -> None:
    a = agencias[0]
    for _ in range(20):
        id_, salida = pedir(grupos, a), Barrier(2)

        def intentar(grupo: Grupo, id_: UUID = id_, salida: Barrier = salida) -> Trabajo | None:
            salida.wait(timeout=10)
            return tomar(grupo, a.id, id_)

        with ThreadPoolExecutor(2) as hilos:
            tomadas = [t for t in hilos.map(intentar, trabajadores) if t]
        assert len(tomadas) == 1
        assert estado(administrador, id_) == ("procesando", 1)


def test_el_que_espera_a_otro_tambien_la_pierde(
    grupos: Grupos, agencias: DosAgencias, trabajador: Grupo, administrador: Engine
) -> None:
    """Llega cuando la fila está ocupada: al liberarse tiene que ver el cambio."""
    a = agencias[0]
    id_ = pedir(grupos, a)
    with ThreadPoolExecutor(1) as hilos, administrador.connect() as otro:
        otro.execute(
            text(
                "UPDATE trabajo SET estado = 'procesando', intentos = 1,"
                " disponible_en = now() + interval '1 minute' WHERE id = :i"
            ),
            {"i": id_},
        )
        espera = hilos.submit(tomar, trabajador, a.id, id_)
        with administrador.connect() as mirar:
            ocupados = text(
                "SELECT count(*) FROM pg_stat_activity"
                " WHERE usename = 'coevo_trabajador' AND wait_event_type = 'Lock'"
            )
            while not mirar.scalar(ocupados):
                assert not espera.done()
                mirar.rollback()
        otro.commit()
        assert espera.result(timeout=10) is None


def test_completa_con_un_solo_efecto(
    grupos: Grupos, agencias: DosAgencias, trabajador: Grupo, administrador: Engine
) -> None:
    a = agencias[0]
    id_ = pedir(grupos, a)
    trabajo = tomada(trabajador, a.id, id_)
    assert (trabajo.agencia, trabajo.comando, trabajo.intento) == (a.id, a.comando, 1)
    for _ in range(2):
        atender(trabajador, trabajo, {"preparar_copia": Anotar()})
    assert estado(administrador, id_) == ("completo", 1)
    assert efectos(administrador, id_) == [1]
    vencer(administrador, id_)
    assert tomar(trabajador, a.id, id_) is None


def test_un_intento_vencido_no_confirma(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajadores: tuple[Grupo, Grupo],
    administrador: Engine,
) -> None:
    a, (primero, segundo) = agencias[0], trabajadores
    id_ = pedir(grupos, a)
    viejo = tomada(primero, a.id, id_)
    vencer(administrador, id_)
    # Vencido y sin reemplazo.
    atender(primero, viejo, {"preparar_copia": Anotar()})
    assert efectos(administrador, id_) == []
    # Con reemplazo: ni confirma ni le cambia el estado al vigente.
    nuevo = tomada(segundo, a.id, id_)
    for tarea in (Anotar(), Anotar(al_preparar=RuntimeError()), Anotar(ResultadoIncierto())):
        atender(primero, viejo, {"preparar_copia": tarea})
        assert estado(administrador, id_) == ("procesando", 2)
    atender(segundo, nuevo, {"preparar_copia": Anotar()})
    assert estado(administrador, id_) == ("completo", 2)
    assert efectos(administrador, id_) == [2]


def test_una_agencia_suspendida_no_procesa(
    grupos: Grupos, agencias: DosAgencias, trabajador: Grupo, administrador: Engine
) -> None:
    a = agencias[0]
    pendiente, en_curso = pedir(grupos, a), pedir(grupos, a)
    trabajo = tomada(trabajador, a.id, en_curso)

    def cambiar(nuevo: str) -> None:
        with administrador.begin() as conexion:
            conexion.execute(
                text("UPDATE agencia SET estado = :e WHERE id = :a"), {"e": nuevo, "a": a.id}
            )

    cambiar("suspendida")
    assert tomar(trabajador, a.id, pendiente) is None
    atender(trabajador, trabajo, {"preparar_copia": Anotar()})
    assert efectos(administrador, en_curso) == []
    cambiar("activa")
    assert tomar(trabajador, a.id, pendiente)


def test_reintenta_con_espera_y_despues_completa(
    grupos: Grupos, agencias: DosAgencias, trabajador: Grupo, administrador: Engine
) -> None:
    a = agencias[0]
    id_ = pedir(grupos, a)
    # Falla después de escribir su efecto: se deshace.
    fallida = Anotar(al_confirmar=RuntimeError())
    atender(trabajador, tomada(trabajador, a.id, id_), {"preparar_copia": fallida})
    assert estado(administrador, id_) == ("pendiente", 1)
    assert efectos(administrador, id_) == []
    assert tomar(trabajador, a.id, id_) is None
    vencer(administrador, id_)
    atender(trabajador, tomada(trabajador, a.id, id_), {"preparar_copia": Anotar()})
    assert estado(administrador, id_) == ("completo", 2)
    assert efectos(administrador, id_) == [2]


def test_agota_los_intentos_y_queda_en_revision(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,
    administrador: Engine,
    capsys: pytest.CaptureFixture[str],
) -> None:
    a = agencias[0]
    id_ = pedir(grupos, a)
    faltan = text("SELECT extract(epoch FROM disponible_en - now()) FROM trabajo WHERE id = :i")
    for intento in range(1, MAXIMO_DE_INTENTOS + 1):
        vencer(administrador, id_)
        trabajo = tomada(trabajador, a.id, id_)
        with administrador.connect() as conexion:
            plazo = float(conexion.scalars(faltan, {"i": id_}).one())
            assert SEGUNDOS_POR_INTENTO - 10 < plazo <= SEGUNDOS_POR_INTENTO
        error = RuntimeError(f"Falló con {SEÑUELO}")
        atender(trabajador, trabajo, {"preparar_copia": Anotar(al_preparar=error)})
        if intento < MAXIMO_DE_INTENTOS:
            with administrador.connect() as conexion:
                espera = float(conexion.scalars(faltan, {"i": id_}).one())
            prevista = SEGUNDOS_ANTES_DE_REINTENTAR[intento - 1]
            assert prevista - 10 < espera <= prevista
    assert estado(administrador, id_) == ("revision", MAXIMO_DE_INTENTOS)
    vencer(administrador, id_)
    assert tomar(trabajador, a.id, id_) is None
    salida = "".join(capsys.readouterr())
    assert SEÑUELO not in salida
    ultima = json.loads(salida.splitlines()[-1])
    assert (ultima["nivel"], ultima["mensaje"]) == ("error", "Una tarea quedó en revisión")
    assert (ultima["comando"], ultima["error.type"]) == (str(a.comando), "RuntimeError")


def test_las_caidas_tambien_se_cuentan(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,
    administrador: Engine,
    capsys: pytest.CaptureFixture[str],
) -> None:
    a = agencias[0]
    id_ = pedir(grupos, a)
    for _ in range(MAXIMO_DE_INTENTOS):
        tomada(trabajador, a.id, id_)  # Se cae sin anotar nada.
        assert tomar(trabajador, a.id, id_) is None
        vencer(administrador, id_)
    assert tomar(trabajador, a.id, id_) is None
    assert estado(administrador, id_) == ("revision", MAXIMO_DE_INTENTOS)
    assert "Una tarea quedó en revisión" in capsys.readouterr().out


def test_un_resultado_incierto_no_se_reintenta(
    grupos: Grupos, agencias: DosAgencias, trabajador: Grupo, administrador: Engine
) -> None:
    a = agencias[0]
    id_ = pedir(grupos, a)
    atender(
        trabajador,
        tomada(trabajador, a.id, id_),
        {"preparar_copia": Anotar(al_confirmar=ResultadoIncierto())},
    )
    assert estado(administrador, id_) == ("revision", 1)


def test_sin_base_la_tarea_espera_su_vencimiento(
    grupos: Grupos,
    agencias: DosAgencias,
    trabajador: Grupo,
    administrador: Engine,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    a = agencias[0]
    id_ = pedir(grupos, a)
    trabajo = tomada(trabajador, a.id, id_)
    monkeypatch.setenv("COEVO_BASE_PUERTO", "1")
    motor = crear_motor(usuario=TRABAJADOR, clave="x")
    sin_base = Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
    atender(sin_base, trabajo, {"preparar_copia": Anotar()})
    motor.dispose()
    assert "no se pudo anotar" in capsys.readouterr().out
    assert estado(administrador, id_) == ("procesando", 1)


def test_la_traza_de_la_tarea_lleva_su_comando(
    grupos: Grupos, agencias: DosAgencias, trabajador: Grupo
) -> None:
    a, trazas = agencias[0], InMemorySpanExporter()
    trabajo = tomada(trabajador, a.id, pedir(grupos, a))
    activa = telemetria.iniciar("ensayo", trazas=trazas)
    atender(trabajador, trabajo, {"preparar_copia": Anotar()})
    activa.cerrar()
    tarea = next(t for t in trazas.get_finished_spans() if t.name == "tarea")
    assert dict(tarea.attributes or {}) == {
        "agencia": str(a.id),
        "comando": str(a.comando),
        "intento": 1,
    }
    assert "base.transaccion" in {t.name for t in trazas.get_finished_spans()}


def test_se_agrega_a_una_base_con_datos(
    crear_base: CrearBase, claves: dict[str, str], tmp_path: Path
) -> None:
    base = crear_base()
    propias = Path(coevo_api.db.__file__).parent / "migraciones/versions"
    (tmp_path / "v0001_base.py").write_bytes((propias / "v0001_base.py").read_bytes())
    anterior = configuracion()
    anterior.set_main_option("version_locations", str(tmp_path))
    administrador = crear_motor(usuario="coevo", base=base)
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        assert migrar(motor, anterior) == "0001"
        with administrador.begin() as conexion:
            sembrar(conexion)
        assert migrar(motor) == "0002"
        # La versión anterior sigue aceptando la base, y repetir no cambia nada.
        assert migrar(motor, anterior) == "0002"
    with administrador.connect() as conexion:
        assert conexion.scalar(text("SELECT count(*) FROM oferta")) == 1
        assert conexion.scalar(text("SELECT count(*) FROM trabajo")) == 0
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor, motor.connect() as conexion:
        config = configuracion()
        config.attributes["conexion"] = conexion
        command.downgrade(config, "0001")
        conexion.commit()
    with administrador.connect() as conexion:
        assert conexion.scalar(text("SELECT to_regclass('trabajo')")) is None
        assert conexion.scalar(text("SELECT count(*) FROM oferta")) == 1
        permiso = text("SELECT has_column_privilege('coevo_trabajador', 'agencia', 'id', 'SELECT')")
        assert conexion.scalar(permiso) is False
    administrador.dispose()
