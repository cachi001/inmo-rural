import { exigirAcceso } from "../../../../cartera/acceso";
import { todasLasOfertas } from "../../../../cartera/api";
import { Cartera } from "../../../../cartera/Cartera";
import { filaDe } from "../../../../cartera/ficha";

export default async function PaginaDeCartera({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const { api } = await exigirAcceso(slug);
  const ofertas = await todasLasOfertas(api);
  return <Cartera slug={slug} filas={ofertas.map(filaDe)} />;
}
