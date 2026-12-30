import type { Metadata } from "next";
import { redirect } from "next/navigation";

import { leerCatalogoGeneral } from "../../../catalogo/api";
import { Catalogo, SinPropiedades } from "../../../catalogo/Catalogo";
import { direccion, hayErrores, leerBusqueda, type Parametros } from "../../../catalogo/busqueda";

export const metadata: Metadata = { title: "Todas las propiedades", robots: { index: false } };

/** `/propiedades`: lo publicado y disponible de todas las inmobiliarias (C-19b). */
export default async function PaginaGeneral({ searchParams }: { searchParams: Promise<Parametros> }) {
  const busqueda = leerBusqueda(await searchParams);
  const { campos, consulta, cursor, errores, mapa } = busqueda;
  const base = process.env.INMORURAL_API_URL ?? "http://api:8000";

  const lectura = hayErrores(errores)
    ? undefined
    : await leerCatalogoGeneral(base, { ...consulta, ...(cursor && { cursor }) });
  // Un cursor viejo o de otra búsqueda: se vuelve al principio de la misma.
  if (lectura?.tipo === "invalida" && cursor) redirect(direccion("propiedades", { campos, mapa }));

  const pagina = lectura?.tipo === "pagina" ? lectura.pagina : undefined;
  if (pagina && pagina.items.length === 0 && busqueda.puestos === 0 && !cursor) return <SinPropiedades general />;
  return <Catalogo slug="propiedades" inmobiliaria={undefined} busqueda={busqueda} pagina={pagina} />;
}
