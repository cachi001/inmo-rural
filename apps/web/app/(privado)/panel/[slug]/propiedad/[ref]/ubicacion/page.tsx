import { redirect } from "next/navigation";

import { exigirAcceso, exigirPropiedad } from "../../../../../../../cartera/acceso";
import { estaCerrada } from "../../../../../../../disponibilidad/datos";
import { ubicacionDe } from "../../../../../../../ubicacion/api";
import { Ubicacion } from "../../../../../../../ubicacion/Ubicacion";

export default async function PaginaDeUbicacion({ params }: { params: Promise<{ slug: string; ref: string }> }) {
  const { slug, ref } = await params;
  const { acceso, api } = await exigirAcceso(slug);
  const { oferta, revision } = await exigirPropiedad(slug, ref);
  // Un alta cortada no tiene borrador: primero se completan los datos.
  if (!revision) redirect(`/panel/${slug}/propiedad/${oferta.referencia}/editar`);
  const { lugar, version } = await ubicacionDe(api, oferta.id, revision.id);
  return (
    <Ubicacion
      key={revision.id}
      slug={slug}
      perfil={acceso.perfil}
      oferta={{ id: oferta.id, version, referencia: oferta.referencia }}
      revision={{ id: revision.id, estado: revision.estado }}
      cerrada={estaCerrada(oferta) || oferta.visibilidad === "retirada"}
      publicada={oferta.revision_publica_id !== undefined}
      titulo={revision.contenido.titulo ?? "Sin nombre"}
      paraje={revision.contenido.zona}
      lugar={lugar}
    />
  );
}
