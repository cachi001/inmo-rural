import { readFileSync } from "node:fs";

import { type NextFetchEvent, NextRequest } from "next/server";
import { renderToStaticMarkup } from "react-dom/server";
import { afterEach, expect, test, vi } from "vitest";

import Inicio from "../app/(sitio)/page";
import PaginaNosotros from "../app/(sitio)/nosotros/page";
import PaginaGeneral, { metadata } from "../app/(sitio)/propiedades/page";
import PaginaSumar from "../app/(sitio)/sumar/page";
import type { Pagina as Datos } from "../catalogo/api";
import { leerBusqueda } from "../catalogo/busqueda";
import { Menu } from "../comun/Menu";
import { proxy } from "../proxy";
import { Pie } from "../publico/Pie";
import { fichaDe } from "../publico/disponible";
import { menu } from "../publico/menu";
import { ORIGEN_DEL_MAPA } from "../ubicacion/mapaBase";

vi.mock("@clerk/nextjs/server", () => ({ clerkMiddleware: () => () => new Response(null) }));
vi.mock("next/navigation", () => ({
  redirect: (a: string) => {
    throw new Error(`redirige a ${a}`);
  },
  useRouter: () => ({ refresh: () => undefined }),
}));

afterEach(() => {
  vi.restoreAllMocks();
});

type Ficha = Datos["items"][number];
const ficha = (agencia: string, slug: string): Ficha => ({
  referencia: "la-024",
  agencia,
  contacto: "ventas@ensayo.invalid",
  url: `https://inmorural.localhost/${slug}/la-024`,
  operacion: "venta",
  tipo: "campo",
  titulo: `Campo de ${agencia}`,
  zona: "Paraje La Porteña",
  precio: { modo: "consultar" },
  ofrecida_m2: "361000.0000",
  imagenes: [],
  estado: "disponible",
});
const DOS = { items: [ficha("Ensayo Uno", "uno"), ficha("Ensayo Dos", "dos")] };

/** Responde la salud y el catálogo, y anota lo que se pidió. */
const api = (catalogo: Datos | number, salud = 200) => {
  const pedidos: URL[] = [];
  vi.spyOn(globalThis, "fetch").mockImplementation(async (entrada) => {
    const url = new URL(entrada instanceof Request ? entrada.url : String(entrada));
    pedidos.push(url);
    if (url.pathname === "/salud/listo") return Response.json({ estado: "listo" }, { status: salud });
    return typeof catalogo === "number" ? Response.json({}, { status: catalogo }) : Response.json(catalogo);
  });
  return pedidos;
};
const html = async (pagina: Promise<unknown> | unknown) => renderToStaticMarkup((await pagina) as never);
const general = (parametros: Record<string, string> = {}) =>
  html(PaginaGeneral({ searchParams: Promise.resolve(parametros) }));
const pedir = (ruta: string) => proxy(new NextRequest(`https://inmorural.localhost${ruta}`), {} as NextFetchEvent);

test("la portada muestra lo más nuevo en venta, con su inmobiliaria y su ficha", async () => {
  const pedidos = api(DOS);
  const portada = await html(Inicio());
  expect(pedidos.at(-1)?.pathname).toBe("/api/v1/publico/ofertas");
  expect(pedidos.at(-1)?.searchParams.get("operacion")).toBe("venta");
  expect(portada).toContain('href="/uno/la-024?volver=%2F"');
  expect(portada).toContain('href="/dos/la-024?volver=%2F"');
  expect(portada).toContain("Ensayo Dos");
  expect(portada).toContain('href="/propiedades?operacion=venta"');
  expect(portada).toContain("Campos, casas y lotes en venta y alquiler.");
  expect(portada).toContain('name="operacion"');
  expect(portada).toContain('action="/propiedades"');
});

test("sin propiedades la portada lo dice", async () => {
  api({ items: [] });
  expect(await html(Inicio())).toContain("Todavía no hay propiedades publicadas");
});

test.each<[string, Datos | number, number]>([
  ["la API no está lista", { items: [] }, 503],
  ["el catálogo da 429", 429, 200],
])("la portada sigue si %s, sin dar 500", async (_, catalogo, salud) => {
  api(catalogo, salud);
  const portada = await html(Inicio());
  expect(portada).toContain("No pudimos conectarnos");
  expect(portada).toContain("propiedad rural");
  expect(portada).not.toContain("En venta ahora");
});

test("el buscador de la portada llega a los filtros de la lista", () => {
  expect(leerBusqueda({ zona: "Pergamino", tipo: "casa", sup: "" }).consulta).toEqual({ zona: "Pergamino", tipo: "casa" });
  expect(leerBusqueda({ tipo: "campo", sup: "chica" }).consulta).toEqual({ tipo: "campo", medida: "ofrecida", max_m2: "200000.0000" });
  expect(leerBusqueda({ tipo: "campo", sup: "media" }).consulta).toEqual({
    tipo: "campo",
    minimo_exclusivo: true,
    medida: "ofrecida",
    min_m2: "200000.0000",
    max_m2: "400000.0000",
  });
  expect(leerBusqueda({ tipo: "campo", sup: "grande" }).consulta).toMatchObject({ min_m2: "400000.0000", minimo_exclusivo: true });
  expect(leerBusqueda({ sup: "toString" }).consulta).toEqual({});
});

