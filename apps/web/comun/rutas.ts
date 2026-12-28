/** Rutas que usan Clerk. El resto es público y conserva la política de contenido estricta. */
const PRIVADAS = /^\/(ingresar|panel|administracion)(\/|$)/;

export function esPrivada(ruta: string): boolean {
  return PRIVADAS.test(ruta);
}
