"""Recuperar una copia anterior a las bajas, y que nada revocado vuelva (C-23).

La copia vieja se imita sin restaurar: las listas se escriben con las bajas todavía sin cargar, que
es lo que se ve después de restaurar. La restauración real la prueba `pruebas/recuperacion/`.
"""

import argparse
import io
from collections.abc import Iterator
from dataclasses import replace
from pathlib import Path
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sesion import Sesion, lista_para_enviar, sumar
from sqlalchemy import Engine, text

import inmorural_api
from ensayo import CrearBase, DosAgencias, abrir, sembrar
from firma import Firmante
from inmorural_api import recuperacion as r
from inmorural_api.conciliacion import MARCA
from inmorural_api.db.grupos import Grupos
from inmorural_api.db.migrar import migrar
from inmorural_api.db.usuarios import API, MIGRACIONES
from inmorural_api.errores import instalar_errores
from inmorural_api.recuperacion.__main__ import atender
from inmorural_api.registro import registrar_modulos
from inmorural_comun.base import crear_motor

pytestmark = pytest.mark.integracion

Lista = dict[tuple[str, str, str], r.Renglon]


class Guardadas:
    """El almacén, reducido a qué claves tiene."""

    def __init__(self) -> None:
        self.existentes: set[str] = set()

    def claves(self, prefijo: str = "") -> list[str]:
        return [c for c in self.existentes if c.startswith(prefijo)]

    def guardar(self, clave: str, contenido: bytes, tipo: str) -> None:
        self.existentes.add(clave)

    def leer(self, clave: str) -> bytes:
        raise NotImplementedError

    def borrar(self, clave: str) -> None:
        self.existentes.discard(clave)


@pytest.fixture
def motor(crear_base: CrearBase, claves: dict[str, str]) -> Iterator[Engine]:
    """Una base propia: el comando mira todas las inmobiliarias."""
    nombre = crear_base()
    with abrir(MIGRACIONES, claves[MIGRACIONES], nombre) as propio:
        migrar(propio)
    superusuario = crear_motor(usuario="inmorural", base=nombre, conexiones=3)
    yield superusuario
    superusuario.dispose()


@pytest.fixture
def agencias(motor: Engine) -> DosAgencias:
    with motor.begin() as conexion:
        dos = sembrar(conexion), sembrar(conexion)
        conexion.execute(
            text("INSERT INTO administrador (persona_id) VALUES (:p)"), {"p": dos[1].persona}
        )
    return dos


@pytest.fixture
def cliente(
    motor: Engine, claves: dict[str, str], firmante: Firmante, almacen: Guardadas
) -> Iterator[TestClient]:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    registrar_modulos(aplicacion, inmorural_api)
    grupos = Grupos.abrir(usuario=API, clave=claves[API], base=str(motor.url.database))
    aplicacion.state.grupos = grupos
    aplicacion.state.clerk = firmante.configuracion()
    aplicacion.state.almacen = almacen
    yield TestClient(aplicacion)
    grupos.cerrar()


