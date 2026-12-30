/** El recorrido 3D y sus lotes (E04_08). Sin sesión: la API decide qué se ve. */
import { crearCliente } from "@inmorural/cliente";

const pedirRecorrido = (base: string, slug: string, referencia: string) =>
  crearCliente(base).GET("/publico/{slug}/ofertas/{referencia}/recorrido", {
    cache: "no-store",
    signal: AbortSignal.timeout(8000),
    params: { path: { slug, referencia } },
  });

export type Recorrido = NonNullable<Awaited<ReturnType<typeof pedirRecorrido>>["data"]>;
export type Lote = Recorrido["lotes"][number];

export type Lectura = { tipo: "recorrido"; recorrido: Recorrido } | { tipo: "retirada" } | { tipo: "no_encontrada" };

export async function leerRecorrido(base: string, slug: string, referencia: string): Promise<Lectura> {
  const { data, response } = await pedirRecorrido(base, slug, referencia);
  if (data) return { tipo: "recorrido", recorrido: data };
  if (response.status === 404 || response.status === 400) return { tipo: "no_encontrada" };
  if (response.status === 410) return { tipo: "retirada" };
  throw new Error("La API no respondió el recorrido");
}
