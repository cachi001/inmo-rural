import type { components } from "@inmorural/cliente";

import { type Datos, unirNombre } from "../comun/validar";

type Esquemas = components["schemas"];

const texto = (datos: Datos, campo: string): string => datos[campo] ?? "";

/** Un dato opcional vacío no se manda: el contrato no admite textos vacíos. */
function opcional<C extends string>(datos: Datos, campo: C): Partial<Record<C, string>> {
  const valor = texto(datos, campo);
  return valor ? ({ [campo]: valor } as Record<C, string>) : {};
}

function inmobiliaria(datos: Datos) {
  return {
    nombre: texto(datos, "nombre"),
    provincia_id: texto(datos, "provincia_id"),
    localidad_id: texto(datos, "localidad_id"),
    whatsapp: texto(datos, "whatsapp"),
    correo: texto(datos, "correo"),
    ...opcional(datos, "matricula"),
  };
}

const encargado = (datos: Datos) => ({
  nombre: unirNombre(datos),
  correo: texto(datos, "encargado.correo"),
});

export function armarSolicitud(datos: Datos): Esquemas["SolicitarAlta"] {
  return { ...inmobiliaria(datos), slug: texto(datos, "slug"), encargado: encargado(datos) };
}

/** Falta el identificador, que se propone al enviar. */
export function armarAlta(datos: Datos): Omit<Esquemas["AltaAgencia"], "id"> {
  return { ...armarSolicitud(datos), ...opcional(datos, "direccion") };
}

export function armarCambio(datos: Datos): Esquemas["CambiarAgencia"] {
  return {
    ...inmobiliaria(datos),
    ...opcional(datos, "direccion"),
    zona_horaria: texto(datos, "zona_horaria"),
  };
}

export function armarMiembro(datos: Datos, perfil: Esquemas["Perfil"]): Esquemas["SumarMiembro"] {
  return { ...encargado(datos), perfil };
}
