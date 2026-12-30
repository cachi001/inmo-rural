import { renderToStaticMarkup } from "react-dom/server";
import { afterEach, expect, test, vi } from "vitest";

import { conectar } from "../cartera/api";
import { type Ficha, leerFicha } from "../publico/api";
import { superficieDe, vistaDe } from "../publico/datos";
import { AvisoDeRetiro, FichaPublica } from "../publico/Ficha";
import NoEncontrada from "../app/(sitio)/not-found";
import PaginaDeRespuesta from "../app/(privado)/panel/[slug]/respuesta/page";
import { copiar, preparar } from "../respuesta/api";
import { abrirMenu, comprobada, puedeCompartir, sigueValiendo, VALE_MS } from "../respuesta/compartir";
import { alCopiar, alPreparar, conSaludo, vigenteHasta } from "../respuesta/datos";
import { copiarAlTocar } from "../respuesta/portapapeles";

const { ofertas } = vi.hoisted(() => ({ ofertas: vi.fn<() => Promise<unknown[]>>() }));
vi.mock("../cartera/acceso", () => ({ exigirAcceso: async () => ({ acceso: { perfil: "vendedor" }, api: {} }) }));
vi.mock("../cartera/api", async (original) => ({ ...(await original<object>()), todasLasOfertas: ofertas }));
vi.mock("../respuesta/acciones", () => ({ prepararRespuesta: vi.fn(), copiarRespuesta: vi.fn() }));
vi.mock("next/navigation", () => ({ useRouter: () => ({ refresh: () => undefined, replace: () => undefined }) }));
afterEach(() => vi.unstubAllGlobals());

const URL_FICHA = "https://inmorural.localhost/ensayo-1/la-014";
const TEXTO = `Campo La Aurora (ref. la-014), en Pergamino.\n36,1 ha · USD 7.800 por ha.\nFotos y ubicación: ${URL_FICHA}`;
const PREPARACION = "0f1e2d3c-0000-4000-8000-000000000010";
const FICHA: Ficha = {
  referencia: "la-014",
  agencia: "Inmobiliaria de ensayo",
  contacto: "Canal de ensayo",
  url: URL_FICHA,
  operacion: "venta",
  tipo: "campo",
  titulo: "Campo La Aurora",
  zona: "Pergamino",
  precio: { modo: "informado", importe: "7800.00", moneda: "USD", base: "ha" },
  total: "281580.00",
  ofrecida_m2: "361000.0000",
  imagenes: [],
  estado: "disponible",
};

const json = (estado: number, cuerpo: unknown) =>
  new Response(JSON.stringify(cuerpo), { status: estado, headers: { "Content-Type": "application/json" } });

const falsa = (...respuestas: Response[]) => {
  const pedidos: Request[] = [];
  const pedir = vi.fn<typeof fetch>(async (entrada) => {
    pedidos.push(entrada as Request);
    return respuestas[pedidos.length - 1] ?? Response.error();
  });
  return { pedir, pedidos };
};

const primero = (pedidos: readonly Request[]): Request => {
  const [pedido] = pedidos;
  if (!pedido) throw new Error("No hubo pedido");
  return pedido;
};

// --- Ficha pública ---

test("la ficha muestra precio total, por hectárea y superficie en hectáreas", () => {
  expect(vistaDe(FICHA)).toEqual({
    precio: "USD 281.580",
    porHectarea: "USD 7.800 por hectárea",
    superficie: "36,1 ha",
  });
  expect(vistaDe({ ...FICHA, precio: { modo: "consultar" } }).precio).toBe("A consultar");
  const total = { ...FICHA, precio: { ...FICHA.precio, base: "total" as const, importe: "120000.50" } };
  expect(vistaDe(total)).toMatchObject({ precio: "USD 120.000,50", porHectarea: undefined });
  expect(superficieDe({ tipo: "casa", cubierta_m2: "120.0000" })).toBe("120 m² cubiertos");
  expect(superficieDe({ tipo: "lote", ofrecida_m2: "450.5000" })).toBe("450,5 m²");
});

test("la ficha lleva el contacto de la agencia y no muestra fotos ni mapa", () => {
  const html = renderToStaticMarkup(<FichaPublica ficha={FICHA} />);
  expect(html).toContain("Campo La Aurora");
  expect(html).toContain("Pergamino · ref. la-014");
  expect(html).toContain("Canal de ensayo");
  expect(html).toContain("USD 281.580");
  expect(html).not.toContain("<img");
  expect(html).not.toContain("<canvas");
});

