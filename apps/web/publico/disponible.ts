/**
 * La ficha pública sin servicio. Una página de Next.js no puede responder 503, así que el proxy pregunta
 * antes a la API: si no puede confirmar la ficha, responde 503 con un aviso neutro, nunca 500 ni un 404
 * que la dé por inexistente. Si la API contesta, la página vuelve a leerla y decide.
 */
const SLUG = /^[a-z0-9]+(-[a-z0-9]+)*$/;

/** Primeros tramos que ya son de otras páginas o de la entrada: ahí no hay fichas. */
export const RESERVADAS: ReadonlySet<string> = new Set([
  "administracion",
  "api",
  "ingresar",
  "lugares",
  "panel",
  "registrar",
  "salud",
]);

export const AVISO_SIN_SERVICIO = "La ficha no está disponible en este momento. Probá de nuevo en unos minutos.";

/** `/<agencia>/<referencia>`, o nada si la dirección no es de una ficha. */
export function fichaDe(ruta: string): { slug: string; referencia: string } | undefined {
  const tramos = ruta.split("/");
  if (tramos.length !== 3 || tramos[0] !== "") return undefined;
  const [, slug = "", ref = ""] = tramos;
  const referencia = ref.toLowerCase();
  if (RESERVADAS.has(slug) || slug.length > 40 || referencia.length > 40) return undefined;
  return SLUG.test(slug) && SLUG.test(referencia) ? { slug, referencia } : undefined;
}

/** Sin servicio: la API respondió 503 o 429, falló con otro 5xx o no respondió a tiempo. */
export async function sinServicio(base: string, slug: string, referencia: string): Promise<boolean> {
  try {
    const respuesta = await fetch(`${base}/api/v1/publico/${slug}/ofertas/${referencia}`, {
      cache: "no-store",
      signal: AbortSignal.timeout(5000),
    });
    await respuesta.body?.cancel();
    return respuesta.status >= 500 || respuesta.status === 429;
  } catch {
    return true;
  }
}

/** El aviso, sin estilos en línea: la política de contenido no los admite. */
export const PAGINA_SIN_SERVICIO = `<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Ficha no disponible</title></head>
<body><main><h1>${AVISO_SIN_SERVICIO}</h1></main></body>
</html>
`;
