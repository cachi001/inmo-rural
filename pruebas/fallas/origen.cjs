// Muchos pedidos a la vez desde un mismo origen (el contenedor de la web), por la entrada.
// Uso: node - cuántos ruta [ruta...]. Las rutas se reparten por turno. Imprime cuántos hubo de cada código.
const https = require("node:https");

const [cuantos, ...rutas] = process.argv.slice(2);
const pedir = (ruta) =>
  new Promise((listo) => {
    https
      .get(
        { host: "entrada", port: 8443, path: ruta, servername: "inmorural.localhost", rejectUnauthorized: false, agent: false, headers: { Host: "inmorural.localhost" }, timeout: 15000 },
        (r) => {
          r.resume();
          r.on("end", () => listo(r.statusCode));
        },
      )
      .on("error", (e) => listo(e.code));
  });

Promise.all(Array.from({ length: Number(cuantos) }, (_, i) => pedir(rutas[i % rutas.length]))).then((codigos) => {
  const cuenta = {};
  for (const c of codigos) cuenta[c] = (cuenta[c] ?? 0) + 1;
  console.log(Object.entries(cuenta).map(([c, n]) => `${c}:${n}`).join(" "));
});
