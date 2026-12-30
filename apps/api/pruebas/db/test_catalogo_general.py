"""Aceptación de C-19b: el catálogo de todas las inmobiliarias (E04_07), con PostGIS real."""

from collections.abc import Iterator
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, text
from test_catalogo import TODO, ZONA, Cartera, ajena, app, cartera, cliente  # noqa: F401

from comparacion import validador
from ensayo import CrearBase, abrir
from inmorural_api.catalogo.filtros import valores_generales
from inmorural_api.catalogo.modelos import Busqueda
from inmorural_api.catalogo.rutas import GENERAL
from inmorural_api.db.grupos import Grupos
from inmorural_api.db.migrar import migrar
from inmorural_api.db.usuarios import API, MIGRACIONES
from inmorural_comun.base import crear_motor

pytestmark = pytest.mark.integracion

RUTA = "/api/v1/publico/ofertas"


# Una base propia: la lista cruza agencias y acá se suspenden las que no son de la prueba.
@pytest.fixture(scope="module")
def base(crear_base: CrearBase, claves: dict[str, str]) -> str:
    nombre = crear_base()
    with abrir(MIGRACIONES, claves[MIGRACIONES], nombre) as motor:
        migrar(motor)
    return nombre


@pytest.fixture(scope="module")
def grupos(base: str, claves: dict[str, str]) -> Iterator[Grupos]:
    abiertos = Grupos.abrir(usuario=API, clave=claves[API], base=base)
    yield abiertos
    abiertos.cerrar()


@pytest.fixture(scope="module")
def administrador(base: str) -> Iterator[Engine]:
    motor = crear_motor(usuario="inmorural", base=base, conexiones=2)
    yield motor
    motor.dispose()


@pytest.fixture(autouse=True)
def vacio(administrador: Engine) -> None:
    """La lista cruza agencias: las de otras pruebas de la misma base no pueden verse."""
    with administrador.begin() as conexion:
        conexion.execute(text("UPDATE agencia SET estado = 'suspendida' WHERE estado = 'activa'"))


@pytest.fixture
def dos(cartera: Cartera, ajena: Cartera, administrador: Engine) -> tuple[Cartera, Cartera]:  # noqa: F811
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE agencia SET estado = 'activa' WHERE id IN (:a, :b)"),
            {"a": cartera.agencia.id, "b": ajena.agencia.id},
        )
    return cartera, ajena


def pedir(cliente: TestClient, **filtros: Any) -> dict[str, Any]:  # noqa: ANN401, F811
    r = cliente.get(RUTA, params=filtros)
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    return dict(r.json())


def claves(pagina: dict[str, Any]) -> list[tuple[str, str]]:
    """Qué agencia y qué referencia es cada una, según su enlace."""
    return [(i["url"].split("/")[-2], i["referencia"]) for i in pagina["items"]]


def test_las_dos_agencias_de_la_mas_nueva_a_la_mas_vieja(
    dos: tuple[Cartera, Cartera],
    cliente: TestClient,  # noqa: F811
    contrato: dict[str, Any],
) -> None:
    una, otra = dos
    una.sumar("primera")
    otra.sumar("segunda")
    una.sumar("tercera")
    pagina = pedir(cliente)
    validador(contrato, "PaginaFicha").validate(pagina)
    assert claves(pagina) == [
        (una.slug, "tercera"),
        (otra.slug, "segunda"),
        (una.slug, "primera"),
    ]
    assert "siguiente" not in pagina
    assert "sin_punto" not in pagina


def test_cada_una_dice_lo_mismo_que_en_su_catalogo(
    dos: tuple[Cartera, Cartera],
    cliente: TestClient,  # noqa: F811
) -> None:
    """Ningún dato que E04_01 no muestre."""
    una, otra = dos
    una.sumar("misma", precision="exacta")
    otra.sumar("misma")
    de_cada_una = otra.pagina()["items"] + una.pagina()["items"]
    assert pedir(cliente)["items"] == de_cada_una
    assert "-61.123456" not in cliente.get(RUTA).text
    assert "-35.654321" not in cliente.get(RUTA).text


def test_lo_que_no_corresponde_no_aparece_ni_se_cuenta(
    dos: tuple[Cartera, Cartera],
    cliente: TestClient,  # noqa: F811
    administrador: Engine,
) -> None:
    una, otra = dos
    for de in dos:
        de.sumar("visible")
        for visibilidad in ("borrador", "oculta", "retirada"):
            de.sumar(visibilidad, visibilidad=visibilidad, punto=None)
        for disponibilidad, operacion in (
            ("reservada", "venta"),
            ("vendida", "venta"),
            ("alquilada", "alquiler"),
        ):
            de.sumar(disponibilidad, disponibilidad=disponibilidad, operacion=operacion, punto=None)
    una.sumar("exacta-vencida", precision="exacta")
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE permiso_precision SET hasta = now() WHERE agencia_id = :a"),
            {"a": una.agencia.id},
        )
    assert claves(pedir(cliente)) == [(otra.slug, "visible"), (una.slug, "visible")]
    assert pedir(cliente, bbox=TODO)["sin_punto"] == 0
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE agencia SET estado = 'suspendida' WHERE id = :a"), {"a": otra.agencia.id}
        )
    assert claves(pedir(cliente)) == [(una.slug, "visible")]


