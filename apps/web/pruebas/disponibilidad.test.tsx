import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { conectar } from "../cartera/api";
import { Detalle } from "../cartera/Detalle";
import { estadoDe, type Oferta, type Revision as RevisionDeOferta } from "../cartera/ficha";
import { cerrar, corregirImporte, liberar, reofertar, reservar } from "../disponibilidad/api";
import { cerrarOferta, reservarOferta } from "../disponibilidad/acciones";
import { type Comercial, comercial } from "../disponibilidad/cargar";
import {
  accionesDe,
  errorDeFecha,
  fechaYHora,
  leerVenta,
  lineas,
  type Operaciones,
  otraReferencia,
  respuestaDe,
} from "../disponibilidad/datos";
import { sinReserva } from "../revision/datos";
import { type Props, Revision } from "../revision/Revision";

vi.mock("next/navigation", () => ({ useRouter: () => ({ refresh: () => undefined, push: () => undefined }) }));
vi.mock("@clerk/nextjs/server", () => ({ auth: async () => ({ getToken: async () => null }) }));
vi.mock("next/cache", () => ({ revalidatePath: () => undefined }));

const id = (n: number) => `0f1e2d3c-0000-4000-8000-00000000000${n}`;
const MARTIN = id(7);
const LUCIA = id(8);
const NOMBRES = new Map([
  [MARTIN, "Martín Ojeda"],
  [LUCIA, "Lucía Ferreyra"],
]);
const SIN_PUBLICAR: Oferta = {
  id: id(1),
  inmueble_id: id(2),
  referencia: "la-014",
  operacion: "venta",
  version: 4,
  disponibilidad: "disponible",
  visibilidad: "publicada",
  version_comercial: 1,
  resumen: { tipo: "campo", estado: "aprobada", titulo: "Campo La Aurora" },
};
const OFERTA: Oferta = { ...SIN_PUBLICAR, revision_publica_id: id(3) };
const REVISION: RevisionDeOferta = {
  version_oferta: 4,
  id: id(3),
  estado: "aprobada",
  contenido: { titulo: "Campo La Aurora", precio: { modo: "consultar" }, pendientes: [] },
};
const RESERVA = {
  id: id(4),
  oferta_id: OFERTA.id,
  estado: "activa" as const,
  responsable_id: MARTIN,
  creado_en: "2026-12-28T14:40:00Z",
  version_oferta: 5,
};
const CIERRE = {
  id: id(5),
  oferta_id: OFERTA.id,
  reserva_id: RESERVA.id,
  tipo: "venta" as const,
  fecha: "2026-12-29T03:00:00Z",
  actor_id: LUCIA,
  importe_pendiente: false,
  version: 2,
  version_oferta: 6,
};
const VACIO: Operaciones = { oferta_id: OFERTA.id, version: 4, reservas: [] };
const VENDIDA: Operaciones = { ...VACIO, reservas: [{ ...RESERVA, estado: "consumida" }], cierre: CIERRE };
const IMPORTES = {
  cierre_id: CIERRE.id,
  version: 2,
  historial: [
    { importe_usd: "270000.00", motivo: "Cargado al registrar la venta.", numero: 1, fecha: "2026-12-29T13:05:00Z", actor_id: LUCIA },
    { importe_usd: "275000.00", motivo: "Se corrigió según la escritura.", numero: 2, fecha: "2026-12-30T12:12:00Z", actor_id: LUCIA },
  ],
};

const falsa = (...respuestas: Response[]) => {
  const pedidos: Request[] = [];
  const pedir = vi.fn<typeof fetch>(async (entrada) => {
    pedidos.push(entrada as Request);
    return respuestas[pedidos.length - 1] ?? Response.error();
  });
  return { api: conectar("https://api.test", "t", "agencia", pedir), pedidos };
};

const detalle = (
  perfil: "encargado" | "vendedor" | "colaborador",
  oferta: Partial<Oferta> = {},
  datos: Comercial = { operaciones: VACIO },
  revision: Partial<RevisionDeOferta> = {},
) =>
  renderToStaticMarkup(
    <Detalle
      slug="la-aurora"
      perfil={perfil}
      oferta={{ ...OFERTA, ...oferta }}
      tipo="campo"
      revision={{ ...REVISION, ...revision }}
      comercial={datos}
      nombres={NOMBRES}
    />,
  );

