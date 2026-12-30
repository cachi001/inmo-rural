/** El menú de compartir del teléfono (M4): se le pasa solo el texto, sin destinatario ni canal. */

/** Cuánto vale una comprobación para «Compartir ahora», si el menú no se abrió a la primera. */
export const VALE_MS = 60_000;

export type Comprobada = { id: string; texto: string; hasta: number };

export type Resultado = "compartida" | "cerrado" | "falta_toque" | "fallo";

export const puedeCompartir = (): boolean => typeof navigator !== "undefined" && typeof navigator.share === "function";

export async function abrirMenu(texto: string): Promise<Resultado> {
  try {
    await navigator.share({ text: texto });
    return "compartida";
  } catch (error) {
    const nombre = error instanceof Error ? error.name : "";
    // La persona cerró el menú: no es una falla.
    if (nombre === "AbortError") return "cerrado";
    // El navegador no lo abre si el toque quedó lejos, por la espera de la comprobación.
    if (nombre === "NotAllowedError") return "falta_toque";
    return "fallo";
  }
}

/** Nunca vale más que la preparación. */
export function comprobada(id: string, texto: string, venceEn: string, ahora: number): Comprobada {
  return { id, texto, hasta: Math.min(ahora + VALE_MS, Date.parse(venceEn)) };
}

export const sigueValiendo = (c: Comprobada | undefined, id: string, ahora: number): c is Comprobada =>
  c !== undefined && c.id === id && ahora < c.hasta;
