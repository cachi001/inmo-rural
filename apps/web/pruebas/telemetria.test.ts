import { createServer } from "node:http";
import type { AddressInfo } from "node:net";

import { SpanStatusCode, trace } from "@opentelemetry/api";
import { InMemoryLogRecordExporter } from "@opentelemetry/sdk-logs";
import { InMemorySpanExporter } from "@opentelemetry/sdk-trace";
import { ESLint } from "eslint";
import { beforeEach, expect, test } from "vitest";

import { permitidos } from "../comun/permitidos";
import { registro } from "../comun/registro";
import { iniciarTelemetria } from "../comun/telemetria";
import { consultarEstado } from "../inicio/consultarEstado";

const SEÑUELO = "3515550199";
const trazas = new InMemorySpanExporter();
const registros = new InMemoryLogRecordExporter();
const { enviar } = iniciarTelemetria({ trazas, registros });

beforeEach(async () => {
  await enviar();
  trazas.reset();
  registros.reset();
});

function salida(): string {
  const tramos = trazas
    .getFinishedSpans()
    .map((t) => [t.name, t.attributes, t.events, t.links, t.status, t.resource.attributes]);
  const lineas = registros.getFinishedLogRecords().map((r) => [r.body, r.attributes]);
  return JSON.stringify([tramos, lineas]);
}

test("solo pasa lo permitido y con la forma esperada", () => {
  expect(
    permitidos({
      "http.route": "/ofertas/[referencia]",
      "http.request.method": SEÑUELO,
      "http.target": `/x?tel=${SEÑUELO}`,
      "error.type": `falló ${SEÑUELO}`,
      telefono: SEÑUELO,
    }),
  ).toEqual({ "http.route": "/ofertas/[referencia]" });
});

test("un pedido de Next.js sale sin su dirección ni el texto del error", async () => {
  trace.getTracer("next.js").startActiveSpan(`GET /${SEÑUELO}`, (tramo) => {
    tramo.setAttributes({
      "next.span_type": "BaseServer.handleRequest",
      "http.method": "GET",
      "http.target": `/${SEÑUELO}?tel=${SEÑUELO}`,
      "http.status_code": 500,
      "next.route": "/ofertas/[referencia]",
    });
    trace
      .getTracer("next.js")
      .startSpan(`fetch GET http://api/${SEÑUELO}`, {
        attributes: { "next.span_type": "AppRender.fetch", "http.url": SEÑUELO },
      })
      .end();
    registro.error("Falla", { telefono: SEÑUELO, "error.type": "TypeError" });
    tramo.recordException(new Error(SEÑUELO));
    tramo.setStatus({ code: SpanStatusCode.ERROR, message: SEÑUELO });
    tramo.end();
  });
  await enviar();
  expect(salida()).not.toContain(SEÑUELO);
  expect(trazas.getFinishedSpans().map((t) => t.name)).toEqual([
    "AppRender.fetch",
    "GET /ofertas/[referencia]",
  ]);
  const ids = [
    ...trazas.getFinishedSpans().map((t) => t.spanContext().traceId),
    ...registros.getFinishedLogRecords().map((r) => r.spanContext?.traceId),
  ];
  expect(ids).toHaveLength(4);
  expect(new Set(ids).size).toBe(1);
});

test("la API recibe la traza del pedido", async () => {
  let recibida: string | undefined;
  const servidor = createServer((pedido, respuesta) => {
    recibida = pedido.headers.traceparent as string | undefined;
    respuesta.end('{"estado":"listo"}');
  });
  await new Promise<void>((listo) => servidor.listen(0, "127.0.0.1", listo));
  const { port } = servidor.address() as AddressInfo;
  const id = await trace.getTracer("x").startActiveSpan("x", async (tramo) => {
    await consultarEstado(`http://127.0.0.1:${port}`);
    tramo.end();
    return tramo.spanContext().traceId;
  });
  servidor.close();
  expect(recibida?.split("-")[1]).toBe(id);
});

test("el estilo rechaza mensajes armados con variables", async () => {
  const eslint = new ESLint();
  const revisar = async (codigo: string) =>
    (await eslint.lintText(codigo, { filePath: "comun/ejemplo.ts" }))[0]?.messages.map(
      (m) => m.ruleId,
    );
  expect(await revisar('registro.info("Texto fijo");\n')).toEqual([]);
  expect(await revisar("registro.info(`Tel ${telefono}`);\n")).toContain("no-restricted-syntax");
  expect(await revisar('registro.info("Tel " + telefono);\n')).toContain("no-restricted-syntax");
});
