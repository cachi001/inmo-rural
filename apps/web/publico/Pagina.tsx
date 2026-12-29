import { notFound } from "next/navigation";
import type { ReactNode } from "react";

import { esReferencia } from "../cartera/ficha";
import { type Ficha, leerFicha } from "./api";
import { AvisoDeAntecedente, AvisoDeRetiro } from "./Ficha";

export type Params = { params: Promise<{ slug: string; ref: string }> };

/** La ficha y su QR leen lo mismo y dan los mismos avisos: solo cambia lo que muestran si está disponible. */
export async function siEstaDisponible({ params }: Params, mostrar: (ficha: Ficha) => ReactNode): Promise<ReactNode> {
  const { slug, ref } = await params;
  const referencia = ref.toLowerCase();
  if (!esReferencia(slug) || !esReferencia(referencia)) notFound();
  const lectura = await leerFicha(process.env.INMORURAL_API_URL ?? "http://api:8000", slug, referencia);
  if (lectura.tipo === "no_encontrada") notFound();
  if (lectura.tipo === "retirada") return <AvisoDeRetiro />;
  if (lectura.tipo === "antecedente") return <AvisoDeAntecedente antecedente={lectura.antecedente} />;
  return mostrar(lectura.ficha);
}
