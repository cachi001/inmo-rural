import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import PaginaDelQr from "../app/(sitio)/[slug]/[ref]/qr/page";
import type { Ficha } from "../publico/api";
import { consultaDe, contactoEscrito, iniciales, numeroDeWhatsApp } from "../publico/contacto";
import { caracteristicasDe } from "../publico/datos";
import { AvisoDeAntecedente, FichaPublica, PaginaDeCodigo } from "../publico/Ficha";
import { dibujarQr } from "../publico/qr";

const { leer } = vi.hoisted(() => ({ leer: vi.fn<() => Promise<unknown>>() }));
vi.mock("../publico/api", () => ({ leerFicha: leer }));

const URL_FICHA = "https://inmorural.localhost/ensayo-1/la-014";
const FICHA: Ficha = {
  referencia: "la-014",
  agencia: "Los Algarrobos",
  contacto: "Canal de ensayo",
  url: URL_FICHA,
  operacion: "venta",
  tipo: "campo",
  titulo: "Campo La Aurora & hijos",
  zona: "Pergamino",
  precio: { modo: "informado", importe: "7800.00", moneda: "USD", base: "ha" },
  total: "281580.00",
  ofrecida_m2: "361000.0000",
  imagenes: [],
  estado: "disponible",
};
const COMPLETA: Ficha = {
  ...FICHA,
  whatsapp: "261 555 0110",
  correo: "consultas@ensayo.invalid",
  uso_actual: "Agrícola",
  acceso: "Camino rural",
  agua: "Molino",
  mejoras: "Alambrado",
  destacados: ["Apto riego"],
  ubicacion: { precision: "zona", punto: { type: "Point", coordinates: [-59.2, -37.4] } },
};
const dibujar = (ficha: Ficha) => renderToStaticMarkup(<FichaPublica ficha={ficha} />);

test("el mismo celular argentino, escrito de cualquier forma, da el mismo enlace", () => {
  for (const cargado of [
    "261 555 0110",
    "(0261) 15-555 0110",
    "0261 15 555 0110",
    "261 15 555 0110",
    "54 9 261 555 0110",
    "+54 9 261 555 0110",
    "+54 261 555 0110",
    "9 261 555 0110",
  ]) {
    expect(numeroDeWhatsApp(cargado), cargado).toBe("5492615550110");
  }
  // Códigos de área de dos y de cuatro cifras.
  expect(numeroDeWhatsApp("011 15 5550 1101")).toBe("5491155501101");
  expect(numeroDeWhatsApp("02635 15 550110")).toBe("5492635550110");
  // Dentro del número, un 15 no se toca.
  expect(numeroDeWhatsApp("261 155 0110")).toBe("5492611550110");
});

test("un número del exterior va con + y uno que no se entiende no arma enlace", () => {
  expect(numeroDeWhatsApp("+598 99 123 456")).toBe("59899123456");
  for (const cargado of ["555 0110", "15 555 0110", "598 99 123 456", "+1 23", "261 555 01101", "0800 555 0110"]) {
    expect(numeroDeWhatsApp(cargado), cargado).toBeUndefined();
  }
});

test("«Consultar» lleva la propiedad y la referencia por WhatsApp, o por correo si no sirve", () => {
  const porWhatsApp = new URL(consultaDe(COMPLETA)?.enlace ?? "");
  expect(porWhatsApp.origin + porWhatsApp.pathname).toBe("https://wa.me/5492615550110");
  expect(porWhatsApp.searchParams.get("text")).toBe(
    `Hola, quiero consultar por Campo La Aurora & hijos (ref. la-014): ${URL_FICHA}`,
  );
  for (const whatsapp of [undefined, "555 0110"]) {
    const consulta = consultaDe({ ...FICHA, correo: "a?b&c@ensayo.invalid", ...(whatsapp && { whatsapp }) });
    const porCorreo = new URL(consulta?.enlace ?? "");
    expect(consulta?.texto).toBe("Consultar por correo");
    expect(decodeURIComponent(porCorreo.pathname)).toBe("a?b&c@ensayo.invalid");
    expect(porCorreo.searchParams.get("subject")).toBe("Consulta por Campo La Aurora & hijos (ref. la-014)");
  }
  expect(consultaDe(FICHA)).toBeUndefined();
  expect(contactoEscrito(FICHA)).toBe("Canal de ensayo");
});

