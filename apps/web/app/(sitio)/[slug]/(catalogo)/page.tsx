import type { Metadata } from "next";
import { notFound, redirect } from "next/navigation";

import { esReferencia } from "../../../../cartera/ficha";
import { leerCatalogo } from "../../../../catalogo/api";
import { Catalogo, SinPropiedades } from "../../../../catalogo/Catalogo";
import { direccion, hayErrores, leerBusqueda, type Parametros } from "../../../../catalogo/busqueda";

type Props = { params: Promise<{ slug: string }>; searchParams: Promise<Parametros> };

export const metadata: Metadata = { title: "Propiedades", robots: { index: false } };

/** `/<inmobiliaria>`: lo publicado y disponible, en lista y mapa (C-17). */
export default async function PaginaDelCatalogo({ params, searchParams }: Props) {
  const [{ slug }, parametros] = await Promise.all([params, searchParams]);
  if (!esReferencia(slug)) notFound();
  const base = process.env.INMORURAL_API_URL ?? "http://api:8000";
  const busqueda = leerBusqueda(parametros);
  const { campos, consulta, cursor, errores, mapa } = busqueda;

  const lectura = hayErrores(errores)
    ? undefined
    : await leerCatalogo(base, slug, { ...consulta, ...(cursor && { cursor }) });
  if (lectura?.tipo === "no_encontrada") notFound();
  // Un cursor viejo o de otra búsqueda: se vuelve al principio de la misma.
  if (lectura?.tipo === "invalida" && cursor) redirect(direccion(slug, { campos, mapa }));

  const pagina = lectura?.tipo === "pagina" ? lectura.pagina : undefined;
  let inmobiliaria = pagina?.items[0]?.agencia;
  if (inmobiliaria === undefined) {
    // Sin resultados o con filtros mal: una propiedad cualquiera dice el nombre, o que no hay ninguna.
    const alguna = await leerCatalogo(base, slug, { limite: 1 });
    if (alguna.tipo === "no_encontrada") notFound();
    inmobiliaria = alguna.tipo === "pagina" ? alguna.pagina.items[0]?.agencia : undefined;
    if (inmobiliaria === undefined) return <SinPropiedades />;
  }
  return <Catalogo slug={slug} inmobiliaria={inmobiliaria} busqueda={busqueda} pagina={pagina} />;
}
