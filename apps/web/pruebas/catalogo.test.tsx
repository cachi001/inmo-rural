import { type NextFetchEvent, NextRequest } from "next/server";
import { renderToStaticMarkup } from "react-dom/server";
import { afterEach, expect, test, vi } from "vitest";

import Pagina, { metadata } from "../app/(sitio)/[slug]/(catalogo)/page";
import { leerCatalogo, type Pagina as Datos } from "../catalogo/api";
import { Catalogo } from "../catalogo/Catalogo";
import { cuenta, iniciales, notaDelMapa, tarjetasDe } from "../catalogo/datos";
import { catalogoDe } from "../catalogo/disponible";
import { criterios, direccion, leerBusqueda, type Parametros, regreso } from "../catalogo/busqueda";
import { politicaDeContenido } from "../comun/csp";
import { proxy } from "../proxy";
import { ORIGEN_DEL_MAPA } from "../ubicacion/mapaBase";

vi.mock("@clerk/nextjs/server", () => ({ clerkMiddleware: () => () => new Response(null) }));
vi.mock("next/navigation", () => ({
  notFound: () => {
    throw new Error("404");
  },
  redirect: (a: string) => {
    throw new Error(`redirige a ${a}`);
  },
}));

afterEach(() => {
  vi.restoreAllMocks();
});

type Ficha = Datos["items"][number];
const ficha = (cambios: Partial<Ficha> = {}): Ficha => ({
  referencia: "la-024",
  agencia: "Los Algarrobos",
  contacto: "ventas@ensayo.invalid",
  url: "https://inmorural.localhost/algarrobos/la-024",
  operacion: "venta",
  tipo: "campo",
  titulo: "Campo La Aurora",
  zona: "Paraje La Porteña",
  precio: { modo: "informado", importe: "7800.00", moneda: "USD", base: "ha" },
  total: "281580.00",
  ofrecida_m2: "361000.0000",
  imagenes: [],
  ubicacion: { precision: "paraje", punto: { type: "Point", coordinates: [-59.16, -37.37] } },
  estado: "disponible",
  ...cambios,
});
const sinZona = ficha({ referencia: "la-021", titulo: "Casa con parque" });
delete sinZona.ubicacion;
const pagina = (items: Ficha[], siguiente?: string): Datos => ({ items, sin_punto: 0, ...(siguiente && { siguiente }) });
const responder = (...respuestas: (Datos | number)[]) => {
  const pedidos: URL[] = [];
  vi.spyOn(globalThis, "fetch").mockImplementation(async (entrada) => {
    pedidos.push(new URL((entrada as Request).url));
    const r = respuestas[pedidos.length - 1] ?? 500;
    return typeof r === "number" ? Response.json({}, { status: r }) : Response.json(r);
  });
  return pedidos;
};
const abrir = async (parametros: Parametros = {}, slug = "algarrobos") =>
  renderToStaticMarkup(await Pagina({ params: Promise.resolve({ slug }), searchParams: Promise.resolve(parametros) }));
const consulta = (parametros: Parametros) => leerBusqueda(parametros).consulta;

// Filtros

test("«más de 50 ha» se pide en metros cuadrados y sin incluir el valor", () => {
  expect(consulta({ medida: "ofrecida", contar: "mas", min: "50", unidad: "ha" })).toEqual({
    medida: "ofrecida",
    min_m2: "500000.0000",
    minimo_exclusivo: true,
  });
  expect(consulta({ min: "50", max: "50" })).toEqual({ medida: "ofrecida", min_m2: "500000.0000", max_m2: "500000.0000" });
  expect(consulta({ medida: "cubierta", max: "1.250,5", unidad: "m2" })).toEqual({ medida: "cubierta", max_m2: "1250.5000" });
});

test("el formulario vacío no filtra: ni la moneda ni la medida que vienen elegidas", () => {
  const vacio = { tipo: "", operacion: "", zona: "  ", medida: "ofrecida", contar: "mas", min: "", max: "", unidad: "ha", moneda: "ARS", total: "", hectarea: "" };
  expect(leerBusqueda(vacio)).toMatchObject({ consulta: {}, errores: {}, puestos: 0, mapa: false, cursor: undefined });
});

