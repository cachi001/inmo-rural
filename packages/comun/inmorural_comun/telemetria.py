"""Registros y trazas sin datos personales, para la API y el trabajador.

Solo sale lo que está en `PERMITIDOS` y tiene la forma esperada. El resto se
descarta sin aviso: para agregar un dato hay que sumarlo acá y en
`infra/telemetria/collector.yaml`.
"""

import logging
import os
import re
import sys
from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from threading import Thread
from uuid import UUID, uuid4

import structlog
from opentelemetry import trace
from opentelemetry.context import Context
from opentelemetry.exporter.otlp.proto.http.log_exporter import OTLPLogExporter
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.logs import Logger, SeverityNumber
from opentelemetry.sdk.logs import LoggerProvider, ReadableLogRecord
from opentelemetry.sdk.logs.export import (
    BatchLogRecordProcessor,
    LogRecordExporter,
    LogRecordExportResult,
)
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import ReadableSpan, TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, SpanExporter, SpanExportResult
from opentelemetry.trace import Span, SpanKind, Status, StatusCode
from opentelemetry.trace.propagation.tracecontext import TraceContextTextMapPropagator
from structlog.typing import EventDict, WrappedLogger

SEGUNDOS_DE_ENVIO = 3.0
SEGUNDOS_DE_CIERRE = 4.0
MAXIMO_EN_COLA = 2048
MILISEGUNDOS_ENTRE_ENVIOS = 1000.0

_UUID = r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}"
_NOMBRE = r"[A-Za-z_][\w.]{0,79}"
_NUMERO = r"\d{1,9}"
PERMITIDOS = {
    clave: re.compile(forma, re.ASCII)
    for clave, forma in {
        # La plantilla, por ejemplo /ofertas/{ofertaId}. Nunca la ruta pedida.
        "http.route": r"/[\w\-/{}]{0,199}",
        "http.request.method": r"[A-Z]{3,7}",
        "http.response.status_code": r"[1-5]\d\d",
        "agencia": _UUID,
        "comando": _UUID,
        "intento": _NUMERO,
        "rn08.version": r"[\w.\-]{1,40}",
        "rn08.lote": r"[\w.\-]{1,40}",
        "acceso": r"lectura|escritura",
        # El tipo de pedido que se quedó sin lugar. Nunca de qué inmobiliaria.
        "cupo": r"[a-z]{1,20}",
        # La clase del error, nunca su texto.
        "error.type": _NOMBRE,
        "sqlstate": r"[0-9A-Z]{5}",
        "biblioteca": _NOMBRE,
        "migracion": _NUMERO,
        "migracion.ultima": _NUMERO,
        # El nombre del archivo, nunca su contenido.
        "secreto": _NOMBRE,
        # Cuánto tardó un paso, en milisegundos. Sirve para medir la copia de una foto.
        "duracion_ms": _NUMERO,
    }.items()
}

Dato = str | int


def permitidos(datos: Mapping[str, object]) -> dict[str, Dato]:
    """Se queda con los datos de la lista que además tienen la forma esperada."""
    limpios: dict[str, Dato] = {}
    for clave, valor in datos.items():
        forma = PERMITIDOS.get(clave)
        if isinstance(valor, UUID):
            valor = str(valor)
        if forma and isinstance(valor, str | int) and forma.fullmatch(str(valor)):
            limpios[clave] = valor
    return limpios


def datos_del_error(error: BaseException) -> dict[str, str]:
    """La clase del error y, si viene de la base, su código. Nunca su texto."""
    codigo = getattr(getattr(error, "orig", None), "sqlstate", None)
    return {"error.type": type(error).__name__} | ({"sqlstate": codigo} if codigo else {})


class _Conexion:
    """Avisa una sola vez cuando el envío falla y cuando se recupera."""

    def __init__(self, señal: str) -> None:
        self._señal = señal
        self._anterior = True

    def anotar(self, bien: bool) -> None:
        if bien != self._anterior:
            estado = "recuperado" if bien else "interrumpido"
            # Directo a la salida: pasar por el registro volvería a encolar un envío.
            sys.stderr.write(f'{{"mensaje": "Envío de {self._señal} {estado}"}}\n')
        self._anterior = bien


