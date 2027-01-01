/** El menú de compartir del teléfono (M4): se le pasa solo el texto, sin destinatario ni canal. */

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
