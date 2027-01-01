import { exigirAcceso, exigirPropiedad } from "../../../../../../../cartera/acceso";
import { Editor } from "../../../../../../../cartera/Editor";
import { camposDe, extrasDe } from "../../../../../../../cartera/ficha";
import { ubicacionDe } from "../../../../../../../ubicacion/api";

export default async function PaginaDeEdicion({ params, searchParams }: {
  params: Promise<{ slug: string; ref: string }>;
  searchParams: Promise<{ corregir?: string | string[] }>;
}) {
  const { corregir } = await searchParams;
  const { slug, ref } = await params;
  const { oferta, tipo, revision } = await exigirPropiedad(slug, ref);
  let confirmada = false;
  if (tipo === "lote" && revision?.estado === "borrador") {
    const { api } = await exigirAcceso(slug);
    confirmada = (await ubicacionDe(api, oferta.id, revision.id)).parcela?.confirmar_fraccion ?? false;
  }
  return (
    <Editor
      corregir={typeof corregir === "string" ? corregir : undefined}
      key={oferta.id}
      slug={slug}
      inicial={camposDe(oferta, tipo, revision?.contenido)}
      extras={extrasDe(revision?.contenido)}
      fraccionConfirmada={confirmada}
      esBorrador={revision?.estado === "borrador"}
      oferta={{ id: oferta.id, version: oferta.version }}
    />
  );
}
