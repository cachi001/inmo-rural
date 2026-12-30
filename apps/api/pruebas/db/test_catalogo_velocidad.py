"""Aceptación de C-18b: la función nueva devuelve lo mismo que la anterior y usa los índices.

Acá se comprueba el recorrido y no el tiempo, que depende de la máquina: ese lo mide
`ensayo_de_carga.py`.
"""

import json
from collections.abc import Callable, Iterator
from itertools import product
from typing import Any

import pytest
from alembic import command
from alembic.config import Config
from carteras import analizar, cargar, slug_de
from sqlalchemy import Connection, Engine, text

from ensayo import Agencia, CrearBase, abrir
from inmorural_api.catalogo.filtros import cursor_de, valores
from inmorural_api.catalogo.modelos import Busqueda
from inmorural_api.catalogo.rutas import CATALOGO
from inmorural_api.db.migraciones.versions import v0015_catalogo
from inmorural_api.db.migraciones.versions import v0017_velocidad_del_catalogo as nueva
from inmorural_api.db.migrar import configuracion, migrar
from inmorural_api.db.usuarios import MIGRACIONES
from inmorural_comun.base import crear_motor

pytestmark = pytest.mark.integracion

VENTANA = "-62,-37,-58,-33"
FILTROS: list[dict[str, Any]] = [
    {},
    {"tipo": "campo"},
    {"operacion": "alquiler"},
    {"zona": "cordoba"},
    {"zona": "no existe"},
    {"medida": "ofrecida", "min_m2": "500000.0000", "minimo_exclusivo": True},
    {"medida": "ofrecida", "min_m2": "500000.0000"},
    {"medida": "ofrecida", "max_m2": "500000.0000"},
    {"medida": "cubierta", "min_m2": "120.0000", "max_m2": "120.0000"},
    {"medida": "terreno", "max_m2": "450.0000", "tipo": "casa"},
    {"moneda": "ARS"},
    {"moneda": "USD", "max_total": "9000.00"},
    {"moneda": "USD", "max_ha": "3000.00"},
    {"moneda": "USD", "max_ha": "3000.00", "max_total": "900000.00", "operacion": "venta"},
]


@pytest.fixture(scope="module")
def motor(crear_base: CrearBase, claves: dict[str, str]) -> Iterator[Engine]:
    base = crear_base()
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as propio:
        migrar(propio)
    administrador = crear_motor(usuario="inmorural", base=base, limite_de_consulta=0)
    yield administrador
    administrador.dispose()


@pytest.fixture(scope="module")
def carteras(motor: Engine) -> tuple[Agencia, Agencia, Agencia]:
    """Con 5.000, 1.500 y 50 publicadas."""
    with motor.begin() as conexion:
        grande, mediana, chica = (cargar(conexion, n) for n in (10_000, 3_000, 100))
    analizar(motor)
    return grande, mediana, chica


def crear_otra(conexion: Connection, nombre: str, funcion: str) -> None:
    """La misma función con otro nombre, con el mismo dueño."""
    conexion.exec_driver_sql(funcion.replace("catalogo_publico(", f"{nombre}(", 1))
    firma = v0015_catalogo.FIRMA.replace("catalogo_publico", nombre)
    conexion.exec_driver_sql(f"ALTER FUNCTION {firma} OWNER TO inmorural_funciones")


def leer(conexion: Connection, funcion: str, slug: str, busqueda: Busqueda) -> list[dict[str, Any]]:
    consulta = text(CATALOGO.text.replace("catalogo_publico", funcion))
    return [dict(f) for f in conexion.execute(consulta, valores(slug, busqueda)).mappings()]


def comparar(conexion: Connection, agencia: Agencia, funcion: str) -> tuple[int, bool]:
    """Recorre todas las páginas con las dos, hasta que difieran. Devuelve cuántas miró."""
    miradas = 0
    slug = slug_de(agencia)
    for filtros, ventana in product(FILTROS, (None, VENTANA)):
        busqueda = Busqueda(**filtros, bbox=ventana, limite=100)
        while True:
            antes = leer(conexion, "catalogo_anterior", slug, busqueda)
            ahora = leer(conexion, funcion, slug, busqueda)
            if ventana is None:
                assert {f.pop("sin_punto") for f in ahora} == {0}
                for fila in antes:
                    fila.pop("sin_punto")
            miradas += 1
            if antes != ahora:
                return miradas, False
            if len(antes) <= busqueda.limite:
                break
            cursor = cursor_de(slug, busqueda, antes[busqueda.limite - 1]["referencia"])
            busqueda = busqueda.model_copy(update={"cursor": cursor})
    return miradas, True


