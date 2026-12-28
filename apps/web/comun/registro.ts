import { type Context, context, logs, SeverityNumber, trace } from "@opentelemetry/api";
import pino from "pino";

import { permitidos } from "./permitidos";

export const SERVICIO = "inmorural-web";
export const VERSION = process.env.INMORURAL_VERSION ?? "local";

const NIVELES = {
  info: SeverityNumber.INFO,
  warn: SeverityNumber.WARN,
  error: SeverityNumber.ERROR,
} as const;

const salida = pino({
  base: { servicio: SERVICIO, version: VERSION },
  messageKey: "mensaje",
  timestamp: () => `,"tiempo":"${new Date().toISOString()}"`,
  formatters: { level: (nivel) => ({ nivel: nivel === "warn" ? "warning" : nivel }) },
});

function anotar(
  nivel: keyof typeof NIVELES,
  mensaje: string,
  datos: Record<string, unknown> = {},
  contexto: Context = context.active(),
): void {
  const limpios = permitidos(datos);
  const traza = trace.getSpanContext(contexto);
  const ids = traza ? { trace_id: traza.traceId, span_id: traza.spanId } : {};
  salida[nivel]({ ...ids, ...limpios }, mensaje);
  // Sin telemetría configurada, esto no hace nada.
  logs.getLogger(SERVICIO).emit({
    body: mensaje,
    severityNumber: NIVELES[nivel],
    severityText: nivel === "warn" ? "warning" : nivel,
    attributes: limpios,
    context: contexto,
  });
}

type Anotar = (mensaje: string, datos?: Record<string, unknown>, contexto?: Context) => void;

/** El único registro del servidor web. El mensaje es un texto fijo; los datos van aparte. */
export const registro: Record<keyof typeof NIVELES, Anotar> = {
  info: (...resto) => anotar("info", ...resto),
  warn: (...resto) => anotar("warn", ...resto),
  error: (...resto) => anotar("error", ...resto),
};
