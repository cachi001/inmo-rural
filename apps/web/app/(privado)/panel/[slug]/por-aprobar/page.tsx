import { exigirAcceso } from "../../../../../cartera/acceso";
import { pendientes, PorAprobar } from "../../../../../revision/PorAprobar";

export default async function PaginaPorAprobar({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const { api } = await exigirAcceso(slug);
  return <PorAprobar slug={slug} filas={await pendientes(api)} />;
}
