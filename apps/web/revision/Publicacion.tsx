import type { Oferta, Revision } from "../cartera/ficha";
import p from "../cartera/panel.module.css";
import e from "./revision.module.css";

const ESTADO: Record<string, string> = {
  borrador: "Borrador",
  en_revision: "En revisión",
  rechazada: "Devuelta",
  aprobada: "Publicada",
};

/** El cuadro «Publicación» del detalle: en qué está y si hay algo publicado. */
export function Publicacion({
  oferta,
  revision,
  enviada,
  aprobada,
}: {
  oferta: Oferta;
  revision: Revision | undefined;
  enviada: { quien: string } | undefined;
  aprobada: { quien: string } | undefined;
}) {
  const publicada = Boolean(oferta.revision_publica_id);
  const estado = revision ? (ESTADO[revision.estado] ?? revision.estado) : "Sin datos";
  return (
    <div className={p.box}>
      <h2>Publicación</h2>
      <div className={e.kv}>
        <span>Estado</span>
        <b>{oferta.visibilidad === "oculta" && revision?.estado === "aprobada" ? "Oculta" : estado}</b>
      </div>
      {revision?.estado === "en_revision" && enviada && (
        <div className={e.kv}>
          <span>Enviada por</span>
          <b>{enviada.quien}</b>
        </div>
      )}
      {publicada && aprobada ? (
        <div className={e.kv}>
          <span>Aprobada por</span>
          <b>{aprobada.quien}</b>
        </div>
      ) : (
        <div className={e.kv}>
          <span>Publicada</span>
          <b>{publicada ? "Sí" : "Todavía no"}</b>
        </div>
      )}
      {publicada && (
        <p className={`${p.muted} ${p.small} ${e.nota}`}>
          Si se edita, lo publicado no cambia hasta que se apruebe la versión nueva.
        </p>
      )}
    </div>
  );
}
