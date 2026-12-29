import { notFound } from "next/navigation";

import { esReferencia } from "../../../../cartera/ficha";
import { leerFicha } from "../../../../publico/api";
import { AvisoDeAntecedente, AvisoDeRetiro, FichaPublica } from "../../../../publico/Ficha";

type Params = { params: Promise<{ slug: string; ref: string }> };

/** `/<inmobiliaria>/<referencia>`: la dirección del enlace que se copia al responder (C-09). */
export default async function PaginaDeFicha({ params }: Params) {
  const { slug, ref } = await params;
  const referencia = ref.toLowerCase();
  if (!esReferencia(slug) || !esReferencia(referencia)) notFound();
  const lectura = await leerFicha(process.env.INMORURAL_API_URL ?? "http://api:8000", slug, referencia);
  if (lectura.tipo === "no_encontrada") notFound();
  if (lectura.tipo === "retirada") return <AvisoDeRetiro />;
  if (lectura.tipo === "antecedente") return <AvisoDeAntecedente antecedente={lectura.antecedente} />;
  return <FichaPublica ficha={lectura.ficha} />;
}
