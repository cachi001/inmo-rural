import json
import logging

import pytest
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError

from ensayo import DosAgencias
from inmorural_api.db.grupos import Grupos
from inmorural_comun import telemetria

pytestmark = pytest.mark.integracion


def test_la_traza_separa_espera_y_transaccion(grupos: Grupos, agencias: DosAgencias) -> None:
    trazas = InMemorySpanExporter()
    activa = telemetria.iniciar("ensayo", trazas=trazas)
    with (
        telemetria.tramo_de_pedido("GET", None),
        grupos.lectura.transaccion(agencia=agencias[0].id) as conexion,
    ):
        conexion.execute(text("SELECT pg_sleep(0.3), 'dato-privado'"))
    with (
        pytest.raises(DBAPIError),
        telemetria.tramo_de_pedido("GET", None),
        grupos.escritura.transaccion(agencia=agencias[0].id) as conexion,
    ):
        conexion.execute(text("SELECT 'dato-privado'::int"))
    assert activa.trazas
    activa.trazas.force_flush()
    espera, transaccion, pedido, _, fallida, _ = trazas.get_finished_spans()
    assert [espera.name, transaccion.name, pedido.name] == [
        "base.espera",
        "base.transaccion",
        "GET",
    ]
    assert dict(transaccion.attributes or {}) == {
        "acceso": "lectura",
        "agencia": str(agencias[0].id),
    }
    assert transaccion.end_time and transaccion.start_time and espera.end_time and espera.start_time
    assert transaccion.end_time - transaccion.start_time > 300_000_000
    assert espera.end_time - espera.start_time < 300_000_000
    assert (fallida.attributes or {})["error.type"] == "DataError"
    assert (fallida.attributes or {})["sqlstate"] == "22P02"
    assert "dato-privado" not in json.dumps([s.to_json() for s in trazas.get_finished_spans()])
    activa.cerrar()
    logging.root.handlers = []