test("vendida y alquilada no comparten color con reservada", () => {
  const tono = (disponibilidad: Oferta["disponibilidad"]) => estadoDe({ ...OFERTA, disponibilidad }).tono;
  expect(tono("reservada")).toBe("res");
  expect(tono("vendida")).toBe("ven");
  expect(tono("alquilada")).toBe("ven");
});

test("cada perfil ve solo las acciones que admite el estado", () => {
  const de = (perfil: Parameters<typeof accionesDe>[0], visibilidad: Oferta["visibilidad"], disponibilidad: Oferta["disponibilidad"]) =>
    accionesDe(perfil, { visibilidad, disponibilidad });
  expect(de("encargado", "publicada", "disponible")).toEqual(["reservar", "cerrar"]);
  expect(de("vendedor", "publicada", "disponible")).toEqual(["reservar"]);
  expect(de("colaborador", "publicada", "disponible")).toEqual([]);
  expect(de("encargado", "publicada", "reservada")).toEqual(["cerrar", "liberar"]);
  expect(de("encargado", "oculta", "reservada")).toEqual(["cerrar", "liberar"]);
  expect(de("vendedor", "publicada", "reservada")).toEqual([]);
  expect(de("encargado", "oculta", "disponible")).toEqual([]);
  expect(de("encargado", "borrador", "disponible")).toEqual([]);
  expect(de("encargado", "publicada", "vendida")).toEqual(["reofertar"]);
  expect(de("encargado", "retirada", "disponible")).toEqual(["reofertar"]);
  expect(de("vendedor", "publicada", "alquilada")).toEqual([]);
});

test("el historial va de lo más nuevo a lo más viejo, con año y hora argentina", () => {
  expect(fechaYHora("2026-12-29T02:30:00Z")).toBe("28/12/2026 23:30");
  const liberada = { ...RESERVA, id: id(6), estado: "liberada" as const, final_en: "2026-12-28T12:00:00Z" };
  const lista = lineas({ ...VENDIDA, reservas: [RESERVA, liberada] }, NOMBRES);
  expect(lista.map((l) => l.hecho)).toEqual(["Vendida", "Reservada", "Reserva liberada", "Reservada"]);
  expect(lista[0]).toMatchObject({ quien: "Lucía Ferreyra", cuando: "29/12/2026" });
  expect(lista[2]?.quien).toBeUndefined();
});

test("lee el importe como se escribe acá y explica lo que no entiende", () => {
  expect(leerVenta("  ")).toEqual({});
  expect(leerVenta("270.000")).toEqual({ importe: "270000.00" });
  expect(leerVenta("999.999.999,99")).toEqual({ importe: "999999999.99" });
  expect(leerVenta("1.000.000.000")).toMatchObject({ error: expect.stringContaining("menor") });
  expect(leerVenta("0")).toMatchObject({ error: expect.stringContaining("mayor que cero") });
  expect(leerVenta("270,000")).toMatchObject({ error: expect.stringContaining("270.000") });
});

test("la fecha del cierre no es futura ni tiene el año mal escrito", async () => {
  expect(errorDeFecha("2026-12-28", "2026-12-28")).toBeUndefined();
  expect(errorDeFecha("2000-01-01", "2026-12-28")).toBeUndefined();
  expect(errorDeFecha("2026-12-29", "2026-12-28")).toContain("futura");
  expect(errorDeFecha("0206-12-28", "2026-12-28")).toContain("año");
  expect(errorDeFecha("", "2026-12-28")).toContain("Elegí");
  const datos = { tipo: "venta" as const, fecha: "1999-12-31", importe: "" };
  expect(await cerrarOferta("la-aurora", { id: OFERTA.id, version: 4 }, datos, id(6))).toMatchObject({ campo: "fecha" });
});

test("si no se puede comprobar la sesión, el reintento conserva la clave", async () => {
  expect(await reservarOferta("la-aurora", { id: OFERTA.id, version: 4 }, id(6))).toMatchObject({
    tipo: "error",
    repetible: true,
  });
});

test("propone otra referencia sin pasarse del largo", () => {
  expect(otraReferencia("la-014")).toBe("la-014-b");
  expect(otraReferencia("la-014-b")).toBe("la-014-c");
  expect(otraReferencia("a".repeat(39))).toBe("");
});

