/**
 * Política de contenido con un valor único por pedido para los scripts de Next.js.
 * Las rutas privadas suman la dirección de Clerk. Los formularios son propios, así que
 * no se habilitan estilos en línea.
 */
export function politicaDeContenido(nonce: string, clerk?: string): string {
  const conClerk = (base: string, extra: string): string => (clerk ? `${base} ${extra}` : base);
  return [
    "default-src 'self'",
    `script-src 'self' 'nonce-${nonce}' 'strict-dynamic'`,
    "style-src 'self'",
    conClerk("img-src 'self' data:", "https://img.clerk.com"),
    "font-src 'self'",
    conClerk("connect-src 'self'", `${clerk} https://*.protect.clerk.com:*`),
    ...(clerk
      ? [
          "worker-src 'self' blob:",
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
