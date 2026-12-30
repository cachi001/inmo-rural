import { BajasPorCanal } from "../../../../../../canales/BajasPorCanal";
import { bajasDe } from "../../../../../../canales/cargar";
import { exigirAcceso, exigirPropiedad } from "../../../../../../cartera/acceso";
import { Detalle } from "../../../../../../cartera/Detalle";
import { comercial } from "../../../../../../disponibilidad/cargar";
import { publicacion, ultimo } from "../../../../../../revision/cargar";
import { Historial } from "../../../../../../revision/Partes";
import { Publicacion } from "../../../../../../revision/Publicacion";
import { situacionDe } from "../../../../../../visibilidad/cargar";

/** Solo se muestra un aviso conocido: el texto no sale de la dirección. */
const AVISOS: Record<string, string> = {
  publicada: "Publicada",
  aprobada: "Aprobada; sigue oculta",
  reservada: "Aprobada; sigue reservada",
  copiada: "Borrador creado",
};

export default async function PaginaDePropiedad({
  params,
  searchParams,
}: {
  params: Promise<{ slug: string; ref: string }>;
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const { slug, ref } = await params;
  const { acceso, api } = await exigirAcceso(slug);
  const propiedad = await exigirPropiedad(slug, ref);
  const { oferta, revision } = propiedad;
  const pedido = (await searchParams).aviso;
  const aviso = typeof pedido === "string" && Object.hasOwn(AVISOS, pedido) ? AVISOS[pedido] : undefined;
  const [editorial, movimientos, bajas] = await Promise.all([
    revision ? publicacion(api, oferta.id) : undefined,
    comercial(api, oferta, acceso.perfil),
    // Un borrador nunca se ofreció, y el colaborador no lleva este control.
    acceso.perfil !== "colaborador" && oferta.visibilidad !== "borrador" ? bajasDe(api, oferta.id) : undefined,
  ]);
  const situacion = editorial ? await situacionDe(api, oferta, editorial.eventos) : {};
  return (
    <Detalle
      slug={slug}
      {...propiedad}
      aviso={aviso}
      perfil={acceso.perfil}
      comercial={movimientos}
      situacion={situacion}
      bajas={
        bajas && (
          <BajasPorCanal
            bajas={bajas}
            seOfrece={oferta.visibilidad === "publicada" && oferta.disponibilidad === "disponible"}
            slug={slug}
            ahora={new Date().toISOString()}
          />
        )
      }
      {...(editorial && {
        nombres: editorial.nombres,
        publicacion: (
          <>
            <Publicacion
              oferta={oferta}
              revision={revision}
              enviada={ultimo(editorial, "enviar")}
              situacion={situacion}
            />
            {editorial.lineas.length > 0 && <Historial lineas={editorial.lineas} />}
          </>
        ),
      })}
    />
  );
}
