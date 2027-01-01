import { redirect } from "next/navigation";

import { exigirAcceso, exigirPropiedad } from "../../../../../../../cartera/acceso";
import { camposDe, datosDe, loteDe } from "../../../../../../../cartera/ficha";
import p from "../../../../../../../cartera/panel.module.css";
import { vistaPrevia } from "../../../../../../../revision/api";
import { sinReserva } from "../../../../../../../revision/datos";
import { publicacion, ultimo } from "../../../../../../../revision/cargar";
import { Historial } from "../../../../../../../revision/Partes";
import { Revision } from "../../../../../../../revision/Revision";
import { ubicacionDe } from "../../../../../../../ubicacion/api";
import { dichoDelTrazo, trazoDe } from "../../../../../../../ubicacion/contorno";
import { EnRevision } from "../../../../../../../ubicacion/EnRevision";
import { FraccionEnRevision } from "../../../../../../../ubicacion/Partes";

const ESTADO: Record<string, string> = {
  borrador: "borrador",
  en_revision: "enviada a revisión",
  rechazada: "devuelta",
  aprobada: "publicada",
};

export default async function PaginaDeRevision({ params }: { params: Promise<{ slug: string; ref: string }> }) {
  const { slug, ref } = await params;
  const { acceso, api } = await exigirAcceso(slug);
  const { oferta, tipo, revision } = await exigirPropiedad(slug, ref);
  if (!revision) redirect(`/panel/${slug}/propiedad/${oferta.referencia}`);

  const [previa, editorial, { lugar, parcela, area, version }] = await Promise.all([
    vistaPrevia(api, oferta.id, revision.id, oferta.version),
    publicacion(api, oferta.id),
    ubicacionDe(api, oferta.id, revision.id),
  ]);
  const desfasada = oferta.version !== revision.version_oferta || version !== oferta.version;
  const verificada = previa !== "sin_servicio" && !desfasada;
  const reservada = oferta.disponibilidad === "reservada";
  const titulo = revision.contenido.titulo ?? "Sin nombre";
  const enviada = revision.estado === "en_revision" ? ultimo(editorial, "enviar", revision.id) : undefined;
  const devolucion = revision.estado === "rechazada" ? ultimo(editorial, "rechazar", revision.id) : undefined;
  const subtitulo = [titulo, enviada ? `enviada por ${enviada.quien}` : (ESTADO[revision.estado] ?? revision.estado)];

  const enlace = `/panel/${slug}/propiedad/${oferta.referencia}/ubicacion`;

  return (
    <Revision
      key={revision.id}
      campos={camposDe(oferta, tipo, revision.contenido)}
      fotos={revision.contenido.fotos ?? []}
      solicitado={Boolean(oferta.resumen?.difusion_solicitada_en)}
      desfasada={desfasada}
      slug={slug}
      perfil={acceso.perfil}
      oferta={{
        id: oferta.id,
        version: oferta.version,
        referencia: oferta.referencia,
        oculta: oferta.visibilidad === "oculta",
        reservada,
        cerrada: oferta.visibilidad === "retirada" || ["vendida", "alquilada"].includes(oferta.disponibilidad),
      }}
      revision={{
        id: revision.id,
        estado: revision.estado,
        ...(revision.autorizacion && { autorizacion: revision.autorizacion }),
      }}
      titulo={titulo}
      subtitulo={subtitulo.join(" · ")}
      faltantes={!verificada ? undefined : sinReserva(previa.faltantes, reservada)}
      {...(devolucion && { devolucion })}
      {...(lugar.precision !== "exacta" && { zona: lugar.punto_publico !== undefined })}
      lote={tipo === "lote"}
      datos={
        <>
          {tipo === "lote" && (
            <FraccionEnRevision
              lote={loteDe(oferta, revision.contenido)}
              dibujo={dichoDelTrazo(trazoDe(parcela, area))}
              confirmada={parcela?.confirmar_fraccion ?? false}
              enlace={enlace}
              precision={lugar.precision}
            />
          )}
          <EnRevision
            lugar={lugar}
            paraje={revision.contenido.zona}
            enlace={enlace}
            faltantes={!verificada ? undefined : previa.faltantes}
          />
          <div className={p.box}>
            <h2>Datos a publicar</h2>
            <dl className={p.specs}>
              {datosDe(oferta, tipo, revision.contenido).map(([nombre, valor]) => (
                <div key={nombre}>
                  <dt>{nombre}</dt>
                  <dd>{valor}</dd>
                </div>
              ))}
            </dl>
            {revision.contenido.descripcion && <p className={p.conAire}>{revision.contenido.descripcion}</p>}
          </div>
        </>
      }
      historial={<Historial lineas={editorial.lineas} />}
    />
  );
}