# Mismo resultado -------------------------------------------------------------------------


def test_devuelve_lo_mismo_que_la_anterior(
    motor: Engine, carteras: tuple[Agencia, Agencia, Agencia]
) -> None:
    with motor.connect() as conexion:
        crear_otra(conexion, "catalogo_anterior", nueva.ANTERIOR)
        for agencia, minimo in ((carteras[1], 100), (carteras[2], len(FILTROS) * 2)):
            miradas, iguales = comparar(conexion, agencia, "catalogo_publico")
            assert miradas >= minimo
            assert iguales
        # Hay exactas publicadas en los cinco casos: vigente, vencido, por empezar, revocado y sin
        # permiso.
        casos = conexion.execute(
            text(
                "SELECT count(*) FILTER (WHERE p.revision_id IS NULL),"
                " count(*) FILTER (WHERE p.revocada_en IS NOT NULL),"
                " count(*) FILTER (WHERE p.hasta <= now()),"
                " count(*) FILTER (WHERE p.desde > now()),"
                " count(*) FILTER (WHERE p.revocada_en IS NULL AND p.desde <= now()"
                " AND now() < p.hasta)"
                " FROM oferta o JOIN ubicacion u ON u.agencia_id = o.agencia_id"
                " AND u.revision_id = o.revision_publica_id AND u.precision = 'exacta'"
                " LEFT JOIN permiso_precision p ON p.agencia_id = u.agencia_id"
                " AND p.revision_id = u.revision_id WHERE o.visibilidad = 'publicada'"
            )
        ).one()
        assert all(casos), casos


@pytest.mark.parametrize(
    ("bien", "mal"),
    [
        (" AND p.revocada_en IS NULL", ""),
        ("AND statement_timestamp() < p.hasta", ""),
        ("coalesce(f_exclusivo, false)", "false"),
        ("ORDER BY f.creado_en DESC, f.id DESC", "ORDER BY f.creado_en DESC, f.id"),
        ("WHERE punto_publico IS NULL) END", "WHERE punto_publico IS NOT NULL) END"),
    ],
)
def test_la_comparacion_nota_una_diferencia(
    motor: Engine, carteras: tuple[Agencia, Agencia, Agencia], bien: str, mal: str
) -> None:
    funcion = nueva.ENCABEZADO + nueva.CUERPO
    assert funcion.count(bien) == 1
    with motor.connect() as conexion:
        crear_otra(conexion, "catalogo_anterior", nueva.ANTERIOR)
        crear_otra(conexion, "catalogo_cambiado", funcion.replace(bien, mal))
        assert not comparar(conexion, carteras[1], "catalogo_cambiado")[1]


# Recorrido -------------------------------------------------------------------------------


def nodos(plan: dict[str, Any]) -> Iterator[dict[str, Any]]:
    yield plan
    for hijo in plan.get("Plans", []):
        yield from nodos(hijo)


class Planes:
    """Los planes reales de la función: `EXPLAIN` sobre ella no muestra lo que hace adentro."""

    def __init__(self, conexion: Connection) -> None:
        self.conexion = conexion
        self._avisos: list[str] = []
        propia = conexion.connection.driver_connection
        assert propia is not None
        propia.add_notice_handler(lambda aviso: self._avisos.append(aviso.message_primary or ""))
        for orden in (
            "LOAD 'auto_explain'",
            "SET auto_explain.log_min_duration = 0",
            "SET auto_explain.log_nested_statements = on",
            "SET auto_explain.log_analyze = on",
            "SET auto_explain.log_format = json",
            "SET client_min_messages = log",
        ):
            conexion.exec_driver_sql(orden)

    def de(self, agencia: Agencia, **filtros: Any) -> list[dict[str, Any]]:  # noqa: ANN401
        self._avisos.clear()
        leer(self.conexion, "catalogo_publico", slug_de(agencia), Busqueda(**filtros))
        planes = [json.loads(a[a.index("{") :]) for a in self._avisos if "elegidas" in a]
        assert len(planes) == 1, self._avisos
        return list(nodos(planes[0]["Plan"]))


