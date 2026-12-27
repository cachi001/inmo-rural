import { createServer, type RequestListener, type Server } from "node:http";
import type { AddressInfo } from "node:net";

import { renderToStaticMarkup } from "react-dom/server";
import { afterEach, expect, test } from "vitest";

import { BotonReintentar } from "../inicio/BotonReintentar";
import { consultarEstado } from "../inicio/consultarEstado";
import { Estado } from "../inicio/Estado";

let servidor: Server | undefined;

async function api(responder: RequestListener): Promise<string> {
  const nuevo = createServer(responder);
  servidor = nuevo;
  await new Promise<void>((listo) => nuevo.listen(0, "127.0.0.1", listo));
  return `http://127.0.0.1:${(nuevo.address() as AddressInfo).port}`;
}

afterEach(() => {
  servidor?.closeAllConnections();
  servidor?.close();
  servidor = undefined;
});

test("disponible cuando la API está lista", async () => {
  const url = await api((pedido, respuesta) => {
    respuesta.statusCode = pedido.url === "/salud/listo" ? 200 : 404;
    respuesta.end('{"estado":"listo"}');
  });
  expect(await consultarEstado(url)).toBe("disponible");
});

test.each([
  [503, '{"estado":"listo"}'],
  [200, "<html>"],
  [200, "null"],
  [200, '{"estado":"otro"}'],
])("no disponible con respuesta %i %s", async (codigo, cuerpo) => {
  const url = await api((_, respuesta) => {
    respuesta.statusCode = codigo;
    respuesta.end(cuerpo);
  });
  expect(await consultarEstado(url)).toBe("no-disponible");
});

test("no disponible si la API está caída", async () => {
  expect(await consultarEstado("http://127.0.0.1:1")).toBe("no-disponible");
});

test("no disponible si la API tarda demasiado", async () => {
  const url = await api(() => undefined);
  expect(await consultarEstado(url, 100)).toBe("no-disponible");
});

test("la página caída ofrece reintentar y no muestra detalles técnicos", () => {
  const boton = <BotonReintentar consultando={false} alReintentar={() => undefined} />;
  const html = renderToStaticMarkup(<Estado estado="no-disponible" accion={boton} />);
  expect(html).toContain("No pudimos conectarnos");
  expect(html).toContain("Volver a intentar");
  expect(html).not.toMatch(/http|api|503/i);
});

test("la página disponible no ofrece reintentar", () => {
  const html = renderToStaticMarkup(<Estado estado="disponible" accion={<button />} />);
  expect(html).toContain("El servicio está funcionando");
  expect(html).not.toContain("<button");
});

test("mientras consulta, el botón queda deshabilitado", () => {
  const html = renderToStaticMarkup(
    <BotonReintentar consultando alReintentar={() => undefined} />,
  );
  expect(html).toContain("disabled");
  expect(html).toContain("Consultando…");
});
