/**
 * Política de contenido con un valor único por pedido para los scripts de Next.js.
 * Las rutas privadas suman la dirección de Clerk y la del mapa: se pasa de una a otra sin volver a
 * cargar la página, así que la política tiene que servir para todas. La ficha y el catálogo
 * públicos suman solo la del mapa. Los formularios son propios, así que
 * no se habilitan estilos en línea.
 */
export function politicaDeContenido(nonce: string, { clerk, mapa }: { clerk?: string | undefined; mapa?: string } = {}): string {
  const sumar = (...partes: (string | false | undefined)[]): string => partes.filter(Boolean).join(" ");
  return [
    "default-src 'self'",
    `script-src 'self' 'nonce-${nonce}' 'strict-dynamic'`,
    "style-src 'self'",
    sumar("img-src 'self' data:", clerk && "https://img.clerk.com", mapa),
    "font-src 'self'",
    sumar("connect-src 'self'", clerk && `${clerk} https://*.protect.clerk.com:*`, mapa),
    // El mapa se dibuja en un proceso aparte.
    ...(clerk || mapa ? ["worker-src 'self' blob:"] : []),
    ...(clerk
      ? [
          // Protección contra abusos de Clerk; usa otros puertos además del 443.
          "frame-src https://challenges.cloudflare.com https://*.protect.clerk.com",
        ]
      : []),
    "object-src 'none'",
    "base-uri 'none'",
    "form-action 'self'",
    "frame-ancestors 'none'",
  ].join("; ");
}
