/** Lo que muestra la revisión, a partir de lo que responde la API. Sirve en el servidor y en el navegador. */
import type { components } from "@inmorural/cliente";

import { diaYHora } from "../comun/fechas";

type Esquemas = components["schemas"];
export type Evento = Esquemas["EventoEditorial"];
export type Permiso = Esquemas["PermisoDifusion"];
export type Accion = Esquemas["DecidirRevision"]["accion"];

export type Tono = "ok" | "no" | "rev" | "off";
export type Fila = { texto: string; tono: Tono; estado: string };

/** Se resuelve en «Ubicación» y no en «Datos», y solo la confirma el encargado. */
export const FRACCION = "fraccion_confirmada";

/** Los faltantes que la API puede nombrar, agrupados como los ve la persona. */
const GRUPOS: { texto: string; dicho: string; codigos: readonly string[]; listo: string; siempre?: true }[] = [
  { texto: "Superficie", dicho: "la superficie", codigos: ["ofrecida_m2", "cubierta_m2"], listo: "Lista", siempre: true },
  {
    texto: "Precio",
    dicho: "el precio",
    codigos: ["precio_pendiente", "base_no_admitida", "total_fuera_rango"],
    listo: "Listo",
    siempre: true,
  },
  { texto: "Nombre", dicho: "el nombre", codigos: ["titulo"], listo: "Listo", siempre: true },
  { texto: "Paraje o zona", dicho: "el paraje", codigos: ["zona"], listo: "Listo", siempre: true },
  { texto: "Fracción confirmada", dicho: "la confirmación de la fracción", codigos: [FRACCION], listo: "Lista" },
  { texto: "Datos por resolver", dicho: "los datos por resolver", codigos: ["pendientes_sin_resolver"], listo: "Listos" },
  { texto: "Tipo de propiedad", dicho: "un tipo que se publique en el piloto", codigos: ["tipo_fuera_piloto"], listo: "Listo" },
  { texto: "Ubicación", dicho: "el permiso de la ubicación exacta", codigos: ["permiso_precision"], listo: "Lista" },
  { texto: "Disponible", dicho: "que esté disponible", codigos: ["no_disponible"], listo: "Sí" },
];

const ESTADO_DE: Record<string, string> = {
  precio_pendiente: "Pendiente",
  base_no_admitida: "Por hectárea",
  total_fuera_rango: "Fuera de rango",
  tipo_fuera_piloto: "No admitido",
  no_disponible: "No",
  permiso_precision: "Sin permiso vigente",
};

/** Una reservada también se corrige y se aprueba: sigue reservada, así que no le falta estar disponible (C-12). */
export const sinReserva = (faltantes: readonly string[], reservada: boolean): string[] =>
  faltantes.filter((f) => !(reservada && f === "no_disponible"));

/** La lista «Antes de publicar». Sin faltantes (la regla no respondió) no hay lista. */
export function antesDePublicar(
  faltantes: readonly string[],
  permiso: Permiso | undefined,
  /** Si se marcó una zona. Sin decirlo, no se muestra. */
  zona?: boolean,
  /** Un lote muestra siempre su fracción. */
  lote = false,
): Fila[] {
  const filas = GRUPOS.flatMap(({ texto, codigos, listo, siempre }): Fila[] => {
    const falta = codigos.find((c) => faltantes.includes(c));
    if (!falta) return siempre || (lote && codigos.includes(FRACCION)) ? [{ texto, tono: "ok", estado: listo }] : [];
    return [{ texto, tono: "no", estado: ESTADO_DE[falta] ?? "Falta" }];
  });
  const otros = faltantes.filter((f) => !GRUPOS.some((g) => g.codigos.includes(f)));
  if (otros.length > 0) filas.push({ texto: "Otros datos", tono: "no", estado: "Falta" });
  if (zona) filas.push({ texto: "Zona en el mapa", tono: "ok", estado: "Lista" });
  else if (zona === false) filas.push({ texto: "Zona en el mapa (opcional)", tono: "off", estado: "Sin marcar" });
  filas.push(filaDePermiso(permiso));
  return filas;
}

export function filaDePermiso(permiso: Permiso | undefined): Fila {
  if (permiso?.decision === "autorizada") return { texto: "Permiso del propietario", tono: "ok", estado: "Dado" };
  if (permiso?.decision === "bloqueada") return { texto: "Permiso del propietario", tono: "no", estado: "No autoriza" };
  return { texto: "Permiso del propietario", tono: "no", estado: "Falta" };
}

/** «la superficie y el precio»: qué completar, en palabras. */
export function queCompletar(faltantes: readonly string[]): string {
  const partes = GRUPOS.filter((g) => g.codigos.some((c) => faltantes.includes(c))).map((g) => g.dicho);
  if (partes.length === 0) return "los datos que faltan";
  return partes.length === 1 ? (partes[0] ?? "") : `${partes.slice(0, -1).join(", ")} y ${partes.at(-1)}`;
}