test("los topes llevan su moneda", () => {
  expect(consulta({ total: "200.000", moneda: "USD" })).toEqual({ moneda: "USD", max_total: "200000.00" });
  expect(consulta({ hectarea: "2.000,50", moneda: "ARS" })).toEqual({ moneda: "ARS", max_ha: "2000.50" });
});

test("un valor desconocido o repetido no rompe la página", () => {
  expect(leerBusqueda({ tipo: "chacra", operacion: ["venta", "alquiler"], moneda: "EUR", otra: "x" })).toMatchObject({
    campos: { tipo: "", operacion: "venta", moneda: "USD" },
    consulta: { operacion: "venta" },
  });
});

test("lo mal escrito y los rangos imposibles se señalan en su campo", () => {
  expect(leerBusqueda({ min: "80", max: "50" }).errores).toEqual({ min: "El mínimo no puede ser mayor que el máximo." });
  expect(Object.keys(leerBusqueda({ min: "50", max: "50", contar: "mas" }).errores)).toEqual(["min"]);
  expect(leerBusqueda({ min: "9", max: "10" }).errores).toEqual({});
  const mal = leerBusqueda({ min: "cincuenta", max: "0", total: "-1", hectarea: "1,234", zona: "x".repeat(81) });
  expect(Object.keys(mal.errores).toSorted()).toEqual(["hectarea", "max", "min", "total", "zona"]);
});

test("la dirección conserva la búsqueda y no escribe lo de siempre", () => {
  const { campos } = leerBusqueda({ tipo: "campo", contar: "mas", min: "50", zona: "Córdoba & sierras" });
  const enlace = direccion("algarrobos", { campos, mapa: true, cursor: "abc.la-1" });
  const partes = Object.fromEntries(new URL(enlace, "https://x.test").searchParams);
  expect(partes).toEqual({ tipo: "campo", contar: "mas", min: "50", zona: "Córdoba & sierras", mapa: "1", cursor: "abc.la-1" });
  expect(leerBusqueda(partes).campos).toEqual(campos);
  expect(direccion("algarrobos", {})).toBe("/algarrobos");
});

// Página

test("muestra cada propiedad con su precio, su superficie y el enlace a la ficha", async () => {
  const pedidos = responder(pagina([ficha(), sinZona]));
  const html = await abrir();
  expect(pedidos.map(String)).toEqual(["http://api:8000/api/v1/publico/algarrobos/ofertas"]);
  expect(html).toContain("Propiedades de Los Algarrobos");
  expect(html).toContain("2 propiedades");
  expect(html).toContain('href="/algarrobos/la-024?volver=%2Falgarrobos"');
  for (const texto of ["Campo en venta", "36,1 ha", "USD 281.580", "USD 7.800 por hectárea", "Ver mapa"]) {
    expect(html).toContain(texto);
  }
  expect(html).not.toContain("Página siguiente");
  expect(html).not.toContain("Limpiar filtros");
  expect(metadata.robots).toEqual({ index: false });
});

test("con filtros mal puestos conserva lo escrito y no muestra propiedades", async () => {
  const pedidos = responder(pagina([ficha()]));
  const html = await abrir({ min: "80", max: "50", tipo: "campo" });
  // Solo pide el nombre de la inmobiliaria.
  expect(pedidos.map((p) => p.search)).toEqual(["?limite=1"]);
  expect(html).toContain("Revisá los filtros");
  expect(html).toMatch(/<details[^>]* open=""/);
  expect(html).toMatch(/aria-invalid="true" aria-describedby="error-min" name="min" value="80"/);
  expect(html).toContain('id="error-min"');
  expect(html).not.toContain("Campo La Aurora");
});

