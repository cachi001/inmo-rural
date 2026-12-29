import { redirect } from "next/navigation";

import { exigirAcceso, exigirPropiedad } from "../../../../../../../cartera/acceso";
import { estaCerrada } from "../../../../../../../disponibilidad/datos";
import { archivo, archivosDe } from "../../../../../../../fotos/api";
import { Fotos } from "../../../../../../../fotos/Fotos";

export default async function PaginaDeFotos({ params }: { params: Promise<{ slug: string; ref: string }> }) {
  const { slug, ref } = await params;
  const { acceso, api } = await exigirAcceso(slug);
  const { oferta, revision } = await exigirPropiedad(slug, ref);
  // Un alta cortada no tiene borrador: primero se completan los datos.
  if (!revision) redirect(`/panel/${slug}/propiedad/${oferta.referencia}/editar`);
  const fotos = revision.contenido.fotos ?? [];
  const lista = await archivosDe(api);
  // Una elegida siempre está autorizada; si no vino en la lista, se consulta sola.
  const faltan = fotos.filter((id) => !lista.some((a) => a.id === id));
  const sueltas = (await Promise.all(faltan.map((id) => archivo(api, id)))).filter((a) => a !== undefined);
  return (
    <Fotos
      key={`${revision.id}-${oferta.version}`}
      archivos={[...lista, ...sueltas]}
      fotos={fotos}
      encargada={acceso.perfil === "encargado"}
      destino={{
        slug,
        oferta: { version: oferta.version, referencia: oferta.referencia },
        revision: { id: revision.id, estado: revision.estado },
        titulo: revision.contenido.titulo ?? "Sin nombre",
        cerrada: estaCerrada(oferta) || oferta.visibilidad === "retirada",
      }}
    />
  );
}
