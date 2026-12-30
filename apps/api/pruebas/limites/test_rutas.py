"""Todas las operaciones pasan por un turno, y el turno termina antes de enviar la respuesta."""

import asyncio
from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.dependencies.models import Dependant
from fastapi.routing import iter_route_contexts
from starlette.types import Message

import inmorural_api
from inmorural_api.auth.dependencias import _identidad
from inmorural_api.conciliacion import ABIERTO, CERRADAS
from inmorural_api.db.grupos import Grupos, _escritura
from inmorural_api.errores import instalar_errores
from inmorural_api.limites.entrada import TURNO
from inmorural_api.limites.tipos import BAJAS, CATALOGO, DE_CADA_OPERACION, SIN_SESION, tipo_de
from inmorural_api.registro import registrar_modulos


@pytest.fixture(scope="module")
def app() -> FastAPI:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    registrar_modulos(aplicacion, inmorural_api)
    return aplicacion


def dependencias(nodo: Dependant) -> Iterator[object]:
    yield nodo.call
    for hija in nodo.dependencies:
        yield from dependencias(hija)


def operaciones(app: FastAPI) -> dict[str, tuple[str, set[object], object]]:
    """Por operación: el método, todo lo que usa y lo primero que corre."""
    return {
        str(ruta.operation_id): (
            next(iter(ruta.methods or ())),
            set(dependencias(ruta.dependant)),
            ruta.dependant.dependencies[0].call,
        )
        for ruta in iter_route_contexts(app.routes)
        if getattr(ruta, "operation_id", None)
    }


def test_toda_operacion_empieza_por_su_turno(app: FastAPI) -> None:
    rutas = operaciones(app)
    assert len(rutas) > 40
    assert {o for o, (_, _, primera) in rutas.items() if primera is not TURNO.dependency} == set()


def test_la_tabla_coincide_con_las_rutas(app: FastAPI) -> None:
    rutas = operaciones(app)
    assert set(DE_CADA_OPERACION) <= set(rutas)
    # Sin sesión se cuenta por dirección web: una de más dejaría afuera el control por persona.
    assert {o for o, (_, usa, _) in rutas.items() if _identidad not in usa} == set(SIN_SESION)
    escriben = {o for o, (_, usa, _) in rutas.items() if _escritura in usa}
    assert {o for o in escriben if rutas[o][0] == "GET"} == set()
    assert {o for o, (metodo, _, _) in rutas.items() if tipo_de(o, metodo) is BAJAS} == {
        "E02_13",
        "E05_02",
        "E05_04",
        "E07_05",
        "E09_05",
    }


def test_en_conciliacion_solo_sigue_publico_el_pedido_de_alta(app: FastAPI) -> None:
    rutas = operaciones(app)
    assert {o for o, (_, usa, _) in rutas.items() if ABIERTO.dependency not in usa} == set()
    assert set(CERRADAS) <= set(rutas)
    publicas = {o for o, (_, usa, _) in rutas.items() if _identidad not in usa}
    assert publicas - CERRADAS == {"E01_14"}
    # Todo lo que muestra o copia algo publicado, también lo que se sume después.
    assert {o for o in rutas if o.startswith("E04")} <= CERRADAS


@pytest.mark.integracion
def test_una_conexion_lenta_no_retiene_el_turno(app: FastAPI, grupos: Grupos) -> None:
    app.state.grupos = grupos
    presentes: list[int] = []
    codigos: list[int] = []

    async def recibir() -> Message:
        return {"type": "http.request", "body": b"", "more_body": False}

    async def enviar(mensaje: Message) -> None:
        presentes.append(grupos.turnos[CATALOGO.nombre].presentes)
        if mensaje["type"] == "http.response.start":
            codigos.append(mensaje["status"])

    ruta = "/api/v1/publico/no-existe/ofertas"
    pedido = {
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": "GET",
        "scheme": "https",
        "path": ruta,
        "raw_path": ruta.encode(),
        "query_string": b"",
        "headers": [],
        "server": ("inmorural.localhost", 443),
        "client": ("127.0.0.1", 1),
    }
    asyncio.run(app(pedido, recibir, enviar))
    assert codigos == [404]
    assert set(presentes) == {0}
