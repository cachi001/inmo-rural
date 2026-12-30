/** El catálogo de una inmobiliaria (E04_01) y el de todas (E04_07). Sin sesión: la API decide qué se ve. */
import { crearCliente, type operations } from "@inmorural/cliente";

const pedirPagina = (base: string, slug: string, query: Pedido, pedir?: typeof fetch) =>
  crearCliente(base).GET("/publico/{slug}/ofertas", {
    cache: "no-store",
    signal: AbortSignal.timeout(8000),
    ...(pedir && { fetch: pedir }),
    params: { path: { slug }, query },
  });

const pedirGeneral = (base: string, query: Pedido, pedir?: typeof fetch) =>
  crearCliente(base).GET("/publico/ofertas", {
    cache: "no-store",
    signal: AbortSignal.timeout(8000),
    ...(pedir && { fetch: pedir }),
    params: { query },
  });

export type Pedido = NonNullable<operations["E04_01"]["parameters"]["query"]>;
export type Consulta = Omit<Pedido, "cursor" | "limite" | "bbox">;
export type Pagina = NonNullable<Awaited<ReturnType<typeof pedirPagina>>["data"]>;

export type Lectura = { tipo: "pagina"; pagina: Pagina } | { tipo: "no_encontrada" } | { tipo: "invalida" };

/** Una falla de la API no se disfraza de catálogo vacío ni de 404: se lanza. */
export async function leerCatalogo(base: string, slug: string, pedido: Pedido, pedir?: typeof fetch): Promise<Lectura> {
  const { data, response } = await pedirPagina(base, slug, pedido, pedir);
  if (data) return { tipo: "pagina", pagina: data };
  if (response.status === 404) return { tipo: "no_encontrada" };
  if (response.status === 400) return { tipo: "invalida" };
  throw new Error("La API no respondió el catálogo");
}

/** El de todas: no hay agencia que pueda faltar, así que sin resultados es una página vacía. */
export async function leerCatalogoGeneral(
  base: string,
  pedido: Pedido,
  pedir?: typeof fetch,
): Promise<Exclude<Lectura, { tipo: "no_encontrada" }>> {
  const { data, response } = await pedirGeneral(base, pedido, pedir);
  if (data) return { tipo: "pagina", pagina: data };
  if (response.status === 400) return { tipo: "invalida" };
  throw new Error("La API no respondió el catálogo");
}
