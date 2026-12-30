import { exigirAcceso } from "../../../../../cartera/acceso";
import { todosLosLoteos } from "../../../../../cartera/api";
import { Editor } from "../../../../../cartera/Editor";
import { CAMPOS_VACIOS, extrasDe } from "../../../../../cartera/ficha";

export default async function PaginaDeAlta({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const { api } = await exigirAcceso(slug);
  return <Editor slug={slug} loteos={await todosLosLoteos(api)} inicial={CAMPOS_VACIOS} extras={extrasDe(undefined)} />;
}
