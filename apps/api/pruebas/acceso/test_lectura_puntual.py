"""Aceptación de C-18a: abrir un enlace lee una sola propiedad, tenga la agencia 200 o 20.000.

La regla vive en funciones de la base, y un `EXPLAIN` común no muestra lo que hacen adentro. Por eso
el plan se toma con `auto_explain`, que informa el de cada consulta anidada tal como se ejecutó.

Los tiempos dependen de la máquina: se informan (`pytest -s`) y no hacen fallar la prueba.
"""

import json
from collections.abc import Iterator
from dataclasses import dataclass
from statistics import quantiles
from time import perf_counter
from typing import Any
from uuid import uuid4

import psycopg
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import Engine, text

import inmorural_api
from ensayo import Agencia, CrearBase, DosAgencias, abrir, sembrar
from inmorural_api.db.grupos import Grupos
from inmorural_api.db.migrar import migrar
from inmorural_api.db.usuarios import API, MIGRACIONES
from inmorural_api.errores import instalar_errores
from inmorural_api.publico.rutas import FICHA, IMAGEN, IMAGENES
from inmorural_api.registro import registrar_modulos
from inmorural_comun.base import crear_motor

pytestmark = pytest.mark.integracion

CHICO, GRANDE = 200, 20_000
# Crecen con el inventario. De `agencia` hay dos filas: ahí recorrerlas es lo correcto.
INVENTARIO = {
    "oferta",
    "revision",
    "inmueble",
    "ubicacion",
    "permiso_precision",
    "foto_revision",
    "archivo",
}
# De 8 kB. Un índice de un millón de filas no pasa de cuatro niveles.
PAGINAS_COMO_MUCHO = 200
PEDIDOS = 100
ESTADOS = ("disponible", "reservada", "oculta", "retirada")

# Todas exactas, con permiso y con una foto: es la lectura que más tablas toca.
CARGA = (
    "CREATE TEMP TABLE nueva ON COMMIT DROP AS SELECT n, gen_random_uuid() AS inmueble,"
    " gen_random_uuid() AS oferta, gen_random_uuid() AS revision,"
    " ST_SetSRID(ST_MakePoint(-60 + n * 0.0001, -35), 4326) AS punto"
    " FROM generate_series(CAST(:desde AS int), CAST(:hasta AS int)) n",
    "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente)"
    " SELECT :a, inmueble, 'campo', 'V-' || n, 'inventada' FROM nueva",
    "INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion, visibilidad,"
    " disponibilidad) SELECT :a, oferta, inmueble, 'v-' || n, 'venta', 'borrador', 'disponible'"
    " FROM nueva",
    "INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, autor_id, titulo, zona,"
    " precio_tipo, importe, moneda, base, ofrecida_m2) SELECT :a, revision, oferta, 1, 'borrador',"
    " :autor, 'Propiedad inventada', 'Pergamino', 'informado', 2000, 'USD', 'ha', 500000"
    " FROM nueva",
    # Sin estadísticas, comprobar cada ubicación recorre las revisiones y la carga tarda minutos.
    "ANALYZE oferta, revision",
    "INSERT INTO ubicacion (agencia_id, id, revision_id, precision, punto_privado, entrada,"
    " punto_publico, entrada_confirmada_por, entrada_confirmada_en) SELECT :a, revision, revision,"
    " 'exacta', punto, punto, punto, :autor, now() FROM nueva",
    "INSERT INTO permiso_precision (agencia_id, revision_id, entrada, evidencia, responsable_id,"
    " desde, hasta) SELECT :a, revision, punto, 'Permiso inventado', :autor,"
    " now() - interval '1 day', now() + interval '1 day' FROM nueva",
    "INSERT INTO archivo (agencia_id, id, revision_origen_id, clave, tipo, bytes, estado, copia,"
    " derecho, actor_id) SELECT :a, revision, revision, 'original-' || n, 'image/jpeg', 1,"
    " 'autorizado', 'copia-' || n, 'Permiso inventado', :autor FROM nueva",
    "ANALYZE archivo",
    "INSERT INTO foto_revision (agencia_id, id, revision_id, archivo_id, posicion)"
    " SELECT :a, revision, revision, revision, 1 FROM nueva",
    "UPDATE revision r SET estado = 'aprobada' FROM nueva"
    " WHERE r.agencia_id = :a AND r.id = nueva.revision",
    "UPDATE oferta o SET visibilidad = 'publicada', revision_publica_id = nueva.revision"
    " FROM nueva WHERE o.agencia_id = :a AND o.id = nueva.oferta",
)


