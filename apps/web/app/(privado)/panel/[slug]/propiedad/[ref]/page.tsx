import { exigirPropiedad } from "../../../../../../cartera/acceso";
import { Detalle } from "../../../../../../cartera/Detalle";

export default async function PaginaDePropiedad({ params }: { params: Promise<{ slug: string; ref: string }> }) {
  const { slug, ref } = await params;
  const propiedad = await exigirPropiedad(slug, ref);
  return <Detalle slug={slug} {...propiedad} />;
}