test("sin resultados no es lo mismo que sin propiedades", async () => {
  responder(pagina([]), pagina([ficha()]));
  const filtrado = await abrir({ tipo: "casa" });
  expect(filtrado).toContain("No encontramos propiedades con estos filtros");
  expect(filtrado).toContain("Limpiar filtros");
  vi.restoreAllMocks();
  responder(pagina([]), pagina([]));
  const vacia = await abrir({ tipo: "casa" });
  expect(vacia).toContain("Todavía no hay propiedades publicadas");
  expect(vacia).not.toContain("filtros");
});

test("inexistente da 404 y una falla no se muestra como vacío", async () => {
  responder(404);
  await expect(abrir()).rejects.toThrow("404");
  await expect(abrir({}, "Con Espacios")).rejects.toThrow("404");
  vi.restoreAllMocks();
  responder(503);
  await expect(abrir()).rejects.toThrow("La API no respondió");
  responder(429);
  await expect(leerCatalogo("http://api:8000", "algarrobos", {})).rejects.toThrow("La API no respondió");
});

test("una página vencida vuelve al principio de la misma búsqueda", async () => {
  responder(400);
  await expect(abrir({ tipo: "campo", cursor: "viejo", mapa: "1" })).rejects.toThrow(
    "redirige a /algarrobos?tipo=campo&mapa=1",
  );
});

test("pasar de página y de vista conserva los filtros", async () => {
  responder(pagina([ficha()], "huella.la-024"));
  const html = (await abrir({ tipo: "campo", cursor: "huella.la-030" })).replaceAll("&amp;", "&");
  expect(html).toContain("Página con 1 propiedad<");
  expect(html).toContain('href="/algarrobos?tipo=campo&mapa=1&cursor=huella.la-030"');
  expect(html).toContain('href="/algarrobos?tipo=campo&cursor=huella.la-024"');
  expect(html).toContain('href="/algarrobos?tipo=campo"');
});

test("el mapa acompaña a la lista y dice cuántas no tienen zona", () => {
  const html = renderToStaticMarkup(
    <Catalogo slug="algarrobos" inmobiliaria="Los Algarrobos" busqueda={leerBusqueda({ mapa: "1" })} pagina={pagina([ficha(), sinZona])} />,
  );
  expect(html).toContain("Ver lista");
  expect(html).toContain("1 propiedad no tiene zona marcada y está solo en la lista.");
  expect(html).toContain("Casa con parque");
  expect(html).toContain("Instituto Geográfico Nacional");
  expect(html).toContain('type="hidden" name="mapa" value="1"');
});

test("cada tarjeta muestra su portada, y sin fotos queda solo el texto", () => {
  const portada = "https://inmorural.localhost/api/v1/publico/algarrobos/ofertas/la-024/imagenes/1";
  const con = ficha({ imagenes: [portada] });
  const html = renderToStaticMarkup(
    <Catalogo slug="algarrobos" inmobiliaria="Los Algarrobos" busqueda={leerBusqueda({})} pagina={pagina([con, sinZona])} />,
  );
  expect(html.match(/<img[^>]*>/g)).toHaveLength(1);
  expect(html).toContain(`src="${portada}"`);
  expect(html).toContain('loading="lazy"');
  expect(html).toMatch(/fetchPriority="high"/i);
});

test("los textos cuentan bien", () => {
  expect([cuenta(1, false), cuenta(25, true)]).toEqual(["1 propiedad", "Página con 25 propiedades"]);
  expect(notaDelMapa(0)).not.toContain("solo en la lista");
  expect(notaDelMapa(2)).toContain("2 propiedades no tienen zona marcada y están solo en la lista.");
  expect([iniciales("Los Algarrobos SRL"), iniciales("ñandú")]).toEqual(["LA", "Ñ"]);
});

// Proxy y política de contenido

const pedir = (ruta: string) => proxy(new NextRequest(`https://inmorural.localhost${ruta}`), {} as NextFetchEvent);