test("«Todas las propiedades» nombra la inmobiliaria de cada una y no se indexa", async () => {
  api(DOS);
  const pagina = await general({ tipo: "campo" });
  expect(pagina).toContain("Propiedades rurales");
  for (const texto of ["Ensayo Uno", "Ensayo Dos", 'href="/uno/la-024?volver=%2Fpropiedades%3Ftipo%3Dcampo"', 'href="/dos/la-024?volver=%2Fpropiedades%3Ftipo%3Dcampo"']) {
    expect(pagina).toContain(texto);
  }
  expect(pagina).toContain('action="/propiedades"');
  expect(metadata.robots).toEqual({ index: false });
});

test("sin nada publicado o sin resultados, la lista dice cosas distintas", async () => {
  api({ items: [] });
  expect(await general()).toContain("Todavía no hay propiedades publicadas");
  expect(await general({ tipo: "lote" })).toContain("No encontramos propiedades con estos filtros");
});

test("un cursor viejo vuelve al principio de la misma búsqueda", async () => {
  api(400);
  await expect(general({ tipo: "campo", cursor: "viejo" })).rejects.toThrow("redirige a /propiedades?tipo=campo");
});

test.each([500, 503, 429])("con la API en %i, /propiedades responde 503 con un aviso neutro", async (estado) => {
  const pedidos = api(estado);
  const respuesta = await pedir("/propiedades");
  expect(respuesta?.status).toBe(503);
  expect(respuesta?.headers.get("x-robots-tag")).toBe("noindex");
  expect(await respuesta?.text()).toContain("Las propiedades no están disponibles");
  expect(pedidos.map((u) => u.pathname)).toEqual(["/api/v1/publico/ofertas"]);
});

test("/propiedades habilita el mapa; las otras páginas propias, no", async () => {
  api({ items: [] });
  const lista = await pedir("/propiedades?mapa=1");
  expect(lista?.headers.get("content-security-policy")).toContain(ORIGEN_DEL_MAPA);
  expect(lista?.headers.get("x-robots-tag")).toBe("noindex");
  for (const ruta of ["/nosotros", "/sumar"]) {
    expect((await pedir(ruta))?.headers.get("content-security-policy")).not.toContain(ORIGEN_DEL_MAPA);
    expect(fichaDe(`${ruta}/x`)).toBeUndefined();
  }
});

test("las páginas informativas y el pie no prometen lo que todavía no existe", async () => {
  api(DOS);
  const todo = [await html(Inicio()), await html(PaginaNosotros()), await html(PaginaSumar()), await html(<Pie />)].join();
  expect(todo).not.toMatch(/3D|recorrido|contorno|relieve|satelital/i);
  // Ninguna imagen se pide a otro sitio.
  expect(todo).not.toMatch(/wikimedia|src="http/);
  for (const href of ["/propiedades", "/nosotros", "/sumar", "/registrar", "/ingresar"]) {
    expect(todo).toContain(`href="${href}"`);
  }
});

test("el menú lleva a las páginas de las maquetas y marca la actual", () => {
  const salida = renderToStaticMarkup(<Menu entradas={menu} actual="/nosotros" />);
  expect([...salida.matchAll(/>([^<]+)<\/a>/g)].map((m) => m[1])).toEqual([
    "Todas las propiedades",
    "Campos",
    "Casas",
    "Lotes",
    "Nosotros",
    "Para inmobiliarias",
  ]);
  expect(salida).toContain('href="/nosotros" aria-current="page"');
});

test("la lista de reservados es la misma que la de la API", () => {
  const lista = (texto: string) => [...texto.matchAll(/"([a-z]+)"/g)].map((m) => m[1]);
  const web = readFileSync("publico/disponible.ts", "utf8");
  expect(lista(/RESERVADAS[^[]*\[([^\]]*)\]/.exec(web)?.[1] ?? "")).toEqual([
    "administracion",
    "api",
    "ingresar",
    "lugares",
    "nosotros",
    "panel",
    "propiedades",
    "registrar",
    "salud",
    "sumar",
  ]);
});

test("C09 Inicio ofrece imágenes adaptativas locales y conserva los JPEG de respaldo", async () => {
  api(DOS);
  const vista = await html(Inicio());
  const imagenes = vista.match(/<picture[\s\S]*?<\/picture>/g) ?? [];
  expect(imagenes).toHaveLength(2);
  for (const [i, nombre] of ["campo", "casa"].entries()) {
    const imagen = imagenes[i] ?? "";
    expect(imagen).toContain(`src="/portada/${nombre}.jpg"`);
    expect(imagen).toContain('type="image/avif"');
    expect(imagen).toContain('type="image/webp"');
    expect(imagen.match(/media="\(max-width: 480px\)/g)).toHaveLength(2);
    const variantes = [...imagen.matchAll(/(\/portada\/[a-z]+-(\d+)\.(avif|webp))/g)];
    expect(variantes).toHaveLength(4);
    const original = readFileSync(`public/portada/${nombre}.jpg`).length;
    for (const [, ruta, ancho, tipo] of variantes) {
      const bytes = readFileSync(`public${ruta}`);
      expect(bytes.toString("ascii", 8, 12)).toBe(tipo === "avif" ? "avif" : "WEBP");
      expect(bytes.length).toBeLessThan(original);
      expect(ruta).toBe(`/portada/${nombre}-${ancho}.${tipo}`);
    }
  }
  expect(imagenes[0]).toMatch(/fetchPriority="high"/i);
  expect(imagenes[1]).toContain('loading="lazy"');
  expect(await html(PaginaNosotros())).toContain("/portada/casa-640.webp");
});
