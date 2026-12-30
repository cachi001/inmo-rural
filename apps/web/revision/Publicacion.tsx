import type { Oferta, Revision } from "../cartera/ficha";
import p from "../cartera/panel.module.css";
import { enElSitio, type Situacion, ubicacionDicha } from "../visibilidad/datos";
import e from "./revision.module.css";

const ESTADO: Record<string, string> = {
  borrador: "Borrador",
  en_revision: "En revisión",
  rechazada: "Devuelta",
};

/** El cuadro «Publicación» del detalle: qué ve el público y en qué está la versión nueva. Quién aprobó, en el historial. */
export function Publicacion({
  oferta,
  revision,
  enviada,
  situacion,
}: {
  oferta: Oferta;
  revision: Revision | undefined;
  enviada: { quien: string } | undefined;
  situacion: Situacion;
}) {
  const publicada = Boolean(oferta.revision_publica_id);
  const ubicacion = ubicacionDicha(situacion);
  const enCurso = oferta.visibilidad !== "retirada" && revision ? ESTADO[revision.estado] : undefined;
  return (
    <div className={p.box}>
      <h2>Publicación</h2>
      <div className={e.kv}>
        <span>En el sitio</span>
        <b>{enElSitio(oferta, situacion)}</b>
      </div>
      {ubicacion && (
        <div className={e.kv}>
          <span>Ubicación</span>
          <b>{ubicacion}</b>
        </div>
      )}
      {enCurso && (
        <div className={e.kv}>
          <span>Versión nueva</span>
          <b>{enCurso}</b>
        </div>
      )}
      {revision?.estado === "en_revision" && enviada && (
        <div className={e.kv}>
          <span>Enviada por</span>
          <b>{enviada.quien}</b>
        </div>
      )}
      {publicada && enCurso && (
        <p className={`${p.muted} ${p.small} ${e.nota}`}>
          Lo publicado no cambia hasta que se apruebe la versión nueva.
        </p>
      )}
    </div>
  );
}
