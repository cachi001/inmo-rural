import json
import logging
import time
from collections.abc import Iterator
from uuid import uuid4

import pytest
from opentelemetry.sdk.logs.export import InMemoryLogRecordExporter
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

from inmorural_comun import telemetria as t

SEÑUELOS = ("+54 9 351 555-0199", "persona@ensayo.invalid", "-31.4201,-64.1888", "Texto privado")
ENTRADA = "00-" + "a1" * 16 + "-" + "b2" * 8 + "-01"


@pytest.fixture
def salidas() -> Iterator[tuple[InMemorySpanExporter, InMemoryLogRecordExporter]]:
    trazas, registros = InMemorySpanExporter(), InMemoryLogRecordExporter()
    activa = t.iniciar("ensayo", trazas=trazas, registros=registros)
    yield trazas, registros
    activa.cerrar()
    logging.root.handlers = []


def enviado(salidas: tuple[InMemorySpanExporter, InMemoryLogRecordExporter]) -> str:
    """Todo lo que salió, como texto."""
    assert t._activa.trazas and t._activa.registros
    t._activa.trazas.force_flush()
    t._activa.registros.force_flush()
    trazas, registros = salidas
    return "".join(
        [s.to_json() for s in trazas.get_finished_spans()]
        + [r.to_json() for r in registros.get_finished_logs()]
    )


@pytest.mark.parametrize("señuelo", SEÑUELOS)
@pytest.mark.parametrize("clave", [*t.PERMITIDOS, "telefono", "http.url", "db.statement"])
def test_ningun_dato_libre_pasa(clave: str, señuelo: str) -> None:
    assert t.permitidos({clave: señuelo}) == {}


def test_lo_permitido_pasa_y_lo_demas_se_descarta() -> None:
    agencia = uuid4()
    datos = {"agencia": agencia, "http.response.status_code": 404, "motivo": "x", "intento": None}
    assert t.permitidos(datos) == {"agencia": str(agencia), "http.response.status_code": 404}


def test_nada_privado_sale_por_ningun_camino(
    salidas: tuple[InMemorySpanExporter, InMemoryLogRecordExporter],
    capsys: pytest.CaptureFixture[str],
) -> None:
    secreto = SEÑUELOS[0]
    with (
        pytest.raises(ValueError, match="351"),
        t.tramo_de_pedido("GET", ENTRADA) as pedido,
        t.tramo("etapa", telefono=secreto),
    ):
        pedido.set_attribute("url.full", secreto)
        pedido.add_event("evento", {"telefono": secreto})
        t.registro.error("Falla", telefono=secreto, **{"error.type": "ValueError"})
        try:
            raise RuntimeError(secreto)
        except RuntimeError:
            logging.getLogger("libreria").exception("Falló con %s", secreto)
            t.registro.exception("Falla con detalle")
        raise ValueError(secreto)
    todo = enviado(salidas) + "".join(capsys.readouterr())
    assert secreto not in todo
    assert '"error.type": "ValueError"' in todo
    assert '"biblioteca": "libreria"' in todo


def test_uvicorn_no_escribe_el_texto_de_un_error(capsys: pytest.CaptureFixture[str]) -> None:
    uvicorn = logging.getLogger("uvicorn.error")
    uvicorn.addHandler(logging.StreamHandler())
    t.iniciar("ensayo")
    uvicorn.error("Falló %s", SEÑUELOS[0])
    salida = "".join(capsys.readouterr())
    assert SEÑUELOS[0] not in salida
    assert '"biblioteca": "uvicorn.error"' in salida
    logging.root.handlers = []


def test_registro_y_traza_comparten_identificador(
    salidas: tuple[InMemorySpanExporter, InMemoryLogRecordExporter],
    capsys: pytest.CaptureFixture[str],
) -> None:
    with t.tramo_de_pedido("GET", ENTRADA), t.tramo("etapa"):
        assert t.identificador_de_traza() == "a1a1a1a1-a1a1-a1a1-a1a1-a1a1a1a1a1a1"
        t.registro.info("Mensaje fijo", intento=2)
    linea = json.loads(capsys.readouterr().out)
    assert linea.keys() == {
        *("tiempo", "nivel", "servicio", "version", "mensaje", "trace_id", "span_id", "intento")
    }
    assert (linea["servicio"], linea["nivel"], linea["trace_id"]) == ("ensayo", "info", "a1" * 16)
    enviado(salidas)
    etapa, pedido = salidas[0].get_finished_spans()
    assert etapa.parent and etapa.context and pedido.context
    assert etapa.parent.span_id == pedido.context.span_id
    registro = salidas[1].get_finished_logs()[0].log_record
    assert (
        etapa.context.trace_id == pedido.context.trace_id == registro.trace_id == int("a1" * 16, 16)
    )


def test_fuera_de_un_pedido_no_hay_trazas(
    salidas: tuple[InMemorySpanExporter, InMemoryLogRecordExporter],
) -> None:
    with t.tramo("suelto"):
        pass
    enviado(salidas)
    assert salidas[0].get_finished_spans() == ()


def test_apagada_conserva_el_identificador(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://127.0.0.1:9")
    monkeypatch.setenv("OTEL_SDK_DISABLED", "true")
    activa = t.iniciar("ensayo")
    assert activa.trazas is None and activa.registros is None
    with t.tramo_de_pedido("GET", ENTRADA):
        assert t.identificador_de_traza().startswith("a1a1a1a1-")
    logging.root.handlers = []


def test_sin_destino_no_demora_ni_acumula(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://127.0.0.1:9")
    activa = t.iniciar("ensayo")
    inicio = time.monotonic()
    for _ in range(3 * t.MAXIMO_EN_COLA):
        with t.tramo_de_pedido("GET", ENTRADA):
            t.registro.info("Pedido atendido")
    assert time.monotonic() - inicio < 10
    assert activa.trazas and activa.registros
    colas = [
        activa.trazas._active_span_processor._span_processors[0]._batch_processor,  # type: ignore[attr-defined]
        activa.registros._multi_log_record_processor._log_record_processors[0]._batch_processor,  # type: ignore[attr-defined]
    ]
    for cola in colas:
        assert len(cola._queue) <= t.MAXIMO_EN_COLA
    inicio = time.monotonic()
    activa.cerrar()
    assert time.monotonic() - inicio < 2 * t.SEGUNDOS_DE_CIERRE + 1
    # Un aviso por señal, no uno por envío.
    assert capsys.readouterr().err.count("interrumpido") == 2
    logging.root.handlers = []
