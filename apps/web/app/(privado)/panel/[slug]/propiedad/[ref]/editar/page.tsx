import { exigirPropiedad } from "../../../../../../../cartera/acceso";
import { Editor } from "../../../../../../../cartera/Editor";
import { camposDe, extrasDe } from "../../../../../../../cartera/ficha";

export default async function PaginaDeEdicion({ params }: { params: Promise<{ slug: string; ref: string }> }) {
  const { slug, ref } = await params;
  const { oferta, tipo, revision } = await exigirPropiedad(slug, ref);
  return (
    <Editor
      key={oferta.id}
      slug={slug}
      inicial={camposDe(oferta, tipo, revision?.contenido)}
      extras={extrasDe(revision?.contenido)}
      oferta={{ id: oferta.id, version: oferta.version }}
    />
  );
}