const HECHO: Record<Evento["accion"], string> = {
  enviar: "Enviada a revisión",
  publicar: "Aprobada",
  rechazar: "Devuelta",
  ocultar: "Ocultada",
  proteger_ubicacion: "Ubicación protegida",
  mostrar: "Mostrada de nuevo",
  retirar: "Retirada",
};

export type Linea = { clave: string; hecho: string; quien: string; cuando: string; motivo?: string };

/** Cada evento del historial con el nombre de quien lo hizo, si se conoce. */
export function lineas(eventos: readonly Evento[], nombres: ReadonlyMap<string, string>): Linea[] {
  return eventos.map((e) => ({
    clave: `${e.version_resultado}`,
    hecho: HECHO[e.accion],
    quien: quienEs(e.actor_id, nombres),
    cuando: diaYHora(e.fecha),
    ...(e.motivo && { motivo: e.motivo }),
  }));
}

export const quienEs = (id: string, nombres: ReadonlyMap<string, string>): string =>
  nombres.get(id) ?? "Alguien del equipo";

/** El resultado de una acción, sin datos de la respuesta. */
export type Respuesta =
  | { tipo: "hecho" }
  | { tipo: "conflicto" }
  | { tipo: "sin_servicio" }
  | { tipo: "error"; mensaje: string; repetible?: true };

const MOTIVOS_422: Record<string, string> = {
  permiso_difusion: "Falta el permiso del propietario. El encargado debe registrarlo en el borrador.",
  difusion_resuelta_o_solicitada: "Ya se pidió o registró el permiso. Actualizá la ficha.",
  fotos: "Cambiaron los permisos de las fotos. Revisá la selección.",
  difusion_bloqueada: "El propietario no autorizó. Eso no se cambia en esta revisión: tomá el borrador para empezar otra.",
  revision_no_editable: "Esta revisión ya no es un borrador. Volvé a cargar la página.",
  revision_no_enviada: "Esta revisión no está enviada. Volvé a cargar la página.",
  oferta_cerrada: "La propiedad está vendida, alquilada o retirada: ya no se publica.",
  permiso_precision: "La ubicación es exacta y su permiso venció o se dio de baja. Poné una aproximada.",
  ubicacion_protegida: "La ubicación está protegida: primero aprobá una aproximada y mostrala.",
  confirmada_en: "La fecha del permiso no puede ser futura.",
};

/** El mensaje para la persona según lo que respondió la API. */
export function respuestaDe(estado: number, campos: readonly string[] = []): Respuesta {
  if (estado >= 200 && estado < 300) return { tipo: "hecho" };
  if (estado === 409) return { tipo: "conflicto" };
  // 503 es la regla RN08 sin responder; otro 5xx (502, 504) no asegura que no se haya hecho.
  if (estado === 503) return { tipo: "sin_servicio" };
  if (estado >= 500) {
    return { tipo: "error", mensaje: "No pudimos confirmar el cambio. Reintentá: no se va a repetir.", repetible: true };
  }
  if (estado === 400) return { tipo: "error", mensaje: "Hay un dato vacío o inválido. Revisalo." };
  if (estado === 401) {
    return { tipo: "error", mensaje: "Tu sesión venció. Volvé a ingresar en otra pestaña y reintentá.", repetible: true };
  }
  if (estado === 403) return { tipo: "error", mensaje: "Tu perfil no puede hacer esto." };
  if (estado === 404) return { tipo: "error", mensaje: "No tenés acceso a esta propiedad." };
  if (estado === 429) {
    return { tipo: "error", mensaje: "Demasiados pedidos seguidos. Probá en un momento.", repetible: true };
  }
  if (estado === 422) {
    const conocido = campos.map((c) => MOTIVOS_422[c]).find(Boolean);
    if (conocido) return { tipo: "error", mensaje: conocido };
    if (campos.length > 0) return { tipo: "error", mensaje: `Faltan datos: completá ${queCompletar(campos)}.` };
    return { tipo: "error", mensaje: "La propiedad no admite este cambio." };
  }
  return { tipo: "error", mensaje: "No pudimos confirmar el cambio. Reintentá: no se va a repetir.", repetible: true };
}

const ARGENTINA = "-03:00";

/** El permiso se confirma en un día: se guarda su comienzo en hora argentina, que nunca es futuro. */
export function momentoDelDia(fecha: string): string | undefined {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(fecha)) return undefined;
  const momento = `${fecha}T00:00:00${ARGENTINA}`;
  return Number.isNaN(Date.parse(momento)) ? undefined : momento;
}

/** Hoy, en Argentina, como lo pide un campo de fecha. */
export function hoy(ahora: Date = new Date()): string {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/Argentina/Buenos_Aires" }).format(ahora);
}
