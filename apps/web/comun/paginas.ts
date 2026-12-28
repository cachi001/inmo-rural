import type { Resultado } from "./resultado";

/** Freno por si la API devolviera siempre otra página. */
const MAXIMO = 50;

type Pedir<T> = (cursor: { cursor?: string }) => Promise<Resultado<{ items: T[]; siguiente?: string }>>;

/** Junta todas las páginas de una lista. Si una falla, falla la lista: no se muestra incompleta. */
export async function leerTodo<T>(pedir: Pedir<T>): Promise<Resultado<T[]>> {
  const items: T[] = [];
  let cursor: string | undefined;
  for (let pagina = 0; pagina < MAXIMO; pagina += 1) {
    const resultado = await pedir(cursor ? { cursor } : {});
    if (!resultado.bien) return resultado;
    items.push(...resultado.datos.items);
    cursor = resultado.datos.siguiente;
    if (!cursor) return { bien: true, datos: items };
  }
  return { bien: false, fallo: { estado: 503, campos: [] } };
}

/** La primera página, y si quedaron más. Para lo que puede agregar cualquiera, sin sesión. */
export async function leerPrimeras<T>(
  pedir: Pedir<T>,
): Promise<Resultado<{ items: T[]; hayMas: boolean }>> {
  const resultado = await pedir({});
  if (!resultado.bien) return resultado;
  const { items, siguiente } = resultado.datos;
  return { bien: true, datos: { items, hayMas: siguiente !== undefined } };
}

/** Recorre las páginas hasta encontrarlo. Sin datos si no está. */
export async function buscarEnPaginas<T>(
  pedir: Pedir<T>,
  es: (item: T) => boolean,
): Promise<Resultado<T | undefined>> {
  let cursor: string | undefined;
  do {
    const resultado = await pedir(cursor ? { cursor } : {});
    if (!resultado.bien) return resultado;
    const hallado = resultado.datos.items.find(es);
    if (hallado) return { bien: true, datos: hallado };
    // Una página repetida no puede dejar la búsqueda girando.
    if (resultado.datos.siguiente === cursor) break;
    cursor = resultado.datos.siguiente;
  } while (cursor);
  return { bien: true, datos: undefined };
}