def leidas(plan: list[dict[str, Any]], tabla: str) -> float:
    """Filas que se sacaron de la tabla, contando las que después se descartan."""
    return sum(
        (n["Actual Rows"] + n.get("Rows Removed by Filter", 0)) * n["Actual Loops"]
        for n in plan
        if n.get("Relation Name") == tabla
    )


@pytest.fixture
def planes(motor: Engine) -> Iterator[Planes]:
    with motor.connect() as conexion:
        yield Planes(conexion)
        conexion.invalidate()


@pytest.mark.parametrize("limite", [1, 25])
def test_una_pagina_no_recorre_la_cartera(
    planes: Planes, carteras: tuple[Agencia, Agencia, Agencia], limite: int
) -> None:
    grande, _, chica = carteras
    # Desde la sexta llamada, PostgreSQL podría pasar a un plan general, sin mirar los filtros.
    for _ in range(8):
        plan = planes.de(grande, limite=limite)
        assert "oferta_catalogo" in {n.get("Index Name") for n in plan}
        assert not [n for n in plan if n["Node Type"] == "Sort" and n["Actual Rows"] > 101]
        assert leidas(plan, "oferta") <= 2 * (limite + 1) + 10
    # La chica no paga por la grande.
    assert leidas(planes.de(chica, limite=limite), "oferta") <= 101


def test_una_ventana_usa_el_indice_espacial(
    planes: Planes, carteras: tuple[Agencia, Agencia, Agencia]
) -> None:
    for _ in range(8):
        plan = planes.de(carteras[0], bbox="-61.5,-36.5,-61,-36")
        assert "ubicacion_publica" in {n.get("Index Name") for n in plan}


# Migración -------------------------------------------------------------------------------

DEFINICION = text(
    "SELECT pg_get_functiondef(oid), proowner::regrole::text, proacl::text"
    " FROM pg_proc WHERE proname = 'catalogo_publico'"
)
PERMISOS = text(
    "SELECT array_agg(linea ORDER BY linea) FROM ("
    " SELECT concat_ws(' ', grantee, table_name, privilege_type) AS linea"
    " FROM information_schema.role_table_grants WHERE table_schema = 'public'"
    " UNION ALL SELECT concat_ws(' ', grantee, table_name, column_name, privilege_type)"
    " FROM information_schema.column_privileges WHERE table_schema = 'public'"
    " UNION ALL SELECT concat_ws(' ', tablename, policyname, roles::text, cmd, qual)"
    " FROM pg_policies) t"
)
INDICES = text(
    "SELECT indexname, indexdef FROM pg_indexes"
    " WHERE indexname IN ('oferta_catalogo', 'ubicacion_publica') ORDER BY indexname"
)


def test_subir_y_bajar_no_cambia_permisos(crear_base: CrearBase, claves: dict[str, str]) -> None:
    base = crear_base()
    administrador = crear_motor(usuario="inmorural", base=base)

    def foto() -> tuple[Any, ...]:
        with administrador.connect() as conexion:
            return (
                tuple(conexion.execute(DEFINICION).one()),
                conexion.scalar(PERMISOS),
                [tuple(f) for f in conexion.execute(INDICES)],
            )

    def ir(mover: Callable[[Config, str], None], a: str) -> None:
        with (
            abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor,
            motor.connect() as conexion,
        ):
            config = configuracion()
            config.attributes["conexion"] = conexion
            mover(config, a)

    ir(command.upgrade, "0016")
    anterior = foto()
    ir(command.upgrade, "0017")
    subida = foto()
    assert subida[0][1:] == anterior[0][1:]
    assert subida[1] == anterior[1]
    assert [nombre for nombre, _ in subida[2]] == ["oferta_catalogo", "ubicacion_publica"]
    # El espacial solo tiene el punto público, y nunca el de una exacta.
    espacial = subida[2][1][1]
    assert "(punto_publico)" in espacial
    assert "<> 'exacta'" in espacial
    ir(command.downgrade, "0016")
    assert foto() == anterior
    administrador.dispose()