test("sin servicio, el catálogo responde 503 con un aviso y sin guardarse", async () => {
  for (const falla of [503, 500, 429]) {
    responder(falla);
    vi.mocked(globalThis.fetch).mockResolvedValue(new Response("{}", { status: falla }));
    const r = await pedir("/algarrobos?tipo=campo");
    expect(r?.status).toBe(503);
    expect(r?.headers.get("cache-control")).toBe("no-store");
    const texto = (await r?.text()) ?? "";
    expect(texto).toContain("Las propiedades no están disponibles en este momento");
    expect(texto).toContain('content="noindex"');
    const nonce = /style-src 'nonce-([^']+)'/.exec(r?.headers.get("content-security-policy") ?? "")?.[1];
    expect(texto).toContain(`<style nonce="${nonce}">`);
  }
  vi.spyOn(globalThis, "fetch").mockRejectedValue(new TypeError("fetch failed"));
  expect((await pedir("/algarrobos"))?.status).toBe(503);
});

test("el catálogo habilita el mapa y no se indexa", async () => {
  vi.spyOn(globalThis, "fetch").mockImplementation(async () => new Response("{}", { status: 200 }));
  const cabeceras = (await pedir("/algarrobos"))?.headers;
  const catalogo = cabeceras?.get("content-security-policy") ?? "";
  expect(catalogo).toContain(`connect-src 'self' ${ORIGEN_DEL_MAPA}`);
  expect(catalogo).toContain("worker-src 'self' blob:;");
  expect(catalogo).not.toMatch(/clerk|unsafe/);
  expect(cabeceras?.get("x-robots-tag")).toBe("noindex");
  for (const ruta of ["/", "/registrar", "/lugares"]) {
    expect((await pedir(ruta))?.headers.get("content-security-policy"), ruta).not.toMatch(/ign\.gob|worker-src/);
  }
  expect(politicaDeContenido("abc")).not.toContain("worker-src");
});

test("solo es catálogo la dirección de una inmobiliaria", () => {
  expect(catalogoDe("/algarrobos")).toBe("algarrobos");
  for (const ruta of ["/", "/panel", "/registrar", "/api", "/algarrobos/la-024", "/Algarrobos", "/favicon.ico", "/a--b"]) {
    expect(catalogoDe(ruta), ruta).toBeUndefined();
  }
});

test("los cortes son inclusivos solo por arriba y dependen de la propiedad", () => {
  for (const [tipo, corte, tope, medida] of [
    ["campo", 200000, 400000, "ofrecida"],
    ["casa", 80, 150, "cubierta"],
    ["lote", 500, 1000, "ofrecida"],
  ] as const) {
    const tramos = ["chica", "media", "grande"].map((sup) => consulta({ tipo, sup }));
    const paso = tipo === "campo" ? 100 : 1;
    for (const [i, m2] of [corte - paso, corte, corte + paso, tope, tope + paso].entries()) {
      const indices = tramos.flatMap((t, j) =>
        (t.min_m2 === undefined || (t.minimo_exclusivo ? m2 > +t.min_m2 : m2 >= +t.min_m2)) &&
        (t.max_m2 === undefined || m2 <= +t.max_m2) ? [j] : [],
      );
      expect(indices, `${tipo} ${m2}`).toEqual([[0, 0, 1, 1, 2][i]]);
    }
    expect(tramos[1]).toMatchObject({ medida, minimo_exclusivo: true, max_m2: tope.toFixed(4) });
  }
  expect(consulta({ sup: "media" })).toEqual({});
  expect(consulta({ tipo: "casa", max: "150" })).toEqual({ tipo: "casa", medida: "cubierta", max_m2: "150.0000" });
  for (const tipo of ["lote", "casa"]) {
    const manual = leerBusqueda({ tipo, medida: "ofrecida", unidad: "ha", min: "1", sup: "media" });
    const vuelta = new URL(direccion("sur", manual), "https://ejemplo.invalid");
    expect(leerBusqueda(Object.fromEntries(vuelta.searchParams)).consulta).toEqual(manual.consulta);
  }
});

