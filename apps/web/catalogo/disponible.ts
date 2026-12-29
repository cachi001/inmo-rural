/** El catálogo sin servicio: el proxy responde 503 antes de armar la página, igual que con la ficha. */
import { fichaDe } from "../publico/disponible";

/** El aviso de `/<inmobiliaria>`. */
export const CATALOGO_SIN_SERVICIO = "Las propiedades no están disponibles en este momento";

/** `/<inmobiliaria>`, o nada si la dirección es de otra página. Con las mismas reglas que la ficha. */
export function catalogoDe(ruta: string): string | undefined {
  return ruta.split("/").length === 2 ? fichaDe(`${ruta}/x`)?.slug : undefined;
}

/** La API respondió 429 o 5xx, o no respondió a tiempo. */
export async function catalogoSinServicio(base: string, slug: string): Promise<boolean> {
  try {
    const respuesta = await fetch(`${base}/api/v1/publico/${slug}/ofertas?limite=1`, {
      cache: "no-store",
      signal: AbortSignal.timeout(5000),
    });
    await respuesta.body?.cancel();
    return respuesta.status >= 500 || respuesta.status === 429;
  } catch {
    return true;
  }
}