def cargar(motor: Engine, agencia: Agencia, desde: int, hasta: int) -> None:
    valores = {"a": agencia.id, "autor": agencia.membresia, "desde": desde, "hasta": hasta}
    with motor.begin() as conexion:
        for orden in CARGA:
            conexion.execute(text(orden), valores)


@dataclass(frozen=True)
class Lectura:
    """Lo que costó abrir un enlace: la ficha, sus fotos y la descarga de una."""

    # Tabla, forma de acceso y filas que leyó, contando las que descartó.
    accesos: list[tuple[str, str, float]]
    paginas: int


def nodos(plan: dict[str, Any]) -> Iterator[dict[str, Any]]:
    yield plan
    for hijo in plan.get("Plans", []):
        yield from nodos(hijo)


def medir(motor: Engine, slug: str, referencia: str) -> Lectura:
    """Corre las consultas de la API y junta los planes que informa la base."""
    planes: list[dict[str, Any]] = []
    # La última posición de cada consulta: la de afuera, que ya suma las páginas de sus funciones.
    de_afuera: list[int] = []
    valores = {"slug": slug, "referencia": referencia}

    def anotar(aviso: psycopg.errors.Diagnostic) -> None:
        mensaje = aviso.message_primary or ""
        if "plan:" in mensaje:
            planes.append(json.loads(mensaje[mensaje.index("{") :]))

    with motor.connect() as conexion:
        directa = conexion.connection.driver_connection
        assert isinstance(directa, psycopg.Connection)
        directa.add_notice_handler(anotar)
        try:
            for orden in (
                "LOAD 'auto_explain'",
                "SET LOCAL auto_explain.log_min_duration = 0",
                "SET LOCAL auto_explain.log_nested_statements = on",
                "SET LOCAL auto_explain.log_analyze = on",
                "SET LOCAL auto_explain.log_buffers = on",
                "SET LOCAL auto_explain.log_format = json",
                "SET LOCAL client_min_messages = log",
            ):
                conexion.execute(text(orden))
            conexion.execute(FICHA, valores).all()
            de_afuera.append(len(planes) - 1)
            fotos = conexion.scalars(IMAGENES, valores).all()
            de_afuera.append(len(planes) - 1)
            conexion.execute(IMAGEN, valores | {"archivo": fotos[0] if fotos else uuid4()}).all()
            de_afuera.append(len(planes) - 1)
        finally:
            directa.remove_notice_handler(anotar)
            conexion.rollback()

    raices = [registro["Plan"] for registro in planes]
    paginas = sum(
        raices[i]["Shared Hit Blocks"] + raices[i]["Shared Read Blocks"] for i in de_afuera
    )
    accesos = []
    for raiz in raices:
        for nodo in nodos(raiz):
            if "Relation Name" in nodo:
                filas = nodo["Actual Rows"] + nodo.get("Rows Removed by Filter", 0)
                filas += nodo.get("Rows Removed by Index Recheck", 0)
                acceso = (nodo["Relation Name"], nodo["Node Type"], filas * nodo["Actual Loops"])
                accesos.append(acceso)
    return Lectura(accesos, paginas)


