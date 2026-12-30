"""PR43: una inmobiliaria saturada no frena las bajas ni a la otra, con la API y la base reales."""

import asyncio
import struct
import time
import zlib
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, contextmanager
from threading import Event, Thread
from typing import Any
from uuid import uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sesion import COMPLETO, PERMISO, Sesion
from sqlalchemy import Engine, text

import inmorural_api
from ensayo import DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.limites.tipos import (
    BAJAS,
    CARGAS,
    CATALOGO,
    CUENTAS,
    FOTOS,
    GUARDADOS,
    LECTURAS,
    Tipo,
)
from inmorural_api.registro import registrar_modulos
from inmorural_comun.base import CupoAgotado

pytestmark = pytest.mark.integracion

BAJA_COMO_MUCHO = 1.5
FOTOS_JUNTAS = 45


class AlmacenLento:
    """Entrega cada foto recién cuando la prueba lo permite."""

    def __init__(self) -> None:
        self.sigue = Event()
        self.sigue.set()
        self.pedidas = 0

    def leer(self, clave: str) -> bytes:
        self.pedidas += 1
        self.sigue.wait(timeout=20)
        return clave.encode()

    def guardar(self, clave: str, contenido: bytes, tipo: str) -> None:
        """Recibe la foto."""


@pytest.fixture
def almacen() -> AlmacenLento:
    return AlmacenLento()


@pytest.fixture
def cliente(grupos: Grupos, firmante: Firmante, almacen: AlmacenLento) -> Iterator[TestClient]:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    registrar_modulos(aplicacion, inmorural_api)
    aplicacion.add_api_route("/sin-base", lambda: "bien")
    aplicacion.state.grupos = grupos
    aplicacion.state.almacen = almacen
    aplicacion.state.clerk = firmante.configuracion()
    # Dentro del bloque, todos los pedidos comparten el bucle y los hilos, como en el servidor.
    with TestClient(aplicacion) as abierto:
        yield abierto


@pytest.fixture
def sesiones(
    cliente: TestClient, firmante: Firmante, agencias: DosAgencias
) -> tuple[Sesion, Sesion]:
    a, b = (Sesion(cliente, firmante, x.id, x.persona) for x in agencias)
    return a, b


def publicar(sesion: Sesion, referencia: str, administrador: Engine) -> tuple[str, str]:
    """Una oferta publicada con una foto ya autorizada. Devuelve su identificador y la foto."""
    oferta = str(sesion.oferta(referencia)["id"])
    revision = str(sesion.guardar(oferta, 1, COMPLETO)["id"])
    foto = uuid4()
    with administrador.begin() as conexion:
        for orden in (
            "INSERT INTO archivo (agencia_id, id, revision_origen_id, clave, tipo, bytes, estado,"
            " copia, derecho, actor_id) SELECT :a, :f, :r, 'original-' || :f, 'image/jpeg', 1,"
            " 'autorizado', 'copia-' || :f, 'Permiso inventado', autor_id FROM revision"
            " WHERE agencia_id = :a AND id = :r",
            "INSERT INTO foto_revision (agencia_id, id, revision_id, archivo_id, posicion)"
            " VALUES (:a, :f, :r, :f, 1)",
        ):
            conexion.execute(text(orden), {"a": sesion.agencia, "f": foto, "r": revision})
    sesion.permiso(oferta, revision, 2, PERMISO)
    for accion in ("enviar", "aprobar"):
        r = sesion.decidir(oferta, revision, accion, sesion.leer(oferta)["version"])
        assert r.status_code == 200, r.text
    return oferta, str(foto)


def slug_de(sesion: Sesion, administrador: Engine) -> str:
    with administrador.connect() as conexion:
        consulta = text("SELECT slug FROM agencia WHERE id = :a")
        return str(conexion.scalar(consulta, {"a": sesion.agencia}))


def cambiar(sesion: Sesion, oferta: str, accion: str, version: int) -> Any:  # noqa: ANN401
    cuerpo = {"accion": accion, "motivo": "Lo pidió el propietario"}
    return sesion.pedir("POST", f"/ofertas/{oferta}/visibilidad", cuerpo, version=version)


