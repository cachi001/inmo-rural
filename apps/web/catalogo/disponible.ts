/** El catálogo sin servicio: el proxy responde 503 antes de armar la página, igual que con la ficha. */
import { fichaDe } from "../publico/disponible";

/** El aviso de `/<inmobiliaria>`. */
export const CATALOGO_SIN_SERVICIO = "Las propiedades no están disponibles en este momento";

/** El catálogo de todas las inmobiliarias. */
export const RUTA_GENERAL = "/propiedades";

/** `/<inmobiliaria>`, o nada si la dirección es de otra página. Con las mismas reglas que la ficha. */
export function catalogoDe(ruta: string): string | undefined {
  return ruta.split("/").length === 2 ? fichaDe(`${ruta}/x`)?.slug : undefined;
}

/** La API respondió 429 o 5xx, o no respondió a tiempo. Sin `slug`, el de todas. */
export async function catalogoSinServicio(base: string, slug?: string): Promise<boolean> {
  const de = slug === undefined ? "" : `/${slug}`;
  try {
    const respuesta = await fetch(`${base}/api/v1/publico${de}/ofertas?limite=1`, {
      cache: "no-store",
      signal: AbortSignal.timeout(5000),
    });
    // Leerla entera libera la conexión. Descartarla la deja tomada hasta que la API la cierra, a los
    // 5 segundos, y el pedido siguiente espera ahí.
    await respuesta.arrayBuffer();
    return respuesta.status >= 500 || respuesta.status === 429;
  } catch {
    return true;
  }
}