test("las iniciales saltean los nexos", () => {
  expect(iniciales("Los Algarrobos")).toBe("LA");
  expect(iniciales("Campos del Valle")).toBe("CV");
  expect(iniciales("Ñandú")).toBe("Ñ");
});

test("solo aparece lo que se informó", () => {
  const claves = (ficha: Ficha) => caracteristicasDe(ficha).map(([clave]) => clave);
  expect(claves(FICHA)).toEqual(["Superficie", "Operación", "Tipo"]);
  expect(claves(COMPLETA)).toEqual(["Superficie", "Operación", "Tipo", "Uso actual", "Acceso", "Agua", "Mejoras"]);
  expect(caracteristicasDe({ ...FICHA, tipo: "casa", cubierta_m2: "142.0000", terreno_m2: "1250.0000" })).toEqual([
    ["Superficie cubierta", "142 m²"],
    ["Terreno", "1.250 m²"],
    ["Operación", "Venta"],
    ["Tipo", "Casa"],
  ]);
  const minima = dibujar(FICHA);
  for (const ausente of ["Destacados", "Ubicación", "Sobre la propiedad", "wa.me", "mailto:"]) {
    expect(minima).not.toContain(ausente);
  }
  const completa = dibujar(COMPLETA);
  for (const presente of ["Apto riego", "Zona aproximada", "Molino", "https://wa.me/5492615550110", "/ensayo-1/la-014/qr"]) {
    expect(completa).toContain(presente);
  }
});

test("el QR y la hoja llevan la dirección de la ficha", () => {
  const { trazo } = dibujarQr(URL_FICHA);
  const html = renderToStaticMarkup(<PaginaDeCodigo ficha={COMPLETA} />);
  // Uno en pantalla y otro en la hoja.
  expect(html.split(trazo)).toHaveLength(3);
  expect(html).toContain("inmorural.localhost/ensayo-1/la-014");
  expect(html).toContain("El precio y la disponibilidad pueden cambiar");
  expect(html).toContain('href="/ensayo-1/la-014"');
});

test("sin estar disponible, la página del QR muestra el aviso y ningún código", async () => {
  const pagina = async () =>
    renderToStaticMarkup(await PaginaDelQr({ params: Promise.resolve({ slug: "ensayo-1", ref: "LA-014" }) }));
  leer.mockResolvedValueOnce({ tipo: "ficha", ficha: FICHA });
  expect(await pagina()).toContain("Código QR de esta propiedad");
  expect(leer).toHaveBeenLastCalledWith(expect.any(String), "ensayo-1", "la-014");
  for (const [estado, mensaje] of [
    ["reservada", "Esta propiedad está reservada."],
    ["vendida", "Esta propiedad ya se vendió."],
    ["alquilada", "Esta propiedad ya se alquiló."],
  ] as const) {
    const antecedente = { referencia: "la-014", estado, mensaje };
    leer.mockResolvedValueOnce({ tipo: "antecedente", antecedente });
    const html = await pagina();
    expect(html).toBe(renderToStaticMarkup(<AvisoDeAntecedente antecedente={antecedente} />));
    expect(html).toContain(mensaje.slice(0, -1));
    expect(html).not.toContain("Código QR");
  }
  leer.mockResolvedValueOnce({ tipo: "retirada" });
  expect(await pagina()).toContain("ya no está publicada");
  leer.mockResolvedValueOnce({ tipo: "no_encontrada" });
  await expect(pagina()).rejects.toThrow("404");
});
