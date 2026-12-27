// Muestra las trazas y los registros de un pedido. Desde la raíz:
//   docker compose -f infra/compose.yml run --rm buscar <trace_id>
// Sirve el `trace_id` de un error tal como lo ve el usuario.
const id = (process.argv[2] ?? "").replaceAll("-", "").toLowerCase();
if (!/^[0-9a-f]{32}$/.test(id)) {
  console.error("Uso: buscar <trace_id>. Tiene que tener 32 letras y números.");
  process.exit(2);
}

async function pedir(url) {
  const respuesta = await fetch(url, { signal: AbortSignal.timeout(10_000) });
  if (respuesta.status === 404) return null;
  if (!respuesta.ok) throw new Error(`${new URL(url).hostname} respondió ${respuesta.status}`);
  return respuesta.json();
}

const hora = (ms) => new Date(ms).toISOString().slice(0, 23);
const IDENTIFICADORES = /^(trace_id|span_id|flags|detected_level|service_|scope_|severity_|observed_)/;
const juntar = (pares) => pares.map(([clave, valor]) => `${clave}=${valor}`).join(" ");

const consulta = new URLSearchParams({
  query: `{service_name=~"coevo-.+"} | trace_id="${id}"`,
  since: "336h",
  limit: "500",
  direction: "forward",
});
const [trazas, registros] = await Promise.all([
  pedir(`http://jaeger:16686/api/v3/traces/${id}`),
  pedir(`http://loki:3100/loki/api/v1/query_range?${consulta}`),
]);

const valor = ({ stringValue, intValue }) => stringValue ?? intValue;
const tramos = (trazas?.result.resourceSpans ?? []).flatMap(({ resource, scopeSpans }) => {
  const servicio = valor(resource.attributes.find(({ key }) => key === "service.name").value);
  return scopeSpans.flatMap(({ spans }) => spans.map((tramo) => ({ ...tramo, servicio })));
});
const ms = (nanosegundos) => Number(nanosegundos) / 1e6;
console.log(`Trazas: ${tramos.length} etapas`);
for (const t of tramos.sort((a, b) => ms(a.startTimeUnixNano) - ms(b.startTimeUnixNano))) {
  const inicio = ms(t.startTimeUnixNano);
  const duracion = `${(ms(t.endTimeUnixNano) - inicio).toFixed(1)} ms`;
  const pares = juntar((t.attributes ?? []).filter(({ key }) => !key.startsWith("@")).map(({ key, value }) => [key, valor(value)]));
  const estado = t.status?.code ? " ERROR" : "";
  console.log(`  ${hora(inicio)} ${t.servicio} ${t.name} ${duracion}${estado} ${pares}`);
}

const lineas = (registros?.data.result ?? []).flatMap(({ stream, values }) =>
  values.map(([tiempo, mensaje]) => ({ tiempo: Number(tiempo) / 1e6, mensaje, stream })),
);
console.log(`Registros: ${lineas.length}`);
for (const { tiempo, mensaje, stream } of lineas.sort((a, b) => a.tiempo - b.tiempo)) {
  const pares = juntar(Object.entries(stream).filter(([clave]) => !IDENTIFICADORES.test(clave)));
  console.log(`  ${hora(tiempo)} ${stream.service_name} ${stream.severity_text} ${mensaje} ${pares}`);
}
if (tramos.length + lineas.length === 0) process.exit(1);