test("traduce cada respuesta de la API", () => {
  expect(respuestaDe(409, { campos: [], version: 5 })).toEqual({ tipo: "conflicto" });
  expect(respuestaDe(409, { campos: ["referencia"] })).toMatchObject({ campo: "referencia" });
  expect(respuestaDe(409, { campos: [] })).toMatchObject({ mensaje: expect.stringContaining("ya se volvió a ofrecer") });
  expect(respuestaDe(422, { campos: ["fecha"] })).toMatchObject({ campo: "fecha" });
  expect(respuestaDe(422, { campos: ["no_se_puede_reservar"] })).toMatchObject({ mensaje: expect.stringContaining("ya no admite") });
  expect(respuestaDe(503)).toMatchObject({ tipo: "error", repetible: true });
  expect(respuestaDe(403)).toMatchObject({ mensaje: "Tu perfil no puede hacer esto." });
});

test("cada pedido va con su clave, su versión y solo lo que admite el contrato", async () => {
  const bien = () => Response.json({});
  const { api, pedidos } = falsa(bien(), bien(), bien(), bien(), bien(), Response.json({ ...OFERTA, referencia: "la-014-b" }));
  const sobre = { id: OFERTA.id, version: 4 };
  const fecha = "2026-12-29T00:00:00-03:00";
  expect(await reservar(api, sobre, "k1")).toEqual({ tipo: "hecho" });
  await liberar(api, sobre, RESERVA.id, "Desistió", "k2");
  await cerrar(api, sobre, { tipo: "venta", fecha }, "k3");
  await cerrar(api, sobre, { tipo: "alquiler", fecha, importe: "1.00" }, "k4");
  await corregirImporte(api, { id: CIERRE.id, version: 2 }, "275000.00", "Escritura", "k5");
  expect(await reofertar(api, sobre, { referencia: "la-014-b", operacion: "venta" }, "k6")).toEqual({
    tipo: "hecho",
    referencia: "la-014-b",
  });
  const base = "https://api.test/api/v1/agencias/agencia";
  expect(pedidos.map((r) => r.url)).toEqual([
    `${base}/ofertas/${OFERTA.id}/reservas`,
    `${base}/ofertas/${OFERTA.id}/reservas/${RESERVA.id}/liberacion`,
    `${base}/ofertas/${OFERTA.id}/cierres`,
    `${base}/ofertas/${OFERTA.id}/cierres`,
    `${base}/cierres/${CIERRE.id}/importes`,
    `${base}/ofertas/${OFERTA.id}/reofertas`,
  ]);
  expect(pedidos.map((r) => r.headers.get("idempotency-key"))).toEqual(["k1", "k2", "k3", "k4", "k5", "k6"]);
  expect(pedidos.map((r) => r.headers.get("x-version-esperada"))).toEqual(["4", "4", "4", "4", "2", "4"]);
  expect(await Promise.all(pedidos.map((r) => r.json()))).toEqual([
    { confirmado: true },
    { motivo: "Desistió" },
    { tipo: "venta", fecha },
    { tipo: "alquiler", fecha },
    { importe_usd: "275000.00", motivo: "Escritura" },
    { referencia: "la-014-b", operacion: "venta" },
  ]);
});

test("el importe solo se pide si mira el encargado", async () => {
  const vendedor = falsa(Response.json(VENDIDA));
  expect(await comercial(vendedor.api, OFERTA, "vendedor")).toEqual({ operaciones: VENDIDA });
  expect(vendedor.pedidos).toHaveLength(1);
  const colaborador = falsa();
  expect(await comercial(colaborador.api, OFERTA, "colaborador")).toEqual({});
  expect(colaborador.pedidos).toHaveLength(0);
  const encargado = falsa(Response.json(VENDIDA), Response.json(IMPORTES));
  expect(await comercial(encargado.api, OFERTA, "encargado")).toEqual({ operaciones: VENDIDA, importes: IMPORTES });
});

