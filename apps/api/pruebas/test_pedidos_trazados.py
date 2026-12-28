import json
import logging
from collections.abc import Iterator
from typing import Any

import pytest
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

from comparacion import validador
from inmorural_api.errores import instalar_errores
from inmorural_api.telemetria import TrazarPedidos
from inmorural_comun import telemetria

SEÑUELO = "3515550199"
CABECERAS = {
    "traceparent": f"00-{'c3' * 16}-{'d4' * 8}-01",
    "user-agent": SEÑUELO,
    "cookie": f"sesion={SEÑUELO}",
    "authorization": f"Bearer {SEÑUELO}",
}


@pytest.fixture
def trazas() -> Iterator[InMemorySpanExporter]:
    exportador = InMemorySpanExporter()
    activa = telemetria.iniciar("ensayo", trazas=exportador)
    yield exportador
    activa.cerrar()
    logging.root.handlers = []


@pytest.fixture
def cliente() -> TestClient:
    app, modulo = FastAPI(), APIRouter()
    instalar_errores(app)

    @modulo.post("/ofertas/{referencia}")
    def ofertas(referencia: str, cuerpo: dict[str, str]) -> None:
        raise RuntimeError(referencia + cuerpo["texto"])

    @app.get("/salud/vivo")
    def vivo() -> None: ...

    app.include_router(modulo, prefix="/api/v1")
    app.add_middleware(TrazarPedidos)
    return TestClient(app)


def tramos(trazas: InMemorySpanExporter) -> list[dict[str, Any]]:
    assert telemetria._activa.trazas
    telemetria._activa.trazas.force_flush()
    return [json.loads(tramo.to_json()) for tramo in trazas.get_finished_spans()]


def test_un_error_se_sigue_sin_datos_del_pedido(
    cliente: TestClient,
    trazas: InMemorySpanExporter,
    contrato: dict[str, Any],
    capsys: pytest.CaptureFixture[str],
) -> None:
    respuesta = cliente.post(
        f"/api/v1/ofertas/{SEÑUELO}?telefono={SEÑUELO}", json={"texto": SEÑUELO}, headers=CABECERAS
    )
    assert respuesta.status_code == 500
    validador(contrato, "Fallo").validate(respuesta.json())
    assert respuesta.json()["trace_id"].replace("-", "") == "c3" * 16
    (tramo,) = tramos(trazas)
    assert tramo["name"] == "POST /api/v1/ofertas/{referencia}"
    assert tramo["attributes"] == {
        "http.request.method": "POST",
        "http.response.status_code": 500,
        "http.route": "/api/v1/ofertas/{referencia}",
    }
    assert tramo["status"] == {"status_code": "ERROR"}
    salida = capsys.readouterr().out
    lineas = [json.loads(linea) for linea in salida.splitlines()]
    assert {linea["mensaje"] for linea in lineas} == {"Falla no prevista", "Pedido atendido"}
    assert {linea["trace_id"] for linea in lineas} == {"c3" * 16}
    assert SEÑUELO not in salida + json.dumps(tramo)


def test_ruta_y_metodo_inventados_no_se_copian(
    cliente: TestClient, trazas: InMemorySpanExporter, capsys: pytest.CaptureFixture[str]
) -> None:
    cliente.request(f"M{SEÑUELO}", f"/{SEÑUELO}", headers=CABECERAS)
    (tramo,) = tramos(trazas)
    assert tramo["name"] == "OTRO"
    assert SEÑUELO not in json.dumps(tramo) + capsys.readouterr().out


def test_el_control_interno_no_se_traza(cliente: TestClient, trazas: InMemorySpanExporter) -> None:
    cliente.get("/salud/vivo")
    assert tramos(trazas) == []
    cliente.get("/salud/vivo", headers=CABECERAS)
    assert len(tramos(trazas)) == 1
