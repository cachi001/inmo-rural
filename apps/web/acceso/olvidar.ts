import type { components } from "@inmorural/cliente";

export type Acceso = components["schemas"]["Acceso"];

/** Lo que queda en pantalla cuando la contraseña ya no se tiene que ver. */
export const YA_ENTREGADA: Acceso = { tipo: "ya_entregada" };

/**
 * Avisa al dejar la página. Hace falta porque el navegador puede guardarla entera
 * y volver a mostrarla con «Atrás».
 */
export function alDejarLaPagina(olvidar: () => void, ventana: EventTarget = window): () => void {
  ventana.addEventListener("pagehide", olvidar);
  return () => ventana.removeEventListener("pagehide", olvidar);
}