def test_fotos_lentas_no_demoran_una_baja(
    sesiones: tuple[Sesion, Sesion],
    cliente: TestClient,
    almacen: AlmacenLento,
    administrador: Engine,
) -> None:
    a, _ = sesiones
    oferta, foto = publicar(a, "con-fotos", administrador)
    version = a.leer(oferta)["version"]
    slug = slug_de(a, administrador)
    ruta = f"/api/v1/publico/{slug}/ofertas/con-fotos/imagenes/{foto}"
    almacen.sigue.clear()
    with ThreadPoolExecutor(FOTOS_JUNTAS + 1) as hilos:
        fotos = [hilos.submit(cliente.get, ruta) for _ in range(FOTOS_JUNTAS)]
        try:
            time.sleep(1.5)
            assert almacen.pedidas > 0
            inicio = time.monotonic()
            assert hilos.submit(cliente.get, "/sin-base").result(timeout=8).status_code == 200
            baja = hilos.submit(cambiar, a, oferta, "retirar", version).result(timeout=8)
            demora = time.monotonic() - inicio
        finally:
            almacen.sigue.set()
        codigos = {f.result().status_code for f in fotos}
    assert baja.status_code == 200, baja.text
    print(f"\nbaja en {demora * 1000:.0f} ms, fotos {sorted(codigos)}")
    assert demora < BAJA_COMO_MUCHO


# PR43 ------------------------------------------------------------------------------------

TODOS = (CATALOGO, FOTOS, LECTURAS, GUARDADOS, CARGAS)


@contextmanager
def saturada(grupos: Grupos, tipos: tuple[Tipo, ...], agencia: str, slug: str) -> Iterator[None]:
    """La inmobiliaria ocupa todos sus lugares de cada tipo, y las conexiones que le tocan."""
    bucle = asyncio.new_event_loop()
    hilo = Thread(target=bucle.run_forever)
    hilo.start()
    sigue = asyncio.Event()

    async def ocupar(tipo: Tipo) -> None:
        try:
            async with grupos.turnos[tipo.nombre].tomar(
                slug if tipo in (CATALOGO, FOTOS) else agencia
            ):
                await sigue.wait()
        except CupoAgotado:
            pass

    ocupantes = [
        asyncio.run_coroutine_threadsafe(ocupar(tipo), bucle)
        for tipo in tipos
        for _ in range(tipo.por_agencia)
    ]
    conexiones = {CATALOGO: grupos.publica, LECTURAS: grupos.lectura, GUARDADOS: grupos.escritura}
    try:
        for tipo in tipos:
            while grupos.turnos[tipo.nombre].presentes < tipo.por_agencia:
                time.sleep(0.005)
        with ExitStack() as pila:
            for tipo in tipos:
                if tipo in conexiones:
                    for _ in range(tipo.en_curso_por_agencia):
                        pila.enter_context(conexiones[tipo].transaccion())
            yield
    finally:
        bucle.call_soon_threadsafe(sigue.set)
        for ocupante in ocupantes:
            ocupante.result(timeout=10)
        bucle.call_soon_threadsafe(bucle.stop)
        hilo.join()
        bucle.close()
    assert all(grupos.turnos[tipo.nombre].presentes == 0 for tipo in tipos)


def sin_lugar(r: Any) -> None:  # noqa: ANN401
    assert r.status_code == 429, r.text
    assert int(r.headers["retry-after"]) > 0
    assert r.json()["code"] == "demasiados_pedidos"


def png() -> bytes:
    """El más chico posible: un punto."""

    def trozo(tipo: bytes, datos: bytes) -> bytes:
        cuerpo = tipo + datos
        return struct.pack(">I", len(datos)) + cuerpo + struct.pack(">I", zlib.crc32(cuerpo))

    medidas = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    puntos = zlib.compress(b"\x00\x10\x20\x30")
    trozos = trozo(b"IHDR", medidas) + trozo(b"IDAT", puntos) + trozo(b"IEND", b"")
    return b"\x89PNG\r\n\x1a\n" + trozos


