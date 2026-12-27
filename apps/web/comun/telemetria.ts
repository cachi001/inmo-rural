import { context, logs, propagation, SpanStatusCode, trace } from "@opentelemetry/api";
import { AsyncLocalStorageContextManager } from "@opentelemetry/context-async-hooks";
import { type ExportResult, ExportResultCode, W3CTraceContextPropagator } from "@opentelemetry/core";
import { OTLPLogExporter } from "@opentelemetry/exporter-logs-otlp-http";
import { OTLPTraceExporter } from "@opentelemetry/exporter-trace-otlp-http";
import { resourceFromAttributes } from "@opentelemetry/resources";
import {
  BatchLogRecordProcessor,
  type LogRecordExporter,
  LoggerProvider,
} from "@opentelemetry/sdk-logs";
import {
  BatchSpanProcessor,
  type ReadableSpan,
  type SpanExporter,
  type SpanProcessor,
  TracerProvider,
} from "@opentelemetry/sdk-trace";

import { type Datos, permitidos } from "./permitidos";
import { registro, SERVICIO, VERSION } from "./registro";

const ENVIO_MS = 3000;
const COLA = { maxQueueSize: 2048, scheduledDelayMillis: 1000, exportTimeoutMillis: ENVIO_MS };
const PEDIDO = "BaseServer.handleRequest";

/** Next.js pone la dirección completa en nombres y datos. De ahí se toma solo lo permitido. */
function datosDelPedido(tramo: ReadableSpan): Datos {
  return permitidos({
    "http.request.method": tramo.attributes["http.method"],
    "http.response.status_code": tramo.attributes["http.status_code"],
    "http.route": tramo.attributes["next.route"] ?? tramo.attributes["http.route"],
  });
}

export function limpiar(tramo: ReadableSpan): ReadableSpan {
  const tipo = String(tramo.attributes["next.span_type"] ?? "");
  const datos = tipo === PEDIDO ? datosDelPedido(tramo) : permitidos(tramo.attributes);
  const etapa = /^[A-Za-z.]{1,60}$/.test(tipo) ? tipo : "etapa";
  const nombre = [datos["http.request.method"], datos["http.route"]].filter(Boolean).join(" ");
  const contexto = tramo.spanContext();
  return {
    name: tipo === PEDIDO ? nombre || "pedido" : etapa,
    kind: tramo.kind,
    spanContext: () => contexto,
    ...(tramo.parentSpanContext && { parentSpanContext: tramo.parentSpanContext }),
    startTime: tramo.startTime,
    endTime: tramo.endTime,
    duration: tramo.duration,
    ended: tramo.ended,
    status: { code: tramo.status.code },
    attributes: datos,
    links: [],
    events: [],
    resource: tramo.resource,
    instrumentationScope: tramo.instrumentationScope,
    droppedAttributesCount: 0,
    droppedEventsCount: 0,
    droppedLinksCount: 0,
  };
}

/** Avisa una sola vez cuando el envío falla y cuando se recupera. */
function vigilar(señal: string): (resultado: ExportResult) => void {
  let anterior = true;
  return ({ code }) => {
    const bien = code === ExportResultCode.SUCCESS;
    if (bien !== anterior) {
      const estado = bien ? "recuperado" : "interrumpido";
      process.stderr.write(`{"mensaje": "Envío de ${señal} ${estado}"}\n`);
    }
    anterior = bien;
  };
}

function trazasFiltradas(destino: SpanExporter): SpanExporter {
  const anotar = vigilar("trazas");
  return {
    export: (tramos, avisar) => {
      destino.export(tramos.map(limpiar), (resultado) => {
        anotar(resultado);
        avisar(resultado);
      });
    },
    shutdown: () => destino.shutdown(),
  };
}

function registrosVigilados(destino: LogRecordExporter): LogRecordExporter {
  const anotar = vigilar("registros");
  return {
    export: (registros, avisar) => {
      destino.export(registros, (resultado) => {
        anotar(resultado);
        avisar(resultado);
      });
    },
    forceFlush: () => destino.forceFlush(),
    shutdown: () => destino.shutdown(),
  };
}

const registrarPedidos: SpanProcessor = {
  onStart: () => undefined,
  onEnd: (tramo) => {
    if (tramo.attributes["next.span_type"] !== PEDIDO) return;
    const datos = datosDelPedido(tramo);
    // El paso previo de Next.js (proxy.ts) llega como otro pedido, sin ruta. Solo importa si falla.
    if (!datos["http.route"] && Number(datos["http.response.status_code"]) < 400) return;
    const contexto = trace.setSpanContext(context.active(), tramo.spanContext());
    const anotar = tramo.status.code === SpanStatusCode.ERROR ? registro.error : registro.info;
    anotar("Pedido atendido", datos, contexto);
  },
  forceFlush: () => Promise.resolve(),
  shutdown: () => Promise.resolve(),
};

export interface Destinos {
  trazas?: SpanExporter | undefined;
  registros?: LogRecordExporter | undefined;
}

function destinosConfigurados(): Destinos {
  if (process.env.OTEL_SDK_DISABLED === "true" || !process.env.OTEL_EXPORTER_OTLP_ENDPOINT) {
    return {};
  }
  return {
    trazas: new OTLPTraceExporter({ timeoutMillis: ENVIO_MS }),
    registros: new OTLPLogExporter({ timeoutMillis: ENVIO_MS }),
  };
}

/** Prepara trazas y registros. No espera al Collector ni falla si no responde. */
export function iniciarTelemetria(destinos: Destinos = destinosConfigurados()): {
  enviar: () => Promise<void>;
} {
  // El recurso se arma a mano: el automático agrega el nombre del equipo y del proceso.
  const resource = resourceFromAttributes({ "service.name": SERVICIO, "service.version": VERSION });
  const trazas = new TracerProvider({
    resource,
    spanProcessors: [
      registrarPedidos,
      ...(destinos.trazas
        ? [new BatchSpanProcessor({ exporter: trazasFiltradas(destinos.trazas), ...COLA })]
        : []),
    ],
  });
  const registros = new LoggerProvider({
    resource,
    processors: destinos.registros
      ? [new BatchLogRecordProcessor({ exporter: registrosVigilados(destinos.registros), ...COLA })]
      : [],
  });
  context.setGlobalContextManager(new AsyncLocalStorageContextManager().enable());
  propagation.setGlobalPropagator(new W3CTraceContextPropagator());
  trace.setGlobalTracerProvider(trazas);
  logs.setGlobalLoggerProvider(registros);
  return {
    enviar: async () => {
      await Promise.all([trazas.forceFlush(), registros.forceFlush()]);
    },
  };
}

/** Next.js y las librerías escriben errores completos en la consola. Se deja solo el aviso. */
export function silenciarConsola(): void {
  const avisar = (nivel: "warn" | "error") => () => {
    registro[nivel]("Aviso de una biblioteca", { biblioteca: "consola" });
  };
  console.error = avisar("error");
  console.warn = avisar("warn");
}

/** Cabeceras para que la API continúe la traza del pedido en curso. */
export function cabecerasDeTraza(): Record<string, string> {
  const cabeceras: Record<string, string> = {};
  propagation.inject(context.active(), cabeceras);
  return cabeceras;
}
