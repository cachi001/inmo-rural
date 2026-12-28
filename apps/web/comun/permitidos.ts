/** Únicos datos que pueden salir en registros y trazas. La misma lista está en `inmorural_comun`. */
const PERMITIDOS: ReadonlyMap<string, RegExp> = new Map([
  // La plantilla, por ejemplo /ofertas/[referencia]. Nunca la dirección pedida.
  ["http.route", /^\/[\w\-/{}[\]().]{0,199}$/],
  ["http.request.method", /^[A-Z]{3,7}$/],
  ["http.response.status_code", /^[1-5]\d\d$/],
  ["error.type", /^[A-Za-z_][\w.]{0,79}$/],
  ["biblioteca", /^[A-Za-z_][\w.]{0,79}$/],
]);

export type Datos = Record<string, string | number>;

/** Se queda con los datos de la lista que además tienen la forma esperada. */
export function permitidos(datos: Record<string, unknown>): Datos {
  const limpios: Datos = {};
  for (const [clave, valor] of Object.entries(datos)) {
    if (typeof valor !== "string" && typeof valor !== "number") continue;
    if (PERMITIDOS.get(clave)?.test(String(valor))) limpios[clave] = valor;
  }
  return limpios;
}

/** La clase del error, nunca su texto. */
export function tipoDeError(error: unknown): string {
  return error instanceof Error ? error.name : "Desconocido";
}