def test_sin_nada_publicado_es_una_lista_vacia(
    cliente: TestClient,  # noqa: F811
) -> None:
    assert pedir(cliente) == {"items": []}
    assert pedir(cliente, bbox=TODO) == {"items": [], "sin_punto": 0}


def test_los_filtros_valen_para_todas(
    dos: tuple[Cartera, Cartera],
    cliente: TestClient,  # noqa: F811
) -> None:
    una, otra = dos
    una.sumar("campo", zona="Sierras de Córdoba")
    otra.sumar("lote", tipo="lote", zona="Córdoba norte")
    otra.sumar("lejos", punto=None, zona="Pergamino")
    assert {r for _, r in claves(pedir(cliente, zona="cordoba"))} == {"campo", "lote"}
    assert claves(pedir(cliente, tipo="lote")) == [(otra.slug, "lote")]
    alrededor = f"{ZONA[0] - 0.1},{ZONA[1] - 0.1},{ZONA[0] + 0.1},{ZONA[1] + 0.1}"
    pagina = pedir(cliente, bbox=alrededor)
    assert {r for _, r in claves(pagina)} == {"campo", "lote"}
    assert pagina["sin_punto"] == 1
    r = cliente.get(RUTA, params={"max_total": "1.00"})
    assert (r.status_code, r.json()["campos"]) == (400, ["moneda"])


@pytest.mark.parametrize("misma_fecha", [False, True])
def test_paginar_con_la_misma_referencia_en_dos_agencias(
    dos: tuple[Cartera, Cartera],
    cliente: TestClient,  # noqa: F811
    administrador: Engine,
    misma_fecha: bool,
) -> None:
    for numero in range(7):
        for de in dos:
            de.sumar(f"p-{numero}")
    if misma_fecha:
        with administrador.begin() as conexion:
            conexion.execute(text("UPDATE oferta SET creado_en = '2026-12-01'"))
    todas = claves(pedir(cliente, limite=100))
    vistas: list[tuple[str, str]] = []
    cursor: dict[str, str] = {}
    for _ in range(14):
        pagina = pedir(cliente, limite=3, **cursor)
        vistas += claves(pagina)
        if "siguiente" not in pagina:
            break
        cursor = {"cursor": pagina["siguiente"]}
    assert vistas == todas
    assert len(set(vistas)) == 14


def test_un_cursor_no_sirve_en_otra_busqueda_ni_en_otro_catalogo(
    dos: tuple[Cartera, Cartera],
    cliente: TestClient,  # noqa: F811
) -> None:
    una, otra = dos
    for numero in range(3):
        una.sumar(f"p-{numero}")
        otra.sumar(f"p-{numero}")
    general = pedir(cliente, limite=2)["siguiente"]
    propio = una.pagina(limite=2)["siguiente"]
    for filtros in ({"cursor": general, "tipo": "campo"}, {"cursor": propio}, {"cursor": "x"}):
        r = cliente.get(RUTA, params=filtros)
        assert (r.status_code, r.json()["campos"]) == (400, ["cursor"])
    assert una.pedir(cursor=general).status_code == 400


def test_la_funcion_es_acotada(administrador: Engine) -> None:
    with administrador.connect() as conexion:
        fila = conexion.execute(
            text(
                "SELECT proowner::regrole::text AS duenio, prosecdef, proconfig, proargnames,"
                " provolatile,"
                " has_function_privilege('inmorural_api', oid, 'EXECUTE') AS api,"
                " has_function_privilege('inmorural_trabajador', oid, 'EXECUTE') AS trabajador,"
                " EXISTS (SELECT FROM aclexplode(proacl) p WHERE p.grantee = 0) AS de_todos"
                " FROM pg_proc WHERE proname = 'catalogo_publico_general'"
            )
        ).one()
    assert fila.duenio == "inmorural_funciones"
    assert fila.prosecdef
    assert fila.provolatile == "s"
    assert fila.proconfig == [
        "search_path=pg_catalog, pg_temp",
        "plan_cache_mode=force_custom_plan",
    ]
    assert fila.api
    assert not fila.trabajador
    assert not fila.de_todos
    assert not {n for n in fila.proargnames if "privado" in n or "entrada" in n}


def test_la_primera_pagina_usa_su_indice(
    dos: tuple[Cartera, Cartera], administrador: Engine
) -> None:
    """`EXPLAIN` sobre la función no muestra lo de adentro: lo anota `auto_explain`."""
    for numero in range(5):
        for de in dos:
            de.sumar(f"p-{numero}")
    avisos: list[str] = []
    with administrador.connect() as conexion:
        propia = conexion.connection.driver_connection
        assert propia is not None
        propia.add_notice_handler(lambda aviso: avisos.append(aviso.message_primary or ""))
        for orden in (
            "LOAD 'auto_explain'",
            "SET auto_explain.log_min_duration = 0",
            "SET auto_explain.log_nested_statements = on",
            "SET auto_explain.log_format = json",
            "SET client_min_messages = log",
            # Con tan pocas filas, recorrer la tabla entera sería más barato.
            "SET enable_seqscan = off",
            "SET enable_sort = off",
        ):
            conexion.exec_driver_sql(orden)
        consulta = valores_generales(Busqueda(limite=3))
        assert len(conexion.execute(GENERAL, consulta).all()) == 4
        conexion.invalidate()
    assert any('"oferta_catalogo_general"' in a for a in avisos if "elegidas" in a)