@dataclass(frozen=True)
class Inventario:
    motor: Engine
    cliente: TestClient
    agencias: DosAgencias

    @property
    def slug(self) -> str:
        return f"ensayo-{self.agencias[0].id.hex[:12]}"

    def crecer(self, cual: int, desde: int, hasta: int) -> None:
        cargar(self.motor, self.agencias[cual], desde, hasta)
        with self.motor.execution_options(isolation_level="AUTOCOMMIT").connect() as conexion:
            conexion.execute(text("VACUUM ANALYZE"))

    def poner(self, referencia: str, estado: str) -> None:
        columna = "visibilidad" if estado in ("oculta", "retirada") else "disponibilidad"
        with self.motor.begin() as conexion:
            conexion.execute(
                text(f"UPDATE oferta SET {columna} = :e WHERE agencia_id = :a AND referencia = :r"),  # noqa: S608
                {"e": estado, "a": self.agencias[0].id, "r": referencia},
            )

    def abrir(self, referencia: str) -> Any:  # noqa: ANN401
        return self.cliente.get(f"/api/v1/publico/{self.slug}/ofertas/{referencia}")

    def p95(self, referencia: str) -> float:
        """Milisegundos por la API, sin la red."""
        tiempos = []
        for _ in range(PEDIDOS):
            inicio = perf_counter()
            self.abrir(referencia)
            tiempos.append((perf_counter() - inicio) * 1000)
        return quantiles(tiempos, n=20)[-1]


@pytest.fixture(scope="module")
def inventario(crear_base: CrearBase, claves: dict[str, str]) -> Iterator[Inventario]:
    """En una base propia: el volumen no puede cambiar los planes de las demás pruebas."""
    nombre = crear_base()
    with abrir(MIGRACIONES, claves[MIGRACIONES], nombre) as migraciones:
        migrar(migraciones)
    motor = crear_motor(usuario="inmorural", base=nombre, limite_de_consulta=0)
    grupos = Grupos.abrir(usuario=API, clave=claves[API], base=nombre)
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    registrar_modulos(aplicacion, inmorural_api)
    aplicacion.state.grupos = grupos
    with motor.begin() as conexion:
        agencias = sembrar(conexion), sembrar(conexion)
    yield Inventario(motor, TestClient(aplicacion), agencias)
    grupos.cerrar()
    motor.dispose()


def test_abrir_un_enlace_no_recorre_las_demas(inventario: Inventario) -> None:
    referencias = {estado: f"v-{n}" for n, estado in enumerate(ESTADOS, start=101)}
    codigos = dict(zip(ESTADOS, (200, 200, 404, 410), strict=True))
    medidas: dict[int, dict[str, Lectura]] = {}
    cuerpos: dict[int, dict[str, bytes]] = {}
    # La otra agencia repite las referencias y no crece.
    inventario.crecer(1, 1, CHICO)
    for tamaño, desde in ((CHICO, 1), (GRANDE, CHICO + 1)):
        inventario.crecer(0, desde, tamaño)
        if tamaño == CHICO:
            for estado, referencia in referencias.items():
                inventario.poner(referencia, estado)
        medidas[tamaño], cuerpos[tamaño] = {}, {}
        for estado, referencia in referencias.items():
            r = inventario.abrir(referencia)
            assert r.status_code == codigos[estado], r.text
            medida = medir(inventario.motor, inventario.slug, referencia)
            medidas[tamaño][estado] = medida
            cuerpos[tamaño][estado] = r.content if r.status_code == 200 else b""
            filas = sum(f for tabla, _, f in medida.accesos if tabla in INVENTARIO)
            print(
                f"{tamaño:>6} propiedades · {estado:<10} · {filas:>4.0f} filas ·"
                f" {medida.paginas:>3} páginas · {len(r.content):>4} bytes ·"
                f" p95 {inventario.p95(referencia):.1f} ms"
            )

    # Con más propiedades se entrega exactamente lo mismo.
    assert cuerpos[GRANDE] == cuerpos[CHICO]
    for estado, medida in medidas[GRANDE].items():
        leidas = [a for a in medida.accesos if a[0] in INVENTARIO]
        assert {"oferta", "ubicacion"} <= {tabla for tabla, _, _ in leidas}
        # Con pocas agencias, PostgreSQL 18 puede buscar la referencia en todas («skip scan»)
        # y descartar las ajenas dentro de la función: a lo sumo una fila por agencia.
        for tabla, forma, filas in leidas:
            assert forma in ("Index Scan", "Index Only Scan"), (estado, tabla, forma)
            assert filas <= len(inventario.agencias), (estado, tabla, filas)
        assert medida.paginas <= PAGINAS_COMO_MUCHO, estado