test("disponible: el encargado reserva o registra la venta; el vendedor solo reserva", () => {
  const encargado = detalle("encargado");
  expect(encargado).toContain("Registrar la venta");
  expect(encargado).toContain("Todavía no tuvo reservas ni cierres.");
  const vendedor = detalle("vendedor");
  expect(vendedor).toContain("Reservar");
  expect(vendedor).not.toContain("Registrar la venta");
  expect(detalle("encargado", { operacion: "alquiler" })).toContain("Registrar el alquiler");
  expect(detalle("colaborador", {}, {})).not.toMatch(/Reservar|Historial comercial/);
});

test("reservada: se ve quién la reservó y solo el encargado la libera", () => {
  const datos = { operaciones: { ...VACIO, reservas: [RESERVA] } };
  const encargado = detalle("encargado", { disponibilidad: "reservada" }, datos);
  expect(encargado).toContain("Liberar la reserva");
  expect(encargado).toContain("Martín Ojeda");
  expect(encargado).toContain("28/12/2026 11:40");
  const vendedor = detalle("vendedor", { disponibilidad: "reservada" }, datos);
  expect(vendedor).toContain("Está reservada: no la ofrezcas");
  expect(vendedor).not.toContain("Vuelve a estar disponible");
  expect(detalle("encargado", { disponibilidad: "reservada", visibilidad: "oculta" }, datos)).toContain("También está oculta");
});

test("vendida: el encargado ve el importe y sus correcciones; el vendedor no sabe que existe", () => {
  const oferta = { disponibilidad: "vendida" as const };
  const encargado = detalle("encargado", oferta, { operaciones: VENDIDA, importes: IMPORTES });
  expect(encargado).toContain("Corregir importe");
  expect(encargado.indexOf("USD 275.000,00")).toBeLessThan(encargado.indexOf("USD 270.000,00"));
  expect(encargado).toContain("Volver a ofrecer");
  expect(encargado).not.toContain("/editar");
  const pendiente = detalle("encargado", oferta, { operaciones: VENDIDA, importes: { ...IMPORTES, historial: [] } });
  expect(pendiente).toContain("Cargar importe");
  const vendedor = detalle("vendedor", oferta, { operaciones: VENDIDA });
  expect(vendedor).toContain("Vendida");
  expect(vendedor).not.toMatch(/mporte|USD|Volver a ofrecer/);
});

test("cerrada con un borrador sin aprobar: no se ofrece revisarlo", () => {
  const html = detalle("encargado", { disponibilidad: "vendida" }, { operaciones: VENDIDA }, { estado: "borrador" });
  expect(html).not.toContain("/revision");
});

test("la reoferta avisa de dónde viene y qué le falta", () => {
  const html = renderToStaticMarkup(
    <Detalle
      slug="la-aurora"
      perfil="encargado"
      oferta={{
        ...SIN_PUBLICAR,
        visibilidad: "borrador",
        origen_id: id(9),
        resumen: { tipo: "campo", estado: "borrador", titulo: "Campo La Aurora", precio: { modo: "pendiente" } },
      }}
      tipo="campo"
      revision={{ ...REVISION, estado: "borrador" }}
      comercial={{ operaciones: VACIO, origen: { referencia: "la-014", disponibilidad: "vendida" } }}
    />,
  );
  expect(html).toContain("Copiada de LA-014");
  expect(html).toContain("Falta el precio y el permiso");
});

test("una reservada se envía y se aprueba sin dejar de estar reservada", () => {
  expect(sinReserva(["no_disponible", "titulo"], true)).toEqual(["titulo"]);
  expect(sinReserva(["no_disponible"], false)).toEqual(["no_disponible"]);
  const props: Props = {
    slug: "la-aurora",
    perfil: "encargado",
    oferta: { id: OFERTA.id, version: 4, referencia: "la-014", reservada: true },
    revision: {
      id: id(3),
      estado: "en_revision",
      autorizacion: { decision: "autorizada", evidencia: "Folio 17", confirmada_en: "2026-12-27T03:00:00Z" },
    },
    titulo: "Campo La Aurora",
    subtitulo: "Campo La Aurora",
    faltantes: [],
    datos: null,
    historial: null,
  };
  const html = renderToStaticMarkup(<Revision {...props} />);
  expect(html).toContain("Está reservada");
  expect(html).toContain("Se actualizan los datos y sigue reservada");
  expect(html).not.toMatch(/<button[^>]*disabled[^>]*><b>Aprobar y publicar/);
});
