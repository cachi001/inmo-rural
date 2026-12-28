import { mkdirSync, mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

import { crearCliente } from "@inmorural/cliente";
import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { politicaDeContenido } from "../comun/csp";
import { NOMBRE_DE_MARCA } from "../comun/marca";
import { Menu } from "../comun/Menu";
import { generarIndice } from "../scripts/generar-menu";

test("sin entradas no se muestra un menú vacío", () => {
  expect(renderToStaticMarkup(<Menu entradas={[]} />)).toBe("");
});

test("el menú respeta el orden declarado y desempata por dirección", () => {
  const html = renderToStaticMarkup(
    <Menu
      entradas={[
        { texto: "Canales", href: "/canales", orden: 2 },
        { texto: "Cartera", href: "/cartera", orden: 1 },
        { texto: "Agencia", href: "/agencia", orden: 2 },
      ]}
    />,
  );
  expect([...html.matchAll(/href="([^"]+)"/g)].map((m) => m[1])).toEqual([
    "/cartera",
    "/agencia",
    "/canales",
  ]);
});

test("el índice reúne los módulos que declaran menú", () => {
  const raiz = mkdtempSync(join(tmpdir(), "menu-"));
  for (const modulo of ["ofertas", "cartera", "sin-menu", "generado"]) mkdirSync(join(raiz, modulo));
  writeFileSync(join(raiz, "generado/menu.ts"), "");
  expect(generarIndice(raiz)).toContain("= [];");
  for (const modulo of ["ofertas", "cartera"]) {
    writeFileSync(join(raiz, modulo, "menu.ts"), "");
  }
  const indice = generarIndice(raiz);
  expect(indice).toContain('m0 } from "../cartera/menu"');
  expect(indice).toContain('m1 } from "../ofertas/menu"');
  expect(indice).toContain("[...m0, ...m1]");
  expect(indice).not.toContain("sin-menu");
});

test("la política de contenido no admite scripts en línea sin autorización", () => {
  const politica = politicaDeContenido("abc");
  expect(politica).toContain("'nonce-abc'");
  expect(politica).toContain("frame-ancestors 'none'");
  expect(politica).not.toContain("unsafe");
});

test("la marca coincide con el sistema de diseño", () => {
  const marca = readFileSync("../../design-system/brand.js", "utf8");
  expect(marca).toContain(`BRAND_NAME = "${NOMBRE_DE_MARCA}"`);
});

test("el cliente generado llama a la API versionada", async () => {
  const pedido = vi.fn<typeof fetch>(async () => Response.json({}));
  await crearCliente("https://inmorural.test").GET("/publico/{slug}/ofertas", {
    params: { path: { slug: "demo" } },
    fetch: pedido,
  });
  const enviado = pedido.mock.calls[0]?.[0] as Request;
  expect(enviado.url).toBe("https://inmorural.test/api/v1/publico/demo/ofertas");
});