test("leer la ficha distingue publicada, antecedente, retirada y no encontrada", async () => {
  const antecedente = { referencia: "la-025", estado: "reservada", mensaje: "Esta propiedad está reservada." };
  const { pedir, pedidos } = falsa(json(200, FICHA), json(200, antecedente), json(410, {}), json(404, {}));
  expect(await leerFicha("https://api.test", "ensayo-1", "la-014", pedir)).toEqual({ tipo: "ficha", ficha: FICHA });
  expect(await leerFicha("https://api.test", "ensayo-1", "la-025", pedir)).toEqual({ tipo: "antecedente", antecedente });
  expect(await leerFicha("https://api.test", "ensayo-1", "la-024", pedir)).toEqual({ tipo: "retirada" });
  expect(await leerFicha("https://api.test", "ensayo", "lote", pedir)).toEqual({ tipo: "no_encontrada" });
  expect(new URL(primero(pedidos).url).pathname).toBe("/api/v1/publico/ensayo-1/ofertas/la-014");
  expect(primero(pedidos).headers.get("Authorization")).toBeNull();
});

test("una falla de la API no se muestra como «no encontrada»", async () => {
  const { pedir } = falsa(json(503, {}));
  await expect(leerFicha("https://api.test", "ensayo-1", "la-014", pedir)).rejects.toThrow();
});

test("la retirada no muestra nada de la oferta", () => {
  expect(renderToStaticMarkup(<AvisoDeRetiro />)).toContain("ya no está publicada");
});

// --- Respuesta copiable ---

test("solo con 200 y texto se copia; un 409 avisa que cambió y no copia", () => {
  expect(alCopiar(200, { texto: TEXTO, version: 2 })).toEqual({ tipo: "copiar", texto: TEXTO, version: 2 });
  expect(alCopiar(409, undefined)).toEqual({ tipo: "cambio" });
  expect(alCopiar(200, { version: 2 })).toMatchObject({ tipo: "error", repetible: true });
  expect(alCopiar(503, undefined)).toMatchObject({ tipo: "error", repetible: true });
  expect(alCopiar(404, undefined)).toMatchObject({ tipo: "error" });
  expect(alCopiar(404, undefined)).not.toHaveProperty("repetible");
});

test("preparar: 201 trae el texto; 409 pide preparar de nuevo y 422 dice que no está disponible", () => {
  const preparada = { id: PREPARACION, version: 1, texto: TEXTO, url: URL_FICHA, vence_en: "2026-12-28T18:40:00Z" };
  expect(alPreparar(201, preparada)).toEqual({ tipo: "preparada", preparacion: preparada });
  expect(alPreparar(409, undefined)).toEqual({ tipo: "cambio" });
  expect(alPreparar(422, undefined)).toEqual({ tipo: "error", mensaje: "Esta propiedad no está publicada y disponible." });
  expect(alPreparar(403, undefined)).toEqual({ tipo: "error", mensaje: "Tu perfil no puede preparar respuestas." });
});

const disponible = (referencia: string) => ({
  id: referencia,
  referencia,
  visibilidad: "publicada",
  disponibilidad: "disponible",
  version_comercial: 2,
  resumen: { titulo: `Campo ${referencia}` },
});
const pagina = async (ref?: string) =>
  renderToStaticMarkup(
    await PaginaDeRespuesta({
      params: Promise.resolve({ slug: "ensayo-1" }),
      searchParams: Promise.resolve(ref === undefined ? {} : { ref }),
    }),
  );

test("si la propiedad pedida ya no se ofrece, avisa y no pasa a otra", async () => {
  ofertas.mockResolvedValue([disponible("la-001"), { ...disponible("la-014"), disponibilidad: "reservada" }]);
  const html = await pagina("la-014");
  expect(html).toContain("Esa propiedad ya no está disponible");
  expect(html).not.toContain("Copiar respuesta");
  expect(await pagina()).toContain("Copiar respuesta");
  expect(await pagina("LA-001")).toContain("Copiar respuesta");
});

test("una ficha que no se muestra lleva el aviso en español", () => {
  expect(renderToStaticMarkup(<NoEncontrada />)).toContain("No encontramos esta página");
});

/** Un portapapeles que, como el del navegador, espera el contenido prometido. */
function portapapeles() {
  const copiados: string[] = [];
  const write = vi.fn(async (items: { datos: { "text/plain": Promise<Blob> } }[]) => {
    for (const { datos } of items) copiados.push(await (await datos["text/plain"]).text());
  });
  vi.stubGlobal("ClipboardItem", class { constructor(readonly datos: Record<string, Promise<Blob>>) {} });
  vi.stubGlobal("navigator", { clipboard: { write } });
  return { copiados, write };
}

test("la copia empieza en el toque, antes de que responda la API", async () => {
  const { copiados, write } = portapapeles();
  const { promise, resolve } = Promise.withResolvers<ReturnType<typeof alCopiar>>();
  const copiado = copiarAlTocar(promise);
  expect(write).toHaveBeenCalledOnce();
  expect(copiados).toEqual([]);
  resolve({ tipo: "copiar", texto: TEXTO, version: 2 });
  expect(await copiado).toBe(true);
  expect(copiados).toEqual([TEXTO]);
});