class TrazasFiltradas(SpanExporter):
    """Rehace cada tramo solo con datos permitidos, sin eventos ni textos de error."""

    def __init__(self, destino: SpanExporter) -> None:
        self._destino = destino
        self._conexion = _Conexion("trazas")

    def export(self, spans: Sequence[ReadableSpan]) -> SpanExportResult:
        resultado = self._destino.export([self._limpio(tramo) for tramo in spans])
        self._conexion.anotar(resultado is SpanExportResult.SUCCESS)
        return resultado

    @staticmethod
    def _limpio(tramo: ReadableSpan) -> ReadableSpan:
        return ReadableSpan(
            name=tramo.name,
            context=tramo.context,
            parent=tramo.parent,
            resource=tramo.resource,
            attributes=permitidos(tramo.attributes or {}),
            kind=tramo.kind,
            status=Status(tramo.status.status_code),
            start_time=tramo.start_time,
            end_time=tramo.end_time,
            instrumentation_scope=tramo.instrumentation_scope,
        )

    def shutdown(self) -> None:
        self._destino.shutdown()


class _RegistrosVigilados(LogRecordExporter):
    def __init__(self, destino: LogRecordExporter) -> None:
        self._destino = destino
        self._conexion = _Conexion("registros")

    def export(self, batch: Sequence[ReadableLogRecord]) -> LogRecordExportResult:
        resultado = self._destino.export(batch)
        self._conexion.anotar(resultado is LogRecordExportResult.SUCCESS)
        return resultado

    def force_flush(self, timeout_millis: int = 3000) -> bool:
        return True  # La cola es del procesador: acá no queda nada pendiente.

    def shutdown(self, timeout_millis: float = 3000, **_: object) -> None:
        self._destino.shutdown()


@dataclass
class Telemetria:
    """Lo que está en uso. Sin destino configurado, solo se escribe en la salida estándar."""

    servicio: str = "inmorural"
    version: str = "local"
    trazas: TracerProvider | None = None
    registros: LoggerProvider | None = None
    envio: Logger | None = None

    def cerrar(self) -> None:
        """Envía lo pendiente, con un plazo: un Collector caído no demora el apagado."""
        cierres = [
            Thread(target=proveedor.shutdown, daemon=True)
            for proveedor in (self.trazas, self.registros)
            if proveedor is not None
        ]
        for cierre in cierres:
            cierre.start()
        for cierre in cierres:
            cierre.join(SEGUNDOS_DE_CIERRE)
        self.trazas = self.registros = self.envio = None


_activa = Telemetria()
_propagador = TraceContextTextMapPropagator()
_NIVELES = {
    "debug": SeverityNumber.DEBUG,
    "info": SeverityNumber.INFO,
    "warning": SeverityNumber.WARN,
    "error": SeverityNumber.ERROR,
    "critical": SeverityNumber.FATAL,
}


def _ordenar(_: WrappedLogger, nivel: str, evento: EventDict) -> EventDict:
    """Arma el registro final. Es la única salida: todo pasa por la lista."""
    mensaje = str(evento.pop("event", ""))
    datos = permitidos(evento)
    if _activa.envio is not None:
        _activa.envio.emit(
            body=mensaje,
            severity_number=_NIVELES.get(nivel, SeverityNumber.INFO),
            severity_text=nivel,
            attributes=datos,
        )
    ordenado: EventDict = {
        "tiempo": evento["tiempo"],
        "nivel": nivel,
        "servicio": _activa.servicio,
        "version": _activa.version,
        "mensaje": mensaje,
    }
    contexto = trace.get_current_span().get_span_context()
    if contexto.is_valid:
        ordenado["trace_id"] = trace.format_trace_id(contexto.trace_id)
        ordenado["span_id"] = trace.format_span_id(contexto.span_id)
    ordenado.update(datos)
    return ordenado


structlog.configure(
    processors=[
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso", utc=True, key="tiempo"),
        _ordenar,
        structlog.processors.JSONRenderer(ensure_ascii=False),
    ],
    wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
    cache_logger_on_first_use=False,
)

registro: structlog.typing.FilteringBoundLogger = structlog.get_logger()
"""El único registro del proyecto. El mensaje es un texto fijo; los datos van como campos."""


class _DeBibliotecas(logging.Handler):
    """Recibe lo que registran las librerías. No se copia el texto: puede llevar datos."""

    def emit(self, record: logging.LogRecord) -> None:
        datos: dict[str, object] = {"biblioteca": record.name}
        if record.exc_info and record.exc_info[0]:
            datos["error.type"] = record.exc_info[0].__name__
        nivel = min(max(record.levelno, logging.INFO), logging.CRITICAL)
        registro.log(nivel, "Aviso de una biblioteca", **datos)


