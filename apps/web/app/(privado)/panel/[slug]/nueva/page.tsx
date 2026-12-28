import { exigirAcceso } from "../../../../../cartera/acceso";
import { Editor } from "../../../../../cartera/Editor";
import { CAMPOS_VACIOS, extrasDe } from "../../../../../cartera/ficha";

export default async function PaginaDeAlta({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  await exigirAcceso(slug);
  return <Editor slug={slug} inicial={CAMPOS_VACIOS} extras={extrasDe(undefined)} />;
}
