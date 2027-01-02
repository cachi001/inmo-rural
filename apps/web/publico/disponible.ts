/**
 * La ficha pública sin servicio. Una página de Next.js no puede responder 503, así que el proxy pregunta
 * antes a la API: si no puede confirmar la ficha, responde 503 con un aviso neutro, nunca 500 ni un 404
 * que la dé por inexistente. Si la API contesta, la página vuelve a leerla y decide.
 */
import { NOMBRE_DE_MARCA } from "../comun/marca";

const SLUG = /^[a-z0-9]+(-[a-z0-9]+)*$/;

/** Primeros tramos que ya son de otras páginas o de la entrada: ahí no hay fichas. La API no los
 * admite como identificador de una inmobiliaria (`plataforma/esquemas.py`). */
export const RESERVADAS: ReadonlySet<string> = new Set([
  "administracion",
  "api",
  "ingresar",
  "lugares",
  "nosotros",
  "panel",
  "propiedades",
  "registrar",
  "salud",
  "sumar",
]);

export const AVISO_SIN_SERVICIO = "La ficha no está disponible en este momento";

/** `/<agencia>/<referencia>` y sus páginas `/qr` y `/recorrido`, o nada si no es de una ficha. */
export function fichaDe(ruta: string): { slug: string; referencia: string } | undefined {
  const tramos = ruta.split("/");
  const propia = tramos.length === 4 && (tramos[3] === "qr" || tramos[3] === "recorrido");
  if ((tramos.length !== 3 && !propia) || tramos[0] !== "") return undefined;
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
    // Leerla entera libera la conexión. Descartarla la deja tomada hasta que la API la cierra, a los
    // 5 segundos, y el pedido siguiente espera ahí.
    await respuesta.arrayBuffer();
    return respuesta.status >= 500 || respuesta.status === 429;
  } catch {
    return true;
  }
}

/** Los colores y medidas son los de `design-system/tokens.css`: esta página no puede pedir su hoja de estilos. */
const ESTILOS = `*{box-sizing:border-box;margin:0}
body{color:#181818;font:400 15px/1.5 Figtree,system-ui,sans-serif}
header{display:flex;align-items:center;height:68px;padding:0 clamp(16px,3vw,40px);border-bottom:1px solid #d9ded8;font-weight:700}
main{display:grid;place-content:center;grid-template-columns:minmax(0,440px);min-height:calc(100dvh - 68px);padding:24px 16px;background:#f4f9fa}
section{padding:30px 24px;border:1px solid #d9ded8;border-radius:14px;background:#fff;box-shadow:0 10px 30px rgb(0 0 0/.09);text-align:center}
h1{margin:14px 0 4px;font-size:21px;line-height:1.2;letter-spacing:-.02em}
p{color:#56605a;margin:16px auto 22px}
a{display:inline-flex;align-items:center;min-height:44px;padding:0 22px;border-radius:9px;background:#14763b;color:#fff;text-decoration:none;font-weight:650}
a:focus-visible{outline:3px solid #126136;outline-offset:4px}`;

/** El aviso. Lleva sus estilos adentro, autorizados por `nonce`: la política no admite otros en línea. */
export const paginaSinServicio = (nonce: string, titulo = "Ficha no disponible", aviso = AVISO_SIN_SERVICIO): string => `<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>${titulo}</title><style nonce="${nonce}">${ESTILOS}</style></head>
<body><header>${NOMBRE_DE_MARCA}</header><main><section><h1>${aviso}</h1><p>Se conserva la dirección. Probá de nuevo en unos instantes.</p><a href="">Reintentar</a></section></main></body>
</html>
`;
