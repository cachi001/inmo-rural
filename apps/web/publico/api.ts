/** La ficha pública (E04_02). Sin sesión: la API decide qué se ve de cada oferta. */
import { crearCliente } from "@inmorural/cliente";

const pedirFicha = (base: string, slug: string, referencia: string, pedir?: typeof fetch) =>
  crearCliente(base).GET("/publico/{slug}/ofertas/{referencia}", {
    cache: "no-store",
    signal: AbortSignal.timeout(8000),
    ...(pedir && { fetch: pedir }),
    params: { path: { slug, referencia } },
  });

type Vista = NonNullable<Awaited<ReturnType<typeof pedirFicha>>["data"]>;
export type Ficha = Extract<Vista, { estado: "disponible" }>;
export type Antecedente = Exclude<Vista, { estado: "disponible" }>;

export type Lectura =
  | { tipo: "ficha"; ficha: Ficha }
  | { tipo: "antecedente"; antecedente: Antecedente }
  | { tipo: "retirada" }
  | { tipo: "no_encontrada" };

/** Borrador, oculta o inexistente: «no encontrada». Una falla de la API no se disfraza de 404. */
export async function leerFicha(base: string, slug: string, referencia: string, pedir?: typeof fetch): Promise<Lectura> {
  const { data, response } = await pedirFicha(base, slug, referencia, pedir);
  if (data) return data.estado === "disponible" ? { tipo: "ficha", ficha: data } : { tipo: "antecedente", antecedente: data };
  if (response.status === 404 || response.status === 400) return { tipo: "no_encontrada" };
  if (response.status === 410) return { tipo: "retirada" };
  throw new Error("La API no respondió la ficha");
}