@pytest.fixture
def norte(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    return Sesion(cliente, firmante, agencias[0].id, agencias[0].persona)


@pytest.fixture
def sur(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    return Sesion(cliente, firmante, agencias[1].id, agencias[1].persona)


@pytest.fixture
def almacen() -> Guardadas:
    return Guardadas()


@pytest.fixture
def marca(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("INMORURAL_CONCILIACION", str(tmp_path))
    (tmp_path / MARCA).touch()
    return tmp_path / MARCA


def publicar(sesion: Sesion, referencia: str) -> str:
    oferta, revision, version = lista_para_enviar(sesion, sesion, referencia)
    return aprobar(sesion, oferta, revision, version)


def aprobar(sesion: Sesion, oferta: str, revision: str, version: int) -> str:
    assert sesion.decidir(oferta, revision, "enviar", version).status_code == 200
    assert sesion.decidir(oferta, revision, "aprobar", version + 1).status_code == 200
    return oferta


def publicar_con_foto(
    motor: Engine, almacen: Guardadas, sesion: Sesion, referencia: str
) -> tuple[str, UUID]:
    """Con una foto autorizada y su copia en el almacén. Se asocia al borrador, como la API."""
    oferta, revision, version = lista_para_enviar(sesion, sesion, referencia)
    archivo = uuid4()
    raiz = f"{sesion.agencia}/{archivo}"
    datos = {
        "a": sesion.agencia,
        "r": revision,
        "id": archivo,
        "clave": f"{raiz}/original",
        "copia": f"{raiz}/copia",
    }
    with motor.begin() as conexion:
        conexion.execute(
            text(
                "INSERT INTO archivo (agencia_id, id, revision_origen_id, clave, tipo, bytes,"
                " estado, copia, derecho, actor_id) SELECT :a, :id, :r, :clave, 'image/jpeg', 10,"
                " 'autorizado', :copia, 'Folio 3', autor_id FROM revision"
                " WHERE agencia_id = :a AND id = :r"
            ),
            datos,
        )
        conexion.execute(
            text(
                "INSERT INTO foto_revision (agencia_id, id, revision_id, archivo_id, posicion)"
                " VALUES (:a, gen_random_uuid(), :r, :id, 1)"
            ),
            datos,
        )
    almacen.existentes.add(f"{raiz}/copia")
    return aprobar(sesion, oferta, revision, version), archivo


def slug(motor: Engine, sesion: Sesion) -> str:
    with motor.connect() as conexion:
        return str(
            conexion.scalar(text("SELECT slug FROM agencia WHERE id = :a"), {"a": sesion.agencia})
        )


def todo(motor: Engine) -> Lista:
    """Las listas recién escritas, con todo marcado como «sigue»."""
    renglones = []
    for i in r.inmobiliarias(motor):
        renglones += [i, *r.lista(motor, i.inmobiliaria, UUID(i.id))]
    return firmar(r.leer(r.escribir(renglones)))


def firmar(lista: Lista) -> Lista:
    return {
        k: replace(v, decision=v.decision or r.SIGUE, quien="Quien confirma", cuando="14:10")
        for k, v in lista.items()
    }


def marcar(lista: Lista, clase: str, id_: object) -> Lista:
    """La misma lista, con ese elemento anotado como baja."""
    marcada = {
        k: replace(v, decision=r.BAJA) if (v.clase, v.id) == (clase, str(id_)) else v
        for k, v in lista.items()
    }
    assert marcada != lista, "ese elemento no estaba en la lista"
    return marcada


class Comando:
    """`python -m inmorural_api.recuperacion`, con lo que escribe."""

    def __init__(
        self,
        motor: Engine,
        almacen: Guardadas,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        self.motor, self.almacen = motor, almacen
        self.monkeypatch, self.capsys = monkeypatch, capsys

    def __call__(self, accion: str, lista: Lista) -> tuple[int, str]:
        self.capsys.readouterr()
        self.monkeypatch.setattr("sys.stdin", io.StringIO(r.escribir(lista.values())))
        codigo = atender(argparse.Namespace(accion=accion), self.motor, self.almacen)
        salida = self.capsys.readouterr()
        return codigo, salida.out + salida.err


@pytest.fixture
def comando(
    motor: Engine,
    almacen: Guardadas,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> Comando:
    return Comando(motor, almacen, monkeypatch, capsys)


def estado(motor: Engine, tabla: str, id_: object) -> Any:  # noqa: ANN401
    with motor.connect() as conexion:
        return conexion.scalar(
            text(f"SELECT estado FROM {tabla} WHERE id = :id"),  # noqa: S608
            {"id": id_},
        )


def test_cada_lista_trae_solo_lo_suyo(
    motor: Engine, almacen: Guardadas, norte: Sesion, sur: Sesion
) -> None:
    una, foto = publicar_con_foto(motor, almacen, norte, "igual")
    publicar_con_foto(motor, almacen, sur, "igual")
    del_norte = r.lista(motor, "norte", norte.agencia)
    assert {(x.clase, x.id) for x in del_norte if x.clase in (r.OFERTA, r.FOTO)} == {
        (r.OFERTA, una),
        (r.FOTO, str(foto)),
    }
    # El borrador que trae cada agencia no está a la vista: no se lista.
    assert sum(x.clase == r.ACCESO for x in del_norte) == 1
    assert not {x.id for x in del_norte if x.id} & {
        x.id for x in r.lista(motor, "sur", sur.agencia) if x.id
    }


def test_las_bajas_que_la_copia_no_tiene_no_vuelven(
    motor: Engine,
    almacen: Guardadas,
    norte: Sesion,
    sur: Sesion,
    agencias: DosAgencias,
    marca: Path,
    comando: Comando,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    retirada, reservada, sigue = (publicar(norte, x) for x in ("a", "b", "d"))
    del_sur = publicar(sur, "a")
    _, foto = publicar_con_foto(motor, almacen, norte, "c")
    vendedor = sumar(motor, agencias[0], "vendedor")
    with motor.connect() as conexion:
        membresia = conexion.scalar(
            text("SELECT id FROM membresia WHERE persona_id = :p"), {"p": vendedor}
        )
    publico = f"/api/v1/publico/{slug(motor, norte)}/ofertas"
    monkeypatch.setenv("INMORURAL_CONCILIACION", str(marca.parent / "abierto"))
    preparada, habilitada = (preparar(norte, retirada) for _ in range(2))
    clave = uuid4()
    assert copiar(norte, habilitada, clave).status_code == 200
    monkeypatch.setenv("INMORURAL_CONCILIACION", str(marca.parent))

    lista = todo(motor)
    for clase, id_ in (
        (r.ACCESO, membresia),
        (r.OFERTA, retirada),
        (r.OFERTA, reservada),
        (r.FOTO, foto),
    ):
        lista = marcar(lista, clase, id_)

    # Antes de abrir el panel, quien ya no tenía acceso queda afuera.
    ajeno = Sesion(norte.cliente, norte.firmante, norte.agencia, vendedor)
    assert ajeno.pedir("GET", "/ofertas").status_code == 200
    assert comando("panel", lista) == (0, "Suspendidas: 0 inmobiliarias y 1 accesos\n")
    assert estado(motor, "membresia", membresia) == "suspendida"
    assert comando("panel", lista)[1] == "Suspendidas: 0 inmobiliarias y 0 accesos\n"
    assert ajeno.pedir("GET", "/ofertas").status_code == 404

    # Con las bajas anotadas y sin cargar no se abre, y se nombra cada una.
    codigo, salida = comando("reabrir", lista)
    assert codigo == 1
    for referencia in ("oferta A", "oferta B", "foto C"):
        assert f"{referencia}: se anotó como baja" in salida
    assert marca.exists()
    assert norte.cliente.get(publico).status_code == 503

    # El encargado las carga con las operaciones de siempre, con lo público cerrado.
    version = norte.leer(retirada)["version"]
    hecho(
        norte.pedir(
            "POST",
            f"/ofertas/{retirada}/visibilidad",
            {"accion": "retirar", "motivo": "Se retiró antes de la caída"},
            version=version,
        )
    )
    version = norte.leer(reservada)["version"]
    hecho(
        norte.pedir("POST", f"/ofertas/{reservada}/reservas", {"confirmado": True}, version=version)
    )
    hecho(
        norte.pedir(
            "POST",
            f"/archivos/{foto}/permiso",
            {"accion": "revocar", "evidencia": "Revocada antes de la caída"},
            version=1,
        )
    )
    assert comando("comprobar", lista) == (0, "Todo confirmado: se puede reabrir\n")
    assert marca.exists()
    assert comando("reabrir", lista) == (0, "Lo público volvió a abrir\n")
    assert not marca.exists()

    a_la_vista = {x["referencia"] for x in norte.cliente.get(publico).json()["items"]}
    assert a_la_vista == {"c", "d"}
    assert norte.cliente.get(f"{publico}/a").status_code == 410
    assert norte.cliente.get(f"{publico}/b").json()["estado"] == "reservada"
    assert norte.cliente.get(f"{publico}/c/imagenes/{foto}").status_code in (404, 410)
    assert norte.leer(sigue)["disponibilidad"] == "disponible"
    assert sur.leer(del_sur)["visibilidad"] == "publicada"

    # Las respuestas anteriores a la baja no se pueden usar, ni repitiendo la copia ya hecha.
    for id_ in (preparada, habilitada):
        leida = norte.pedir("GET", f"/preparaciones/{id_}")
        assert (leida.status_code, leida.json()["estado"]) == (200, "caducada")
        assert not {"texto", "url"} & set(leida.json())
        assert copiar(norte, id_, uuid4()).status_code == 409
    assert copiar(norte, habilitada, clave).status_code == 409


def hecho(respuesta: Any) -> None:  # noqa: ANN401
    assert respuesta.status_code == 200, respuesta.text


def preparar(sesion: Sesion, oferta: str) -> str:
    datos = {"oferta_id": oferta, "version_oferta": sesion.leer(oferta)["version_comercial"]}
    respuesta = sesion.pedir("POST", "/preparaciones", datos)
    assert respuesta.status_code == 201, respuesta.text
    return str(respuesta.json()["id"])


def copiar(sesion: Sesion, preparacion: str, clave: UUID) -> Any:  # noqa: ANN401
    return sesion.pedir(
        "POST", f"/preparaciones/{preparacion}/salida", {"accion": "copiar"}, clave, version=1
    )


def reservar(sesion: Sesion, oferta: str) -> str:
    version = sesion.leer(oferta)["version"]
    ruta = f"/ofertas/{oferta}/reservas"
    respuesta = sesion.pedir("POST", ruta, {"confirmado": True}, version=version)
    hecho(respuesta)
    return str(respuesta.json()["id"])


def liberar(sesion: Sesion, oferta: str, reserva: str) -> None:
    version = sesion.leer(oferta)["version"]
    ruta = f"/ofertas/{oferta}/reservas/{reserva}/liberacion"
    hecho(sesion.pedir("POST", ruta, {"motivo": "Se cayó la reserva"}, version=version))


def visibilidad(sesion: Sesion, oferta: str, accion: str) -> None:
    version = sesion.leer(oferta)["version"]
    datos = {"accion": accion, "motivo": "Ensayo"}
    hecho(sesion.pedir("POST", f"/ofertas/{oferta}/visibilidad", datos, version=version))


def revocar(sesion: Sesion, foto: UUID) -> None:
    datos = {"accion": "revocar", "evidencia": "Revocada antes de la caída"}
    hecho(sesion.pedir("POST", f"/archivos/{foto}/permiso", datos, version=1))


@pytest.mark.parametrize("caso", ["se reserva al conciliar", "ya reservada", "ya oculta"])
def test_una_foto_revocada_no_vuelve_al_liberar_ni_al_mostrar(
    caso: str,
    motor: Engine,
    almacen: Guardadas,
    norte: Sesion,
    marca: Path,
    comando: Comando,
) -> None:
    """Los tres casos de la revisión del PR 64: hoy no se ve, pero volvería sin otra aprobación."""
    oferta, foto = publicar_con_foto(motor, almacen, norte, "vuelve")
    reserva = reservar(norte, oferta) if caso == "ya reservada" else None
    if caso == "ya oculta":
        visibilidad(norte, oferta, "ocultar")
    lista = marcar(todo(motor), r.FOTO, foto)
    if caso == "se reserva al conciliar":
        reserva = reservar(norte, oferta)
        # Lo que se conoce ahora de la oferta se vuelve a confirmar; la foto sigue como baja.
        lista |= {k: v for k, v in todo(motor).items() if v.clase == r.OFERTA}

    codigo, salida = comando("reabrir", lista)
    assert (codigo, "foto VUELVE: se anotó como baja y todavía no se cargó" in salida) == (1, True)
    assert salida.count("foto VUELVE") == 1
    assert marca.exists()

    revocar(norte, foto)
    assert comando("reabrir", lista) == (0, "Lo público volvió a abrir\n")
    if reserva:
        liberar(norte, oferta, reserva)
    else:
        visibilidad(norte, oferta, "mostrar")
    publico = f"/api/v1/publico/{slug(motor, norte)}/ofertas/vuelve"
    assert norte.cliente.get(publico).json()["estado"] == "disponible"
    assert norte.cliente.get(f"{publico}/imagenes/{foto}").status_code in (404, 410)


def test_una_oculta_que_se_habia_retirado_no_se_puede_volver_a_mostrar(
    motor: Engine, norte: Sesion, marca: Path, comando: Comando
) -> None:
    oferta = publicar(norte, "oculta")
    visibilidad(norte, oferta, "ocultar")
    lista = marcar(todo(motor), r.OFERTA, oferta)
    codigo, salida = comando("reabrir", lista)
    assert (codigo, "oferta OCULTA: se anotó como baja" in salida) == (1, True)
    visibilidad(norte, oferta, "retirar")
    assert comando("reabrir", lista)[0] == 0


@pytest.mark.parametrize("situacion", ["disponible", "reservada", "oculta", "protegida"])
def test_una_exacta_con_el_permiso_retirado_frena_hasta_cargarlo(
    situacion: str, motor: Engine, norte: Sesion, marca: Path, comando: Comando
) -> None:
    """El permiso se retira por comando (OP-P): acá se escribe lo mismo que deja en la base."""
    oferta, revision, version = lista_para_enviar(norte, norte, "exacta")
    with motor.begin() as conexion:
        datos = {"a": norte.agencia, "r": revision, "p": norte.persona}
        for orden in (
            "INSERT INTO ubicacion (agencia_id, id, revision_id, precision, punto_privado,"
            " punto_publico, entrada, entrada_confirmada_en, entrada_confirmada_por)"
            " SELECT :a, gen_random_uuid(), :r, 'exacta', p, p, p, now(), autor_id FROM revision,"
            " (SELECT ST_SetSRID(ST_MakePoint(-59.1, -37.3), 4326) AS p) AS punto"
            " WHERE agencia_id = :a AND id = :r",
            "INSERT INTO permiso_precision (agencia_id, revision_id, entrada, evidencia,"
            " responsable_id, desde, hasta) SELECT u.agencia_id, u.revision_id, u.entrada,"
            " 'Folio 9', v.autor_id, now() - interval '1 day', now() + interval '1 day'"
            " FROM ubicacion u JOIN revision v ON v.agencia_id = u.agencia_id"
            " AND v.id = u.revision_id WHERE u.agencia_id = :a AND u.revision_id = :r",
        ):
            conexion.execute(text(orden), datos)
    # La ubicación cambió: el permiso de difusión se confirma de nuevo.
    version = norte.permiso(oferta, revision, version).json()["version_oferta"]
    aprobar(norte, oferta, revision, version)
    if situacion == "reservada":
        reservar(norte, oferta)
    if situacion == "oculta":
        visibilidad(norte, oferta, "ocultar")
    lista = marcar(todo(motor), r.EXACTA, revision)
    codigo, salida = comando("reabrir", lista)
    assert (codigo, "ubicación exacta EXACTA: se anotó como baja" in salida) == (1, True)
    if situacion == "protegida":
        # Protegerla también la saca: la barrera no deja volver a mostrar esa revisión.
        visibilidad(norte, oferta, "proteger_ubicacion")
        lista |= {k: v for k, v in todo(motor).items() if v.clase == r.OFERTA}
        assert comando("reabrir", lista)[0] == 0
        return
    with motor.begin() as conexion:
        conexion.execute(
            text(
                "UPDATE permiso_precision SET revocada_en = now(), revocada_por = responsable_id,"
                " motivo_revocacion = 'Retirado' WHERE agencia_id = :a AND revision_id = :r"
            ),
            datos,
        )
    assert comando("reabrir", lista)[0] == 0


def test_lo_que_aparece_o_cambia_despues_frena(
    motor: Engine, norte: Sesion, marca: Path, comando: Comando
) -> None:
    oferta = publicar(norte, "antes")
    lista = todo(motor)
    publicar(norte, "nueva")
    codigo, salida = comando("reabrir", lista)
    assert (codigo, "oferta NUEVA: no estaba en la lista" in salida) == (1, True)
    lista = todo(motor)
    version = norte.leer(oferta)["version"]
    hecho(norte.pedir("POST", f"/ofertas/{oferta}/reservas", {"confirmado": True}, version=version))
    codigo, salida = comando("reabrir", lista)
    assert (codigo, "oferta ANTES: cambió después de confirmarlo" in salida) == (1, True)
    assert marca.exists()


def test_una_foto_que_no_llego_al_respaldo_frena(
    motor: Engine, almacen: Guardadas, norte: Sesion, marca: Path, comando: Comando
) -> None:
    publicar_con_foto(motor, almacen, norte, "sin-foto")
    lista = todo(motor)
    almacen.existentes.clear()
    codigo, salida = comando("reabrir", lista)
    assert (codigo, "falta en el almacén la foto 1 de SIN-FOTO" in salida) == (1, True)
    assert marca.exists()


def test_otra_migracion_frena(
    motor: Engine, agencias: DosAgencias, marca: Path, comando: Comando
) -> None:
    lista = todo(motor)
    with motor.begin() as conexion:
        conexion.execute(text("UPDATE alembic_version SET version_num = '0001'"))
    codigo, salida = comando("reabrir", lista)
    assert (codigo, "la base está en la migración 0001" in salida) == (1, True)
    assert marca.exists()


def test_el_unico_encargado_no_se_suspende_solo(
    motor: Engine, agencias: DosAgencias, marca: Path, comando: Comando
) -> None:
    una, otra = agencias
    lista = marcar(todo(motor), r.ACCESO, una.membresia)
    codigo, salida = comando("panel", lista)
    assert (codigo, "se quedaría sin encargado" in salida) == (1, True)
    assert estado(motor, "membresia", una.membresia) == "activa"
    # La inmobiliaria entera, y la otra puede abrir.
    lista = marcar(todo(motor), r.INMOBILIARIA, una.id)
    assert comando("panel", lista) == (0, "Suspendidas: 1 inmobiliarias y 0 accesos\n")
    assert estado(motor, "agencia", una.id) == "suspendida"
    assert estado(motor, "agencia", otra.id) == "activa"
    assert comando("reabrir", lista)[0] == 0


def test_quien_esta_en_dos_solo_pierde_la_marcada(
    motor: Engine, agencias: DosAgencias, marca: Path, comando: Comando
) -> None:
    una, otra = agencias
    persona, en_una, en_otra = sumar(motor, una, "vendedor"), uuid4(), uuid4()
    with motor.begin() as conexion:
        en_una = conexion.scalar(
            text("SELECT id FROM membresia WHERE persona_id = :p"), {"p": persona}
        )
        conexion.execute(
            text(
                "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
                " VALUES (:a, :id, :p, 'vendedor', 'activa', :p)"
            ),
            {"a": otra.id, "id": en_otra, "p": persona},
        )
    assert comando("panel", marcar(todo(motor), r.ACCESO, en_una))[0] == 0
    assert estado(motor, "membresia", en_una) == "suspendida"
    assert estado(motor, "membresia", en_otra) == "activa"


def test_sin_decidir_no_cambia_nada(
    motor: Engine, agencias: DosAgencias, marca: Path, comando: Comando
) -> None:
    vendedor = sumar(motor, agencias[0], "vendedor")
    with motor.connect() as conexion:
        membresia = conexion.scalar(
            text("SELECT id FROM membresia WHERE persona_id = :p"), {"p": vendedor}
        )
    lista = marcar(todo(motor), r.ACCESO, membresia)
    pendiente = {
        k: replace(v, decision="") if v.id == str(agencias[1].membresia) else v
        for k, v in lista.items()
    }
    codigo, salida = comando("panel", pendiente)
    assert (codigo, "falta decidir" in salida) == (1, True)
    assert estado(motor, "membresia", membresia) == "activa"


def test_el_panel_no_corre_en_un_entorno_abierto(
    motor: Engine, agencias: DosAgencias, marca: Path, comando: Comando
) -> None:
    marca.unlink()
    codigo, salida = comando("panel", todo(motor))
    assert (codigo, salida) == (1, "Este entorno no está en conciliación\n")
