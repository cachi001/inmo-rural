import { readdirSync } from "node:fs";
import { join } from "node:path";

import { type NextFetchEvent, NextRequest } from "next/server";
import { afterEach, expect, test, vi } from "vitest";

import { proxy } from "../proxy";
import { fichaDe, RESERVADAS } from "../publico/disponible";

vi.mock("@clerk/nextjs/server", () => ({ clerkMiddleware: () => () => new Response(null) }));

const AVISO = "La ficha no está disponible en este momento";
const evento = {} as NextFetchEvent;
const pedir = (ruta: string) => proxy(new NextRequest(`https://inmorural.localhost${ruta}`), evento);

afterEach(() => {
  vi.restoreAllMocks();
});

test("con la API sin servicio, la ficha pública responde 503 con un aviso neutro", async () => {
  vi.spyOn(globalThis, "fetch").mockResolvedValue(new Response("{}", { status: 503 }));
  for (const ruta of ["/ensayo/lote", "/ensayo/lote/qr"]) {
    const respuesta = await pedir(ruta);
    expect(respuesta?.status).toBe(503);
    expect(respuesta?.headers.get("cache-control")).toBe("no-store");
    expect(respuesta?.headers.get("x-robots-tag")).toBe("noindex");
    const politica = respuesta?.headers.get("content-security-policy") ?? "";
    expect(politica).toMatch(/script-src 'self' 'nonce-/);
    expect(politica).not.toContain("unsafe");
    const pagina = await respuesta?.text();
    expect(pagina).toContain(AVISO);
    // Los estilos de adentro llevan el valor que autoriza la política.
    expect(politica).toContain(`style-src 'nonce-${/<style nonce="([^"]+)"/.exec(pagina ?? "")?.[1]}'`);
  }
});

test("si la API no responde, también 503 y nunca 404", async () => {
  vi.spyOn(globalThis, "fetch").mockRejectedValue(new TypeError("fetch failed"));
  expect((await pedir("/ensayo/muestra"))?.status).toBe(503);
});

test("la consulta previa lee la respuesta entera, para no dejar la conexión tomada", async () => {
  for (const ruta of ["/ensayo/lote", "/ensayo", "/propiedades"]) {
    let leida = false;
    let descartada = false;
    const cuerpo = new ReadableStream({
      pull(control) {
        control.enqueue(new TextEncoder().encode("{}"));
        control.close();
        leida = true;
      },
      cancel() {
        descartada = true;
      },
    }, { highWaterMark: 0 });
    vi.spyOn(globalThis, "fetch").mockResolvedValue(new Response(cuerpo));
    expect((await pedir(ruta))?.status, ruta).not.toBe(503);
    expect({ leida, descartada }, ruta).toEqual({ leida: true, descartada: false });
  }
});

test("si la API contesta, la página decide: no se responde 503", async () => {
  vi.spyOn(globalThis, "fetch").mockResolvedValue(new Response("{}", { status: 404 }));
  const respuesta = await pedir("/ensayo/lote");
  expect(respuesta?.status).not.toBe(503);
  expect(respuesta?.headers.get("content-security-policy")).toMatch(/nonce-/);
});

test("la ficha y su QR no se indexan, y el mapa se habilita solo en la ficha", async () => {
  vi.spyOn(globalThis, "fetch").mockImplementation(async () => new Response("{}"));
  const mapa = "https://wms.ign.gob.ar";
  for (const [ruta, conMapa, robots] of [
    ["/ensayo/lote", true, "noindex"],
    ["/ensayo/qr", true, "noindex"],
    ["/ensayo/lote/qr", false, "noindex"],
    ["/", false, null],
  ] as const) {
    const cabeceras = (await pedir(ruta))?.headers;
    expect(cabeceras?.get("content-security-policy")?.includes(mapa), ruta).toBe(conMapa);
    expect(cabeceras?.get("x-robots-tag"), ruta).toBe(robots);
  }
  expect(fichaDe("/ensayo/lote/qr")).toEqual({ slug: "ensayo", referencia: "lote" });
});

test("las otras páginas no consultan la ficha", async () => {
  const consulta = vi.spyOn(globalThis, "fetch");
  for (const ruta of ["/lugares/mendoza", "/registrar", "/", "/ensayo/lote/otra", "/Ensayo/lote"]) {
    expect(fichaDe(ruta)).toBeUndefined();
    await pedir(ruta);
  }
  expect(consulta).not.toHaveBeenCalled();
  expect(fichaDe("/ensayo-1/LA-014")).toEqual({ slug: "ensayo-1", referencia: "la-014" });
});

test("ninguna página de primer nivel se confunde con una inmobiliaria", () => {
  const app = join(import.meta.dirname, "../app");
  const primeras = readdirSync(app, { withFileTypes: true })
    .filter((e) => e.isDirectory())
    .flatMap((e) =>
      e.name.startsWith("(")
        ? readdirSync(join(app, e.name), { withFileTypes: true }).filter((h) => h.isDirectory()).map((h) => h.name)
        : [e.name],
    )
    .filter((nombre) => !nombre.startsWith("["));
  expect(primeras.length).toBeGreaterThan(0);
  for (const nombre of primeras) expect(RESERVADAS.has(nombre), nombre).toBe(true);
});