def subir(sesion: Sesion, revision: str) -> Any:  # noqa: ANN401
    cabeceras = sesion.firmante.cabeceras(str(sesion.persona)) | {
        "Content-Type": "image/png",
        "Idempotency-Key": str(uuid4()),
        "X-Revision-Id": revision,
    }
    ruta = f"/api/v1/agencias/{sesion.agencia}/archivos"
    return sesion.cliente.post(ruta, headers=cabeceras, content=png())


@pytest.mark.parametrize(
    "tipos", [*((t,) for t in TODOS), TODOS], ids=[*(t.nombre for t in TODOS), "todos"]
)
def test_una_saturada_puede_retirar_y_la_otra_trabaja(
    tipos: tuple[Tipo, ...],
    sesiones: tuple[Sesion, Sesion],
    cliente: TestClient,
    grupos: Grupos,
    administrador: Engine,
) -> None:
    a, b = sesiones
    (de_baja, foto_de_a), (a_reservar, _) = (
        publicar(a, referencia, administrador) for referencia in ("de-baja", "a-reservar")
    )
    a_cerrar, _ = publicar(a, "a-cerrar", administrador)
    _, a_revocar = publicar(a, "con-foto-a-revocar", administrador)
    _, foto_de_b = publicar(b, "de-b", administrador)
    borrador = str(b.oferta("borrador-de-b")["id"])
    revision = str(b.guardar(borrador, 1, COMPLETO)["id"])
    otro = str(a.oferta("borrador-de-a")["id"])
    revision_de_a = str(a.guardar(otro, 1, COMPLETO)["id"])
    version, version_a_reservar, version_a_cerrar = (
        a.leer(x)["version"] for x in (de_baja, a_reservar, a_cerrar)
    )
    slug_a, slug_b = (slug_de(x, administrador) for x in (a, b))
    publico = "/api/v1/publico"
    propios: dict[Tipo, Callable[[], Any]] = {
        CATALOGO: lambda: cliente.get(f"{publico}/{slug_a}/ofertas"),
        FOTOS: lambda: cliente.get(f"{publico}/{slug_a}/ofertas/de-baja/imagenes/{foto_de_a}"),
        LECTURAS: lambda: a.pedir("GET", "/ofertas"),
        GUARDADOS: lambda: a.pedir("PUT", f"/ofertas/{otro}/borrador", COMPLETO, version=2),
        CARGAS: lambda: subir(a, revision_de_a),
    }
    with saturada(grupos, tipos, str(a.agencia), slug_a):
        for tipo in tipos:
            sin_lugar(propios[tipo]())
        inicio = time.monotonic()
        retiro = cambiar(a, de_baja, "retirar", version)
        reserva = a.pedir(
            "POST",
            f"/ofertas/{a_reservar}/reservas",
            {"confirmado": True},
            version=version_a_reservar,
        )
        # Sin reserva previa: si se rechazara, lo vendido seguiría publicado.
        cierre = a.pedir(
            "POST",
            f"/ofertas/{a_cerrar}/cierres",
            {"tipo": "venta", "fecha": "2026-12-27T15:00:00Z"},
            version=version_a_cerrar,
        )
        revocada = a.pedir(
            "POST",
            f"/archivos/{a_revocar}/permiso",
            {"accion": "revocar", "evidencia": "Lo pidió el propietario"},
            version=1,
        )
        demora = time.monotonic() - inicio
        for r in (retiro, reserva, cierre, revocada):
            assert r.status_code == 200, r.text
        assert demora < BAJA_COMO_MUCHO
        # La otra inmobiliaria hace de todo.
        assert cliente.get(f"{publico}/{slug_b}/ofertas").json()["items"]
        assert cliente.get(f"{publico}/{slug_b}/ofertas/de-b").status_code == 200
        foto = cliente.get(f"{publico}/{slug_b}/ofertas/de-b/imagenes/{foto_de_b}")
        assert foto.status_code == 200
        assert b.pedir("GET", "/ofertas").status_code == 200
        assert b.guardar(borrador, 2, COMPLETO)
        assert subir(b, revision).status_code == 201
    # El guardado rechazado no dejó nada: ahora entra con la misma versión.
    assert propios[GUARDADOS]().status_code == 200