def _hacia(señal: str) -> bool:
    if os.environ.get("OTEL_SDK_DISABLED", "").lower() == "true":
        return False
    return any(
        os.environ.get(variable)
        for variable in ("OTEL_EXPORTER_OTLP_ENDPOINT", f"OTEL_EXPORTER_OTLP_{señal}_ENDPOINT")
    )


def iniciar(
    servicio: str,
    *,
    trazas: SpanExporter | None = None,
    registros: LogRecordExporter | None = None,
) -> Telemetria:
    """Prepara registros y trazas. No espera al Collector ni falla si no responde."""
    global _activa
    _activa.cerrar()
    if trazas is None and _hacia("TRACES"):
        trazas = OTLPSpanExporter(timeout=SEGUNDOS_DE_ENVIO)
    if registros is None and _hacia("LOGS"):
        registros = OTLPLogExporter(timeout=SEGUNDOS_DE_ENVIO)
    version = os.environ.get("INMORURAL_VERSION", "local")
    # Se arma a mano: el recurso automático agrega el nombre del equipo y del proceso.
    recurso = Resource({"service.name": servicio, "service.version": version})
    nueva = Telemetria(servicio, version)
    if trazas is not None:
        nueva.trazas = TracerProvider(resource=recurso, shutdown_on_exit=False)
        nueva.trazas.add_span_processor(
            BatchSpanProcessor(
                TrazasFiltradas(trazas),
                max_queue_size=MAXIMO_EN_COLA,
                schedule_delay_millis=MILISEGUNDOS_ENTRE_ENVIOS,
            )
        )
    if registros is not None:
        nueva.registros = LoggerProvider(resource=recurso, shutdown_on_exit=False)
        nueva.registros.add_log_record_processor(
            BatchLogRecordProcessor(
                _RegistrosVigilados(registros),
                max_queue_size=MAXIMO_EN_COLA,
                schedule_delay_millis=MILISEGUNDOS_ENTRE_ENVIOS,
            )
        )
        nueva.envio = nueva.registros.get_logger("inmorural")
    logging.root.handlers = [_DeBibliotecas()]
    logging.root.setLevel(logging.WARNING)
    # Uvicorn escribe por su cuenta, con el texto completo de cada error.
    for nombre in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        logging.getLogger(nombre).handlers = []
        logging.getLogger(nombre).propagate = True
        logging.getLogger(nombre).setLevel(logging.WARNING)
    # Sus avisos por cada envío fallido se resumen en `_Conexion`.
    logging.getLogger("opentelemetry").setLevel(logging.CRITICAL + 1)
    _activa = nueva
    return nueva


def _trazador() -> trace.Tracer:
    if _activa.trazas is None:
        return trace.NoOpTracer()
    return _activa.trazas.get_tracer("inmorural")


@contextmanager
def _tramo(
    nombre: str, tipo: SpanKind, contexto: Context | None, datos: Mapping[str, object]
) -> Iterator[Span]:
    with _trazador().start_as_current_span(
        nombre,
        context=contexto,
        kind=tipo,
        attributes=permitidos(datos),
        record_exception=False,
        set_status_on_exception=False,
    ) as tramo:
        try:
            yield tramo
        except Exception as error:
            tramo.set_attributes(datos_del_error(error))
            tramo.set_status(StatusCode.ERROR)
            raise


@contextmanager
def tramo_de_pedido(nombre: str, traceparent: str | None) -> Iterator[Span]:
    """Continúa la traza que creó la entrada, o empieza una si no viene."""
    contexto = _propagador.extract({"traceparent": traceparent or ""}, Context())
    with _tramo(nombre, SpanKind.SERVER, contexto, {}) as tramo:
        yield tramo


@contextmanager
def tramo(nombre: str, **datos: object) -> Iterator[None]:
    """Mide una etapa del pedido en curso. Fuera de un pedido no registra nada."""
    if not trace.get_current_span().get_span_context().is_valid:
        yield
        return
    with _tramo(nombre, SpanKind.INTERNAL, None, datos):
        yield


@contextmanager
def tramo_de_tarea(**datos: object) -> Iterator[None]:
    """Empieza una traza para una tarea en segundo plano. Se une al pedido por su comando."""
    with _tramo("tarea", SpanKind.CONSUMER, Context(), datos):
        yield


def identificador_de_traza() -> str:
    """El de la traza en curso, con el formato del contrato."""
    contexto = trace.get_current_span().get_span_context()
    return str(UUID(int=contexto.trace_id) if contexto.is_valid else uuid4())
