/**
 * Clave publicable de Clerk, leída al atender el pedido y no al compilar.
 * El acceso por nombre evita que Next.js la fije en el paquete.
 */
export function clavePublicable(entorno: NodeJS.ProcessEnv = process.env): string {
  const clave = entorno["CLERK_PUBLISHABLE_KEY"] ?? entorno["NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY"];
  if (!clave) throw new Error("Falta CLERK_PUBLISHABLE_KEY");
  return clave;
}

/** Dirección de la instancia, que viene codificada dentro de la clave publicable. */
export function origenDeClerk(clave: string): string {
  const dominio = Buffer.from(clave.replace(/^pk_(test|live)_/, ""), "base64")
    .toString("utf8")
    .replace(/\$$/, "");
  if (!/^[a-z0-9-]+(\.[a-z0-9-]+)+$/i.test(dominio)) {
    throw new Error("CLERK_PUBLISHABLE_KEY no tiene la forma esperada");
  }
  return `https://${dominio}`;
}