def test_las_bajas_de_una_no_dejan_ultima_a_la_otra(
    sesiones: tuple[Sesion, Sesion], grupos: Grupos, administrador: Engine
) -> None:
    a, b = sesiones
    oferta, _ = publicar(b, "de-b", administrador)
    version = b.leer(oferta)["version"]
    with ThreadPoolExecutor(1) as hilos:
        with saturada(grupos, (BAJAS,), str(a.agencia), ""):
            sin_lugar(cambiar(a, str(uuid4()), "retirar", 1))
            baja = hilos.submit(cambiar, b, oferta, "retirar", version)
            time.sleep(0.2)
            esperan = [(p.agencia, p.en_curso) for p in grupos.turnos["bajas"]._esperan]
            assert (str(b.agencia), False) in esperan
        # Termina la que estaba en curso y pasa la de B. El orden se prueba en `test_turnos.py`.
        assert baja.result().status_code == 200


def test_quien_no_es_del_equipo_no_agota_el_cupo(
    sesiones: tuple[Sesion, Sesion], cliente: TestClient, firmante: Firmante, grupos: Grupos
) -> None:
    a, b = sesiones
    ajena = Sesion(cliente, firmante, a.agencia, b.persona)
    with ThreadPoolExecutor(60) as hilos:
        ajenos = [hilos.submit(ajena.pedir, "GET", "/ofertas") for _ in range(60)]
        propio = a.pedir("GET", "/ofertas")
        assert {r.result().status_code for r in ajenos} <= {404, 429}
    assert propio.status_code == 200
    # Sin sesión no se ocupa ningún lugar, ni siquiera con todo agotado.
    with saturada(grupos, (LECTURAS,), str(a.agencia), ""):
        assert cliente.get(f"/api/v1/agencias/{a.agencia}/ofertas").status_code == 401


def test_las_treinta_fotos_de_una_galeria(
    sesiones: tuple[Sesion, Sesion], cliente: TestClient, administrador: Engine
) -> None:
    a, _ = sesiones
    _, foto = publicar(a, "con-fotos", administrador)
    ruta = f"/api/v1/publico/{slug_de(a, administrador)}/ofertas/con-fotos/imagenes/{foto}"
    with ThreadPoolExecutor(30) as hilos:
        codigos = list(hilos.map(lambda _: cliente.get(ruta).status_code, range(30)))
    assert codigos == [200] * 30


def test_un_rechazo_no_deja_nada_y_repetir_registra_una_vez(
    sesiones: tuple[Sesion, Sesion], grupos: Grupos, administrador: Engine
) -> None:
    a, _ = sesiones
    clave, bien = uuid4(), {"codigo": "unico", "tipo": "campo", "fuente": "Panel"}

    def registrados() -> object:
        with administrador.connect() as conexion:
            consulta = text("SELECT count(*) FROM comando WHERE agencia_id = :a AND clave = :c")
            return conexion.scalar(consulta, {"a": a.agencia, "c": clave})

    with saturada(grupos, (GUARDADOS,), str(a.agencia), ""):
        sin_lugar(a.pedir("POST", "/inmuebles", bien, clave))
    assert registrados() == 0
    primera, segunda = (a.pedir("POST", "/inmuebles", bien, clave) for _ in range(2))
    assert primera.status_code == 201
    assert segunda.json()["id"] == primera.json()["id"]
    assert registrados() == 1


def test_las_cuentas_lentas_no_frenan_los_guardados(
    sesiones: tuple[Sesion, Sesion], grupos: Grupos
) -> None:
    a, _ = sesiones
    with saturada(grupos, (CUENTAS,), str(a.agencia), ""):
        assert a.oferta("con-cuentas-lentas")


def test_con_la_base_caida_responde_503_y_no_pierde_lugares(
    clerk: Firmante, cliente_sin_base: TestClient
) -> None:
    ruta = f"/api/v1/agencias/{uuid4()}/ofertas"
    pedidos = [
        cliente_sin_base.get("/api/v1/publico/una/ofertas"),
        cliente_sin_base.get(ruta, headers=clerk.cabeceras("persona")),
    ]
    assert [r.status_code for r in pedidos] == [503, 503]
    turnos = cliente_sin_base.app.state.grupos.turnos  # type: ignore[attr-defined]
    assert {t.presentes for t in turnos.values()} == {0}
