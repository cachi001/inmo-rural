// Falla si una alerta o un tablero cita una serie que Prometheus no tiene. Recibe por la entrada
// una lista de { origen, consulta }; las de las alertas las pide a Prometheus.
const base = "http://prometheus:9090/api/v1";
const pedir = async (ruta) => {
  const cuerpo = await (await fetch(base + ruta)).json();
  if (cuerpo.status !== "success") throw new Error(`${ruta}: ${cuerpo.error}`);
  return cuerpo.data;
};
let entrada = "";
for await (const parte of process.stdin) entrada += parte;
const citadas = JSON.parse(entrada);
for (const grupo of (await pedir("/rules")).groups)
  for (const regla of grupo.rules) citadas.push({ origen: regla.name, consulta: regla.query });

function* selectores(nodo) {
  if (!nodo || typeof nodo !== "object") return;
  if (nodo.type === "vectorSelector" || nodo.type === "matrixSelector") {
    yield `{${nodo.matchers.map(({ name, type, value }) => `${name}${type}${JSON.stringify(value)}`).join(",")}}`;
    return;
  }
  for (const hijo of Object.values(nodo)) yield* selectores(hijo);
}
const faltan = new Set();
const vistos = new Map();
for (const { origen, consulta } of citadas) {
  const arbol = await pedir(`/parse_query?${new URLSearchParams({ query: consulta })}`);
  for (const selector of selectores(arbol)) {
    if (!vistos.has(selector))
      vistos.set(selector, (await pedir(`/series?${new URLSearchParams({ "match[]": selector })}`)).length);
    if (!vistos.get(selector)) faltan.add(`${origen}: ${selector}`);
  }
}
for (const falta of faltan) console.log(falta);
console.log(`Citadas: ${vistos.size}. Inexistentes: ${faltan.size}`);
process.exit(faltan.size ? 1 : 0);
