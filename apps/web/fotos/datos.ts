/** Las fotos de una propiedad en la pantalla. Sirve en el servidor y en el navegador. */
import type { components } from "@inmorural/cliente";

export type Archivo = components["schemas"]["Archivo"];
export type Estado = Archivo["estado"];
export type AccionDePermiso = "autorizar" | "revocar";

export const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** Una respuesta parcial o revocada no permite identificar la subida. */
export function esFotoRecibida(valor: unknown): valor is Archivo {
  if (typeof valor !== "object" || valor === null) return false;
  const { id, tipo, estado, bytes, version, nombre_original: nombre } = valor as Partial<Archivo>;
  return typeof id === "string" && UUID.test(id) && (tipo === "image/jpeg" || tipo === "image/png")
    && (nombre === undefined || (typeof nombre === "string" && nombre.trim().length > 0 && Array.from(nombre).length <= 255))
    && (estado === "pendiente" || estado === "listo" || estado === "autorizado" || estado === "fallido")
    && typeof bytes === "number" && Number.isSafeInteger(bytes) && bytes > 0 && bytes <= LIMITE_DE_BYTES
    && typeof version === "number" && Number.isSafeInteger(version) && version > 0;
}

/** Cuando termina el procesamiento, quien carga aún espera al encargado. */
export const esperaPorFoto = (estado: Estado, encargada: boolean): boolean =>
  estado === "pendiente" || (estado === "listo" && !encargada);

export const ETIQUETAS: Record<Estado, string> = {
  pendiente: "Pendiente",
  listo: "Esperando permiso",
  autorizado: "Autorizada",
  revocado: "Revocada",
  fallido: "No se pudo procesar",
};

/** Qué significa cada estado para quien carga las fotos. */
export const DETALLES: Record<Estado, string> = {
  pendiente: "Se está preparando una copia sin datos de ubicación.",
  listo: "El encargado debe autorizarla antes de que puedas agregarla.",
  autorizado: "Tiene permiso para usarse en la ficha.",
  revocado: "Ya no se muestra en ningún lado.",
  fallido: "Subila de nuevo, en JPEG o PNG.",
};

export const TIPOS_ADMITIDOS = "image/jpeg,image/png";
/** El mismo límite que la API (10 MiB). */
export const LIMITE_DE_BYTES = 10 * 1024 * 1024;

/** Autorizar es solo desde «Lista»; revocar, desde pendiente, lista o autorizada. Lo vuelve a decidir la API. */
export const puedeAutorizar = (a: Pick<Archivo, "estado">): boolean => a.estado === "listo";
export const puedeRevocar = (a: Pick<Archivo, "estado">): boolean =>
  a.estado === "pendiente" || a.estado === "listo" || a.estado === "autorizado";

export type Respuesta =
  | { tipo: "hecho"; version?: number }
  | { tipo: "error"; mensaje: string; repetible?: boolean };

export const SIN_CONFIRMAR: Respuesta = {
  tipo: "error",
  mensaje: "No pudimos confirmar el cambio. Reintentá: no se va a repetir.",
  repetible: true,
};

/** Del error de la API a algo que se pueda leer. Nunca lleva datos de la foto. */
export function mensajeDe(estado: number, campos: readonly string[] = []): Respuesta {
  if (estado === 409) return { tipo: "error", mensaje: "Otra persona cambió esta propiedad o esta foto. Recargá para ver lo último." };
  if (estado === 422 && campos.includes("fotos")) {
    return { tipo: "error", mensaje: "Alguna foto ya no está autorizada o es de otra propiedad. Recargá y volvé a elegir." };
  }
  if (estado === 422) return { tipo: "error", mensaje: "Esta revisión ya no se puede cambiar." };
  if (estado === 403) return { tipo: "error", mensaje: "No tenés permiso para esta acción." };
  if (estado === 404) return { tipo: "error", mensaje: "No encontramos la foto o la propiedad." };
  if (estado === 413) return { tipo: "error", mensaje: "La foto pesa más de 10 MB. Exportala más liviana." };
  if (estado === 415) return { tipo: "error", mensaje: "Solo se aceptan fotos JPEG o PNG." };
  if (estado === 400) return { tipo: "error", mensaje: "Revisá lo que escribiste." };
  return SIN_CONFIRMAR;
}
