// Hace de API, de web y de trabajador para infra/pruebas/alertas.sh. Solo datos inventados.
// Cambia de estado con http://127.0.0.1:9000/<modos separados por comas>
import { createServer } from "node:http";
import { createServer as escuchar } from "node:net";
import { randomBytes } from "node:crypto";

const SENUELO = process.env.SENUELO;
let modos = new Set();
let web;
const dato = (key, v) => ({ key, value: typeof v === "number" ? { intValue: String(v) } : { stringValue: v } });

function ajustarWeb() {
  if (modos.has("sin-web")) {
    web?.close();
    web = undefined;
  } else web ??= escuchar((s) => s.destroy()).on("error", () => {}).listen(3000);
}
ajustarWeb();
createServer((_, r) => r.writeHead(modos.has("sin-api") ? 503 : 200).end()).listen(8000);
createServer((p, r) => {
  modos = new Set(p.url.slice(1).split(","));
  ajustarWeb();
  if (modos.has("revision")) registro("Una tarea quedó en revisión");
  if (modos.has("demorada")) registro("Una tarea esperó demasiado");
  r.end();
}).listen(9000, "127.0.0.1");

const enviar = (que, cuerpo) =>
  fetch(`http://collector:4318/v1/${que}`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(cuerpo),
  }).catch(() => {});
const recurso = (servicio) => ({ attributes: [dato("service.name", servicio), dato("host.name", SENUELO)] });

function registro(mensaje) {
  const logRecords = [{ timeUnixNano: `${Date.now()}000000`, body: { stringValue: mensaje }, attributes: [dato("telefono", SENUELO)] }];
  return enviar("logs", { resourceLogs: [{ resource: recurso("inmorural-trabajador"), scopeLogs: [{ logRecords }] }] });
}
// En un solo envío, como los junta la API: cuentas sueltas del mismo instante se pierden.
function rechazos(cupos) {
  const logRecords = cupos.map((cupo) => ({ timeUnixNano: `${Date.now()}000000`, body: { stringValue: "Cupo agotado" }, attributes: [dato("cupo", cupo), dato("telefono", SENUELO)] }));
  return enviar("logs", { resourceLogs: [{ resource: recurso("inmorural-api"), scopeLogs: [{ logRecords }] }] });
}
function tramos(servicio, lista) {
  const ahora = Date.now();
  const spans = lista.map(({ name, kind, ms, error, datos }) => ({
    traceId: randomBytes(16).toString("hex"),
    spanId: randomBytes(8).toString("hex"),
    name,
    kind,
    startTimeUnixNano: `${ahora - ms}000000`,
    endTimeUnixNano: `${ahora}000000`,
    status: error ? { code: 2, message: SENUELO } : {},
    attributes: [...datos, dato("telefono", SENUELO), dato("url.full", `/x?tel=${SENUELO}`)],
  }));
  return enviar("traces", { resourceSpans: [{ resource: recurso(servicio), scopeSpans: [{ spans }] }] });
}
const pedido = (metodo, ms, codigo) => ({
  name: `${metodo} /api/v1/ensayo/{id}`,
  kind: 2,
  ms,
  datos: [dato("http.route", "/api/v1/ensayo/{id}"), dato("http.request.method", metodo), dato("http.response.status_code", codigo)],
});
const etapa = (name, error) => ({ name, kind: 1, ms: 3, error, datos: [] });

// Como el servicio `respaldo`: cuánto lleva sin salir cada parte.
function respaldo(segundos) {
  const t = `${Date.now()}000000`;
  const punto = (v, parte) => ({ timeUnixNano: t, asInt: String(v), attributes: parte ? [dato("parte", parte)] : [] });
  const metrics = [
    { name: "inmorural.respaldo.atraso", unit: "s", gauge: { dataPoints: ["base", "fotos", "copia"].map((p) => punto(segundos, p)) } },
    { name: "inmorural.respaldo.informado", unit: "s", gauge: { dataPoints: [punto(Math.floor(Date.now() / 1000))] } },
  ];
  return enviar("metrics", { resourceMetrics: [{ resource: recurso("inmorural-respaldo"), scopeMetrics: [{ metrics }] }] });
}

setInterval(() => {
  respaldo(modos.has("sin-respaldo") ? 200000 : 0);
  const lenta = modos.has("lenta");
  const lista = [etapa("base.espera"), etapa("base.transaccion"), etapa("base.transaccion", modos.has("errores"))];
  for (let i = 0; i < 5; i++) lista.push(pedido("GET", lenta ? 1200 : 40, 200), pedido("POST", lenta ? 2200 : 60, 201));
  if (modos.has("errores")) lista.push(pedido("GET", 40, 500));
  tramos("inmorural-api", lista);
  tramos("inmorural-trabajador", [{ name: "tarea", kind: 5, ms: 80, datos: [] }, etapa("base.transaccion")]);
  registro("Tarea completa");
  if (!modos.has("sin-latido")) registro("La cola avanza");
  if (modos.has("sin-cupo")) rechazos(["bajas", ...Array(5).fill("catalogo")]);
  if (modos.has("errores")) {
    registro("Una tarea falló y se va a reintentar");
    registro("El intento ya no estaba vigente y no se confirmó");
  }
}, 500);
process.on("SIGTERM", () => process.exit(0));
