/** Cómo se muestran los canales y sus bajas. Sin red: se prueba solo. */
import type { components } from "@inmorural/cliente";

import type { Miembro } from "../panel/perfiles";

type Esquemas = components["schemas"];
export type Canal = Esquemas["Canal"];
export type Baja = Esquemas["BajaDeCanal"];
export type Canales = Esquemas["Canales"];
export type GuardarCanal = Esquemas["GuardarCanal"];

const ZONA = "America/Argentina/Buenos_Aires";
const DIA = new Intl.DateTimeFormat("en-CA", { timeZone: ZONA });
const FECHA = new Intl.DateTimeFormat("es-AR", { day: "numeric", month: "long", timeZone: ZONA });
const HORA = new Intl.DateTimeFormat("es-AR", { hour: "2-digit", minute: "2-digit", hourCycle: "h23", timeZone: ZONA });

/** «hoy a las 18:30», «ayer a las 09:05» o «el 27 de diciembre a las 18:40». */
export function cuando(fecha: string, ahora: string): string {
  const momento = new Date(fecha);
  const dias = Math.round((Date.parse(DIA.format(momento)) - Date.parse(DIA.format(new Date(ahora)))) / 86_400_000);
  const dia = { "-1": "ayer", "0": "hoy", "1": "mañana" }[String(dias)] ?? `el ${FECHA.format(momento)}`;
  return `${dia} a las ${HORA.format(momento)}`;
}

export function vencimiento({ estado, vence_en }: Pick<Baja, "estado" | "vence_en">, ahora: string): string {
  return `${estado === "vencida" ? "Venció" : "Vence"} ${cuando(vence_en, ahora)}`;
}

/** Por qué no se ofrece. Lo comercial pesa más: una reservada y oculta se lee «Reservada». */
export function motivoDe({
  visibilidad,
  disponibilidad,
}: Pick<Baja, "visibilidad" | "disponibilidad">): { texto: string; tono: "res" | "ven" | "off" } {
  if (disponibilidad === "reservada") return { texto: "Reservada", tono: "res" };
  if (disponibilidad === "vendida") return { texto: "Vendida", tono: "ven" };
  if (disponibilidad === "alquilada") return { texto: "Alquilada", tono: "ven" };
  return visibilidad === "retirada" ? { texto: "Retirada", tono: "off" } : { texto: "No se ve", tono: "off" };
}

/** Quién falta, para decir a quién reemplazar. */
export function faltanEn({ titular, suplente }: Pick<Canal, "titular" | "suplente">): {
  cual: "titular" | "suplente";
  nombre: string;
}[] {
  return (["titular", "suplente"] as const).flatMap((cual) => {
    const persona = cual === "titular" ? titular : suplente;
    return persona.activo ? [] : [{ cual, nombre: persona.nombre }];
  });
}

/** Los dos perfiles que tienen la pantalla y pueden hacerse cargo de un canal. */
export function candidatos(miembros: readonly Miembro[]): Miembro[] {
  return miembros
    .filter((m) => m.estado === "activa" && m.perfil !== "colaborador")
    .sort((a, b) => a.nombre.localeCompare(b.nombre, "es"));
}

/** El lugar libre para un canal nuevo, si queda. */
export function lugarLibre(canales: readonly Canal[]): 1 | 2 | undefined {
  return ([1, 2] as const).find((n) => !canales.some((c) => c.numero === n));
}

export const PLAZOS = [4, 24, 48, 72] as const;
const CON_ALGO = /[A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ]/;

export type ErroresDeCanal = Partial<Record<"nombre" | "titular_id" | "suplente_id", string>>;

export function leerCanal(formulario: FormData): { cuerpo: GuardarCanal; errores: ErroresDeCanal } {
  const de = (campo: string) => String(formulario.get(campo) ?? "").trim();
  const cuerpo: GuardarCanal = {
    nombre: de("nombre"),
    titular_id: de("titular_id"),
    suplente_id: de("suplente_id"),
    plazo_horas: Number(de("plazo_horas")),
  };
  const errores: ErroresDeCanal = {};
  if (!CON_ALGO.test(cuerpo.nombre)) errores.nombre = "Escribí el nombre del canal.";
  if (!cuerpo.titular_id) errores.titular_id = "Elegí un titular.";
  if (!cuerpo.suplente_id) errores.suplente_id = "Elegí un suplente.";
  else if (cuerpo.suplente_id === cuerpo.titular_id) errores.suplente_id = "Elegí a alguien distinto del titular.";
  return { cuerpo, errores };
}

export function errorDeConstancia(constancia: string): string | undefined {
  if (!CON_ALGO.test(constancia)) return "Escribí cómo lo comprobaste.";
  return constancia.length > 500 ? "Usá 500 caracteres como máximo." : undefined;
}
