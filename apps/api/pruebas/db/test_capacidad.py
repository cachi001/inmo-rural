"""Un pico de lecturas no frena las escrituras ni la administración."""

import time
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import Connection, Engine, text
from sqlalchemy.exc import OperationalError

import inmorural_api
from ensayo import DosAgencias
from inmorural_api.db import grupos as g
from inmorural_api.db.grupos import Grupos
from inmorural_api.db.usuarios import MAXIMO_DE_CONEXIONES
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos
from inmorural_comun.base import CupoAgotado, base_responde, crear_motor

pytestmark = pytest.mark.integracion


@pytest.fixture
def propios(base: str, claves: dict[str, str]) -> Iterator[Grupos]:
    abiertos = Grupos.abrir(usuario="inmorural_api", clave=claves["inmorural_api"], base=base)
    yield abiertos
    abiertos.cerrar()


def test_agotar_la_lectura_no_frena_la_escritura(propios: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    total = g.CONEXIONES_DE_LECTURA + g.PEDIDOS_EN_ESPERA
    ocupadas = Barrier(g.CONEXIONES_DE_LECTURA + 1)

    def leer(numero: int) -> str:
        try:
            with propios.lectura.transaccion(agencia=a.id) as conexion:
                if numero < g.CONEXIONES_DE_LECTURA:
                    ocupadas.wait(timeout=5)
                    # Más que la espera por una conexión, menos que el límite de consulta.
                    conexion.execute(text("SELECT pg_sleep(1.5)"))
                    time.sleep(1)
                return "leyó"
        except CupoAgotado:
            return "rechazada"

    with ThreadPoolExecutor(total) as hilos:
        ocupantes = [hilos.submit(leer, n) for n in range(g.CONEXIONES_DE_LECTURA)]
        ocupadas.wait(timeout=5)
        inicio = time.monotonic()
        en_espera = [hilos.submit(leer, n) for n in range(g.CONEXIONES_DE_LECTURA, total)]
        while propios.lectura._lugares.acquire(blocking=False):
            propios.lectura._lugares.release()
            time.sleep(0.01)
        # Con la cola llena, el exceso se rechaza en el momento.
        with pytest.raises(CupoAgotado), propios.lectura.transaccion(agencia=a.id):
            pass
        rechazo = time.monotonic() - inicio
        inicio = time.monotonic()
        with propios.escritura.transaccion(agencia=a.id) as conexion:
            conexion.execute(text("UPDATE oferta SET version = version + 1"))
        escritura = time.monotonic() - inicio
        assert base_responde(propios.sonda)
        assert {f.result() for f in ocupantes} == {"leyó"}
        assert {f.result() for f in en_espera} == {"rechazada"}
    print(f"\nrechazo inmediato {rechazo * 1000:.0f} ms, escritura {escritura * 1000:.0f} ms")
    assert rechazo < 0.5
    assert escritura < 0.5
    with propios.lectura.transaccion(agencia=a.id) as conexion:
        assert conexion.scalar(text("SELECT version FROM oferta")) == 2


def test_agotar_la_ficha_publica_no_frena_al_panel(propios: Grupos, agencias: DosAgencias) -> None:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    registrar_modulos(aplicacion, inmorural_api)
    aplicacion.state.grupos = propios
    cliente = TestClient(aplicacion)
    ruta = "/api/v1/publico/no-existe/ofertas/campo-1"
    lugares = g.CONEXIONES_PUBLICAS + g.PEDIDOS_EN_ESPERA
    tomados = [propios.publica._lugares.acquire(blocking=False) for _ in range(lugares)]
    try:
        assert all(tomados)
        assert cliente.get(ruta).status_code == 429
        with propios.lectura.transaccion(agencia=agencias[0].id) as conexion:
            assert conexion.scalar(text("SELECT count(*) FROM oferta")) == 1
    finally:
        for _ in range(sum(tomados)):
            propios.publica._lugares.release()
    assert cliente.get(ruta).status_code == 404


def test_queda_lugar_para_administrar(
    base: str, claves: dict[str, str], administrador: Engine
) -> None:
    motores: list[Engine] = []
    abiertas: list[Connection] = []
    try:
        for usuario, maximo in MAXIMO_DE_CONEXIONES.items():
            motor = crear_motor(
                conexiones=maximo + 1, usuario=usuario, clave=claves[usuario], base=base
            )
            motores.append(motor)
            previas = len(abiertas)
            # Parte del máximo puede estar en uso por los servicios en marcha.
            with pytest.raises(OperationalError, match="too many connections for role"):
                for _ in range(maximo + 1):
                    abiertas.append(motor.connect())
            assert len(abiertas) - previas <= maximo
        with administrador.connect() as conexion:
            usadas, tope = conexion.execute(
                text(
                    "SELECT count(*), current_setting('max_connections')::int"
                    " FROM pg_stat_activity WHERE backend_type = 'client backend'"
                )
            ).one()
        print(f"\nconexiones con todos al máximo: {usadas} de {tope}")
        assert tope - sum(MAXIMO_DE_CONEXIONES.values()) >= 10
    finally:
        for conexion in abiertas:
            conexion.close()
        for motor in motores:
            motor.dispose()