test("si la API no habilita la copia, no se escribe nada", async () => {
  const { copiados } = portapapeles();
  expect(await copiarAlTocar(Promise.resolve({ tipo: "cambio" }))).toBe(false);
  expect(copiados).toEqual([]);
});

test("sin ClipboardItem se copia el texto cuando llega", async () => {
  const writeText = vi.fn(async () => undefined);
  vi.stubGlobal("ClipboardItem", undefined);
  vi.stubGlobal("navigator", { clipboard: { writeText } });
  expect(await copiarAlTocar(Promise.resolve({ tipo: "copiar", texto: TEXTO, version: 2 }))).toBe(true);
  expect(writeText).toHaveBeenCalledWith(TEXTO);
});

test("la vigencia se muestra en hora argentina", () => {
  expect(vigenteHasta("2026-12-28T18:40:00Z")).toBe("Vigente hasta las 15:40");
});

test("copiar manda la versión de la preparación y la clave, y devuelve el texto de la API", async () => {
  const { pedir, pedidos } = falsa(
    json(200, { preparacion_id: PREPARACION, estado: "habilitada", version: 2, texto: TEXTO, enlace: URL_FICHA }),
    json(409, { status: 409, code: "conflicto" }),
  );
  const api = conectar("https://api.test", "t", "agencia", pedir);
  expect(await copiar(api, PREPARACION, 1, "clave-1")).toEqual({ tipo: "copiar", texto: TEXTO, version: 2 });
  const pedido = primero(pedidos);
  expect(new URL(pedido.url).pathname).toBe(`/api/v1/agencias/agencia/preparaciones/${PREPARACION}/salida`);
  expect(pedido.headers.get("X-Version-Esperada")).toBe("1");
  expect(pedido.headers.get("Idempotency-Key")).toBe("clave-1");
  expect(await pedido.json()).toEqual({ accion: "copiar" });
  expect(await copiar(api, PREPARACION, 1, "clave-2")).toEqual({ tipo: "cambio" });
});

test("preparar manda solo la oferta y su versión comercial", async () => {
  const { pedir, pedidos } = falsa(
    json(201, {
      id: PREPARACION,
      version: 1,
      estado: "preparada",
      vence_en: "2026-12-28T18:40:00Z",
      version_oferta: 3,
      texto: TEXTO,
      url: URL_FICHA,
    }),
  );
  const api = conectar("https://api.test", "t", "agencia", pedir);
  const r = await preparar(api, "0f1e2d3c-0000-4000-8000-000000000001", 3, "clave-1");
  expect(r).toMatchObject({ tipo: "preparada", preparacion: { id: PREPARACION, version: 1, texto: TEXTO } });
  expect(await primero(pedidos).json()).toEqual({ oferta_id: "0f1e2d3c-0000-4000-8000-000000000001", version_oferta: 3 });
});

// --- Compartir (M4) ---

test("el saludo se agrega en el navegador, delante del texto de la API", () => {
  expect(conSaludo(TEXTO)).toBe(`Hola.\n${TEXTO}`);
});

test("al menú del teléfono va solo el texto, sin destinatario ni canal", async () => {
  const share = vi.fn(async () => undefined);
  vi.stubGlobal("navigator", { share });
  expect(puedeCompartir()).toBe(true);
  expect(await abrirMenu(TEXTO)).toBe("compartida");
  expect(share).toHaveBeenCalledExactlyOnceWith({ text: TEXTO });
});

test("un navegador que no comparte no ofrece el botón", async () => {
  vi.stubGlobal("navigator", {});
  expect(puedeCompartir()).toBe(false);
  ofertas.mockResolvedValue([disponible("la-001")]);
  expect(await pagina()).not.toContain(">Compartir<");
});

test.each([
  ["AbortError", "cerrado"],
  ["NotAllowedError", "falta_toque"],
  ["DataError", "fallo"],
])("si el navegador rechaza con %s, el resultado es %s", async (nombre, esperado) => {
  vi.stubGlobal("navigator", { share: () => Promise.reject(new DOMException("no", nombre)) });
  expect(await abrirMenu(TEXTO)).toBe(esperado);
});

test("«Compartir ahora» vale un minuto, para esa preparación y nunca más que su vigencia", () => {
  const ahora = Date.parse("2026-12-28T18:00:00Z");
  const c = comprobada(PREPARACION, TEXTO, "2026-12-28T18:30:00Z", ahora);
  expect(sigueValiendo(c, PREPARACION, ahora + VALE_MS - 1)).toBe(true);
  expect(sigueValiendo(c, PREPARACION, ahora + VALE_MS)).toBe(false);
  expect(sigueValiendo(c, "otra", ahora)).toBe(false);
  expect(sigueValiendo(undefined, PREPARACION, ahora)).toBe(false);
  const porVencer = comprobada(PREPARACION, TEXTO, "2026-12-28T18:00:10Z", ahora);
  expect(sigueValiendo(porVencer, PREPARACION, ahora + 10_000)).toBe(false);
});