test("quitar un criterio conserva los demás y volver recupera el mapa y la página de la misma agencia", () => {
  const b = leerBusqueda({ tipo: "campo", operacion: "venta", zona: "Azul", sup: "media",
    total: "200.000", hectarea: "3.500", mapa: "1", cursor: "abc" });
  const activos = criterios(b);
  expect(activos).toHaveLength(6);
  expect(activos[0]?.campos).toEqual({ ...b.campos, zona: "" });
  expect(activos[2]?.campos).toMatchObject({ tipo: "", min: "", max: "", hectarea: "", total: "200.000" });
  expect(activos[4]?.campos).toEqual({ ...b.campos, total: "" });
  const origen = direccion("sur", b);
  expect(regreso("/sur/ca-014", origen).href).toBe(origen + "#oferta-/sur/ca-014");
  expect(regreso("/lomas/ca-014", origen).href).toBe("/lomas");
  for (const entrada of ["//otra.invalid", "https://otra.invalid/", "/panel", "/sur/otra", "/propiedades/../otra", undefined]) {
    expect(regreso("/sur/ca-014", entrada).href).toBe("/sur");
  }
});

test("sin JavaScript tampoco se arrastran hectáreas ni límites al pasar de campo a casa", () => {
  const b = leerBusqueda({ tipoAnterior: "campo", tipo: "casa", min: "20", unidad: "ha", medida: "ofrecida",
    hectarea: "3500", total: "200000", operacion: "venta", zona: "Azul" });
  expect(b.campos).toMatchObject({ tipo: "casa", unidad: "m2", medida: "cubierta", min: "", hectarea: "" });
  expect(b.consulta).toMatchObject({ max_total: "200000.00", operacion: "venta", zona: "Azul" });
});

test("el mapa identifica cada oferta por su agencia y conserva las que no tienen punto", () => {
  const otra = ficha({ agencia: "Campos del Oeste", url: "https://inmorural.localhost/oeste/la-024" });
  const html = renderToStaticMarkup(
    <Catalogo slug="propiedades" inmobiliaria={undefined} busqueda={leerBusqueda({ mapa: "1" })}
      pagina={pagina([ficha(), otra, { ...sinZona, url: "https://inmorural.localhost/algarrobos/la-021" }])} />,
  );
  expect(html).toContain("de esta página");
  expect(html).toContain('id="oferta-/algarrobos/la-024"');
  expect(html).toContain('id="oferta-/oeste/la-024"');
  expect(html).toContain("1 propiedad no tiene zona marcada");
  expect(html).toContain("Ver en el mapa");
});

test("sin puntos se conserva la lista sin inicializar el mapa", () => {
  const html = renderToStaticMarkup(
    <Catalogo slug="sur" inmobiliaria="Sur" busqueda={leerBusqueda({ mapa: "1" })} pagina={pagina([sinZona])} />,
  );
  expect(html).toContain("Sin zonas para mostrar");
  expect(html).toContain("Casa con parque");
  expect(html).not.toContain("Instituto Geográfico Nacional");
});

test("la cartera vacía ofrece una salida y el error 503 permite repetir la misma dirección", async () => {
  responder(pagina([]), pagina([]));
  const vacia = await abrir();
  expect(vacia).toContain('href="/propiedades"');
  expect(vacia).toContain("Explorar propiedades");
  vi.mocked(globalThis.fetch).mockResolvedValue(new Response("{}", { status: 503 }));
  const error = await pedir("/algarrobos?zona=Azul&mapa=1");
  expect(error?.status).toBe(503);
  expect(await error?.text()).toContain('<a href="">Reintentar</a>');
});

test("el mapa del catálogo no usa una ubicación exacta de la ficha individual", () => {
  const original = ficha();
  const exacta = ficha({ ubicacion: { ...original.ubicacion, precision: "exacta", punto: { type: "Point", coordinates: [-60, -38] } } });
  const [aproximada, sinZona] = tarjetasDe(undefined, pagina([original, exacta]));
  expect(aproximada?.punto).toEqual([-59.16, -37.37]);
  expect(sinZona?.punto).toBeUndefined();
});
