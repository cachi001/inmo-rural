import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { esReferencia } from "../../../../../cartera/ficha";
import { AvisoDeRetiro } from "../../../../../publico/Ficha";
import type { Params } from "../../../../../publico/Pagina";
import { leerRecorrido } from "../../../../../recorrido/api";
import { claveDeEsri } from "../../../../../recorrido/fuentes";
import { Visor } from "../../../../../recorrido/Visor";

export const metadata: Metadata = { title: "Recorrido 3D", robots: { index: false } };

/** `/<inmobiliaria>/<referencia>/recorrido`: a pantalla completa, sin el encabezado del sitio. */
export default async function PaginaDelRecorrido({ params }: Params) {
  const { slug, ref } = await params;
  const referencia = ref.toLowerCase();
  if (!esReferencia(slug) || !esReferencia(referencia)) notFound();
  const lectura = await leerRecorrido(process.env.INMORURAL_API_URL ?? "http://api:8000", slug, referencia);
  if (lectura.tipo === "no_encontrada") notFound();
  if (lectura.tipo === "retirada") return <AvisoDeRetiro />;
  return <Visor slug={slug} recorrido={lectura.recorrido} clave={claveDeEsri()} />;
}
