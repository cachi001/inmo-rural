/** Qué ve la persona según lo que respondió la API al preparar o copiar. Sin red: se prueba solo. */

export type Preparada = { id: string; version: number; texto: string; url: string; vence_en: string };

export type AlPreparar =
  | { tipo: "preparada"; preparacion: Preparada }
  | { tipo: "cambio" }
  | { tipo: "error"; mensaje: string; repetible?: true };

export type AlCopiar =
  | { tipo: "copiar"; texto: string; version: number }
  | { tipo: "cambio" }
  | { tipo: "error"; mensaje: string; repetible?: true };

export const CAMBIO = "La propiedad cambió: prepará la respuesta de nuevo.";
/** No se sabe si se hizo: «Reintentar» repite la misma clave. */
export const SIN_CONFIRMAR = { tipo: "error", mensaje: "No pudimos confirmarlo. Reintentá.", repetible: true } as const;

/** Lo común a los dos pedidos; 409 y 2xx los resuelve cada uno. */
function falla(estado: number): { tipo: "error"; mensaje: string; repetible?: true } {
  if (estado === 400) return { tipo: "error", mensaje: "El pedido no es válido. Volvé a cargar la página." };
  if (estado === 401) {
    return { tipo: "error", mensaje: "Tu sesión venció. Volvé a ingresar en otra pestaña y reintentá.", repetible: true };
  }
  if (estado === 403) return { tipo: "error", mensaje: "Tu perfil no puede preparar respuestas." };
  if (estado === 404) return { tipo: "error", mensaje: "No encontramos esa propiedad o esa respuesta." };
  if (estado === 422) return { tipo: "error", mensaje: "Esta propiedad no está publicada y disponible." };
  if (estado === 429) return { tipo: "error", mensaje: "Demasiados pedidos seguidos. Probá en un momento.", repetible: true };
  return SIN_CONFIRMAR;
}

export function alPreparar(estado: number, cuerpo: Preparada | undefined): AlPreparar {
  if (estado === 201 && cuerpo) return { tipo: "preparada", preparacion: cuerpo };
  // La versión comercial cambió desde que se cargó la página.
  if (estado === 409) return { tipo: "cambio" };
  return falla(estado);
}

/** Recién con 200 y texto se copia; un 409 es que la oferta cambió y no se copia nada. */
export function alCopiar(estado: number, cuerpo: { texto?: string; version: number } | undefined): AlCopiar {
  if (estado === 200 && cuerpo?.texto) return { tipo: "copiar", texto: cuerpo.texto, version: cuerpo.version };
  if (estado === 409) return { tipo: "cambio" };
  return falla(estado);
}

/** El saludo lo pone el navegador: la API no lo recibe ni lo guarda. */
export const conSaludo = (texto: string): string => `Hola.\n${texto}`;

/** «Vigente hasta las 15:40», en hora argentina. */
export function vigenteHasta(venceEn: string): string {
  const hora = new Intl.DateTimeFormat("es-AR", {
    hour: "2-digit",
    minute: "2-digit",
    hour12: false,
    timeZone: "America/Argentina/Buenos_Aires",
  }).format(new Date(venceEn));
  return `Vigente hasta las ${hora}`;
}
