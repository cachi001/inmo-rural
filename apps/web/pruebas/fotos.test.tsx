// Aceptación de C-11b en la web: pantalla de fotos (C09, N06) y ficha pública con fotos (C10).
// Es la aceptación aprobada de la ficha: no se modifica al implementar.
//
// Fija la interfaz:
// - `apps/web/fotos/Fotos.tsx` exporta `Fotos({ archivos, fotos, encargada })`.
//   Cada foto elegida, en orden, lleva `data-orden="<id>"`; la primera dice «Portada».
// - `apps/web/fotos/orden.ts` exporta `mover(fotos, id, paso)` y `hacerPortada(fotos, id)`.
// - `FichaPublica` dibuja `ficha.imagenes` en orden; la primera es la portada.
import type { ReactElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import type { Ficha } from "../publico/api";
import { FichaPublica } from "../publico/Ficha";

vi.mock("next/navigation", () => ({ useRouter: () => ({ refresh: () => undefined, push: () => undefined }) }));
vi.mock("@clerk/nextjs/server", () => ({ auth: async () => ({ getToken: async () => null }) }));
vi.mock("next/cache", () => ({ revalidatePath: () => undefined }));

type Estado = "pendiente" | "listo" | "autorizado" | "revocado" | "fallido";
type Archivo = { id: string; tipo: "image/jpeg" | "image/png"; bytes: number; estado: Estado; version: number };
type Pantalla = { Fotos: (props: { archivos: Archivo[]; fotos: string[]; encargada: boolean }) => ReactElement };
type Orden = {
  mover: (fotos: string[], id: string, paso: -1 | 1) => string[];
  hacerPortada: (fotos: string[], id: string) => string[];
};

const id = (n: number) => `0f1e2d3c-0000-4000-8000-0000000000${String(n).padStart(2, "0")}`;
const archivo = (n: number, estado: Estado): Archivo => ({ id: id(n), tipo: "image/jpeg", bytes: 65000, estado, version: 2 });
const ARCHIVOS = [archivo(1, "autorizado"), archivo(2, "autorizado"), archivo(3, "listo"), archivo(4, "pendiente"), archivo(5, "revocado")];
const FOTOS = [id(2), id(1)];

const cargar = async <T,>(ruta: string): Promise<T> => {
  const modulo = await import(/* @vite-ignore */ ruta).catch(() => undefined);
  expect(modulo, `falta ${ruta}`).toBeDefined();
  return modulo as T;
};

const pantalla = async (encargada: boolean) => {
  const { Fotos } = await cargar<Pantalla>("../fotos/Fotos");
  return renderToStaticMarkup(<Fotos archivos={ARCHIVOS} fotos={FOTOS} encargada={encargada} />);
};

const botones = (html: string, texto: string) => html.match(new RegExp(`<button[^>]*>[^<]*${texto}`, "g")) ?? [];

// --- C09: pantalla de fotos ---

test("C09 la pantalla deja subir JPEG o PNG y muestra el estado de cada foto", async () => {
  const html = await pantalla(true);
  expect(html).toMatch(/<input[^>]*type="file"[^>]*accept="image\/jpeg,image\/png"|<input[^>]*accept="image\/jpeg,image\/png"[^>]*type="file"/);
  for (const estado of ["Autorizada", "Lista", "Pendiente", "Revocada"]) expect(html).toContain(estado);
});

test("C09 la portada es la primera foto elegida y el orden se respeta", async () => {
  const html = await pantalla(true);
  const orden = [...html.matchAll(/data-orden="([^"]+)"/g)];
  expect(orden.map((m) => m[1])).toEqual(FOTOS);
  const [primera, segunda] = orden.map((m) => m.index ?? 0);
  expect(html.slice(primera, segunda)).toContain("Portada");
  expect(html.slice(segunda)).not.toContain("Portada");
});

test("C09 la encargada autoriza las listas y revoca pendientes, listas o autorizadas", async () => {
  const html = await pantalla(true);
  expect(botones(html, "Autorizar")).toHaveLength(1);
  expect(botones(html, "Revocar")).toHaveLength(4);
});

test("C09 mover y hacer portada cambian el orden sin perder ni repetir fotos", async () => {
  const { mover, hacerPortada } = await cargar<Orden>("../fotos/orden");
  const [a, b, c] = [id(1), id(2), id(3)];
  expect(mover([a, b, c], c, -1)).toEqual([a, c, b]);
  expect(mover([a, b, c], a, -1)).toEqual([a, b, c]);
  expect(mover([a, b, c], c, 1)).toEqual([a, b, c]);
  expect(hacerPortada([a, b, c], c)).toEqual([c, a, b]);
  expect(hacerPortada([a, b, c], a)).toEqual([a, b, c]);
});

// --- N06: sin perfil de encargada no hay permiso ---

test("N06 el vendedor y el colaborador ven las fotos pero no autorizan ni revocan", async () => {
  const html = await pantalla(false);
  expect(html).toContain("Autorizada");
  expect([...html.matchAll(/data-orden="([^"]+)"/g)].map((m) => m[1])).toEqual(FOTOS);
  expect(botones(html, "Autorizar")).toHaveLength(0);
  expect(botones(html, "Revocar")).toHaveLength(0);
});

// --- C10: ficha pública con fotos ---

const URL_FICHA = "https://inmorural.localhost/ensayo-1/la-014";
const IMAGEN = (n: number) => `https://inmorural.localhost/api/v1/publico/ensayo-1/ofertas/la-014/imagenes/${id(n)}`;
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
  imagenes: [IMAGEN(2), IMAGEN(1)],
  estado: "disponible",
};

test("C10 la ficha pública muestra las fotos en orden con la portada primero", () => {
  const html = renderToStaticMarkup(<FichaPublica ficha={FICHA} />);
  const fuentes = [...html.matchAll(/<img[^>]*src="([^"]+)"/g)].map((m) => m[1]);
  expect(fuentes).toEqual([IMAGEN(2), IMAGEN(1)]);
  for (const etiqueta of html.match(/<img[^>]*>/g) ?? []) expect(etiqueta).toMatch(/alt="[^"]+"/);
});

test("C10 sin fotos la ficha sigue mostrando el texto, sin imágenes", () => {
  const html = renderToStaticMarkup(<FichaPublica ficha={{ ...FICHA, imagenes: [] }} />);
  expect(html).toContain("Campo La Aurora");
  expect(html).not.toContain("<img");
});

test("la galería anuncia sus controles y omite el visor cuando no hay imágenes", () => {
  const vista = renderToStaticMarkup(<FichaPublica ficha={FICHA} />);
  expect(vista).toContain('aria-haspopup="dialog"');
  expect(vista).toContain('aria-label="Siguiente"');
  expect(vista).toContain('aria-label="Anterior"');
  expect(vista).toContain("Foto 1 de 2");
  const vacia = renderToStaticMarkup(<FichaPublica ficha={{ ...FICHA, imagenes: [] }} />);
  expect(vacia).toContain("Sin fotos publicadas");
  expect(vacia).not.toContain('aria-label="Siguiente"');
});

test("C09 solo la portada tiene prioridad y las fotos públicas siguen usando la URL autorizada", () => {
  const html = renderToStaticMarkup(<FichaPublica ficha={FICHA} />);
  const fotos = html.match(/<img[^>]*>/g) ?? [];
  expect(fotos).toHaveLength(2);
  expect(fotos[0]).toMatch(/fetchPriority="high"/i);
  expect(fotos[1]).toContain('loading="lazy"');
  expect(fotos.join("")).not.toMatch(/srcset|_next\/image/i);
});
