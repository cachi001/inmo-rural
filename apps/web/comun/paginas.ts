import type { Resultado } from "./resultado";

/** Freno por si la API devolviera siempre otra página. */
const MAXIMO = 50;

/** Junta todas las páginas de una lista. Si una falla, falla la lista: no se muestra incompleta. */
export async function leerTodo<T>(
  pedir: (cursor: { cursor?: string }) => Promise<Resultado<{ items: T[]; siguiente?: string }>>,
): Promise<Resultado<T[]>> {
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
