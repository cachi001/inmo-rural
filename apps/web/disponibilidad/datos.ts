/** Lo que muestran reservas, cierres y reofertas. Sirve en el servidor y en el navegador. */
import type { components } from "@inmorural/cliente";

import type { Oferta } from "../cartera/ficha";
import { leerImporte, mostrarImporte, sugerencia } from "../cartera/lectura";
import type { Acceso } from "../ingreso/consultarSesion";
import { quienEs, respuestaDe as respuestaComun } from "../revision/datos";

type Esquemas = components["schemas"];
export type Operaciones = Esquemas["Historial"];
export type Reserva = Esquemas["Reserva"];
export type Cierre = Esquemas["Cierre"];
export type Importes = Esquemas["DetallePrivado"];
export type Operacion = Esquemas["Operacion"];
type Perfil = Acceso["perfil"];

const ZONA = "America/Argentina/Buenos_Aires";
const FECHA = new Intl.DateTimeFormat("es-AR", { day: "2-digit", month: "2-digit", year: "numeric", timeZone: ZONA });
const HORA = new Intl.DateTimeFormat("es-AR", { hour: "2-digit", minute: "2-digit", hourCycle: "h23", timeZone: ZONA });

/** «29/12/2026»: un cierre se consulta años después, así que lleva el año. */
export const fecha = (momento: string): string => FECHA.format(new Date(momento));
/** «28/12/2026 11:40» */
export const fechaYHora = (momento: string): string => `${fecha(momento)} ${HORA.format(new Date(momento))}`;

export type Accion = "reservar" | "liberar" | "cerrar" | "reofertar";

/** Qué puede hacer cada perfil según el estado. La API lo vuelve a comprobar. */
export function accionesDe(perfil: Perfil, oferta: Pick<Oferta, "visibilidad" | "disponibilidad">): Accion[] {
  const encargado = perfil === "encargado";
  const { visibilidad, disponibilidad } = oferta;
  if (visibilidad === "retirada" || estaCerrada(oferta)) return encargado ? ["reofertar"] : [];
  if (disponibilidad === "reservada") return encargado ? ["cerrar", "liberar"] : [];
  if (visibilidad !== "publicada") return [];
  if (encargado) return ["reservar", "cerrar"];
  return perfil === "vendedor" ? ["reservar"] : [];
}

export const estaCerrada = ({ disponibilidad }: Pick<Oferta, "disponibilidad">): boolean =>
  disponibilidad === "vendida" || disponibilidad === "alquilada";

export type Linea = { clave: string; hecho: string; quien?: string; cuando: string };

/** Lo más nuevo primero. Quién liberó no lo informa la API. */
export function lineas(operaciones: Operaciones, nombres: ReadonlyMap<string, string>): Linea[] {
  const { cierre, reservas } = operaciones;
  const lista: Linea[] = [];
  if (cierre) {
    lista.push({
      clave: cierre.id,
      hecho: cierre.tipo === "venta" ? "Vendida" : "Alquilada",
      quien: quienEs(cierre.actor_id, nombres),
      cuando: fecha(cierre.fecha),
    });
  }
  for (const r of reservas) {
    if (r.estado === "liberada" && r.final_en) {
      lista.push({ clave: `${r.id}-fin`, hecho: "Reserva liberada", cuando: fechaYHora(r.final_en) });
    }
    lista.push({
      clave: r.id,
      hecho: "Reservada",
      quien: quienEs(r.responsable_id, nombres),
      cuando: fechaYHora(r.creado_en),
    });
  }
  return lista;
}

/** Un cierre no se deshace: una fecha anterior es un año mal escrito. La API pone el mismo límite. */
export const PRIMERA_FECHA = "2000-01-01";

/** Qué corregir en la fecha de un cierre, si hay algo. Las fechas van como «2026-12-29». */
export function errorDeFecha(dia: string, hoy: string): string | undefined {
  if (!dia) return "Elegí la fecha.";
  if (dia > hoy) return "La fecha no puede ser futura.";
  return dia < PRIMERA_FECHA ? "Revisá el año: no puede ser anterior a 2000." : undefined;
}

/** «USD 270.000,00» */
export const enDolares = (importe: string): string => `USD ${mostrarImporte(importe, true)}`;

/** El importe como lo pide la API, o qué corregir. Vacío es «todavía no se sabe». */
export function leerVenta(texto: string): { importe?: string } | { error: string } {
  if (!texto.trim()) return {};
  const importe = leerImporte(texto);
  if (importe) {
    return importe.length > 12 ? { error: "Tiene que ser menor que 1.000 millones." } : { importe };
  }
  if (/^[\s0.,]+$/.test(texto)) return { error: "Tiene que ser mayor que cero. Si no lo sabés, dejalo vacío." };
  return { error: `No se entiende. Escribilo así: ${sugerencia(texto)}.` };
}

/** Una referencia para proponer: «la-014» pasa a «la-014-b», y esa a «la-014-c». */
export function otraReferencia(referencia: string): string {
  const [, base = referencia, letra] = /^(.*)-([b-y])$/.exec(referencia) ?? [];
  const nueva = `${base}-${letra ? String.fromCharCode(letra.charCodeAt(0) + 1) : "b"}`;
  return nueva.length <= 40 ? nueva : "";
}

export type Campo = "fecha" | "importe" | "motivo" | "referencia";
export type Respuesta =
  | { tipo: "hecho"; referencia?: string }
  | { tipo: "conflicto" }
  | {
      tipo: "error";
      titulo?: string;
      mensaje: string;
      campo?: Campo;
      repetible?: true;
      /** Repetirlo no cambia nada: hay que hacer otra cosa antes. */
      definitivo?: true;
    };

const NO_ADMITE = "La propiedad ya no admite este cambio. Volvé a cargar la página.";
const POR_CODIGO: Record<string, { mensaje: string; campo?: Campo }> = {
  no_se_puede_reservar: { mensaje: NO_ADMITE },
  reserva_terminada: { mensaje: NO_ADMITE },
  no_se_puede_cerrar: { mensaje: NO_ADMITE },
  oferta_abierta: { mensaje: NO_ADMITE },
  tipo: { mensaje: NO_ADMITE },
  solo_ventas: { mensaje: "Un alquiler no lleva importe de venta." },
  fecha: { mensaje: "Revisá la fecha: no puede ser futura ni anterior al año 2000.", campo: "fecha" },
};

export type Fallo = { campos: readonly string[]; version?: number };

/** El mensaje para la persona según lo que respondió la API. */
export function respuestaDe(estado: number, { campos, version }: Fallo = { campos: [] }): Respuesta {
  if (estado === 409 && campos.includes("referencia")) {
    return { tipo: "error", mensaje: "Ya existe una propiedad con esa referencia.", campo: "referencia" };
  }
  // Sin versión, lo que choca no es esta oferta sino la que ya está abierta para el mismo inmueble.
  if (estado === 409 && version === undefined) {
    return { tipo: "error", mensaje: "Esta propiedad ya se volvió a ofrecer. Buscala en Propiedades." };
  }
  if (estado === 422) {
    const conocido = campos.map((c) => POR_CODIGO[c]).find(Boolean);
    return { tipo: "error", ...(conocido ?? { mensaje: NO_ADMITE }) };
  }
  const comun = respuestaComun(estado, campos);
  if (comun.tipo !== "sin_servicio") return comun;
  return { tipo: "error", mensaje: "El servicio no respondió. Reintentá: no se va a repetir.", repetible: true };
}
