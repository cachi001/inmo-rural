import { exigirAcceso, exigirPropiedad } from "../../../../../../cartera/acceso";
import { Detalle } from "../../../../../../cartera/Detalle";
import { publicacion, ultimo } from "../../../../../../revision/cargar";
import { Historial } from "../../../../../../revision/Partes";
import { Publicacion } from "../../../../../../revision/Publicacion";

export default async function PaginaDePropiedad({
  params,
  searchParams,
}: {
  params: Promise<{ slug: string; ref: string }>;
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const { slug, ref } = await params;
  const { api } = await exigirAcceso(slug);
  const propiedad = await exigirPropiedad(slug, ref);
  const { oferta, revision } = propiedad;
  // Solo se muestra un aviso conocido: el texto no sale de la dirección.
  const pedido = (await searchParams).aviso;
  const aviso = pedido === "publicada" ? "Publicada" : pedido === "aprobada" ? "Aprobada; sigue oculta" : undefined;
  const editorial = revision ? await publicacion(api, oferta.id) : undefined;
  return (
    <Detalle
      slug={slug}
      {...propiedad}
      aviso={aviso}
      {...(editorial && {
        publicacion: (
          <>
            <Publicacion
              oferta={oferta}
              revision={revision}
              enviada={ultimo(editorial, "enviar")}
              aprobada={ultimo(editorial, "publicar")}
            />
            {editorial.lineas.length > 0 && <Historial lineas={editorial.lineas} />}
          </>
        ),
      })}
    />
  );
}
