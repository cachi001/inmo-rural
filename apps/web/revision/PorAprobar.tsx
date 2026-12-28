import Link from "next/link";

import { type Api, revisionDe, todasLasOfertas } from "../cartera/api";
import p from "../cartera/panel.module.css";
import { diaYHora } from "../comun/fechas";
import { historial, nombres } from "./api";
import { quienEs } from "./datos";
import { Estado } from "./Partes";
import e from "./revision.module.css";

type Pendiente = {
  referencia: string;
  nombre: string;
  zona: string | undefined;
  lista: boolean;
  quien: string | undefined;
  fecha: string | undefined;
};

/** Lo enviado a revisión, lo más nuevo primero. */
export async function pendientes(api: Api): Promise<Pendiente[]> {
  const [ofertas, conocidos] = await Promise.all([todasLasOfertas(api), nombres(api)]);
  // Por la revisión y no por el estado comercial: una reservada también se aprueba.
  // Lo cerrado o retirado no admite ninguna decisión.
  const enviadas = ofertas.filter(
    (o) =>
      o.resumen?.estado === "en_revision" &&
      o.visibilidad !== "retirada" &&
      o.disponibilidad !== "vendida" &&
      o.disponibilidad !== "alquilada",
  );
  const filas = await Promise.all(
    enviadas.map(async (o): Promise<Pendiente> => {
      const [revision, eventos] = await Promise.all([revisionDe(api, o), historial(api, o.id, 25)]);
      const envio = eventos.find((e) => e.accion === "enviar");
      return {
        referencia: o.referencia,
        nombre: o.resumen?.titulo ?? "Sin nombre",
        zona: o.resumen?.zona,
        lista: revision?.autorizacion?.decision === "autorizada",
        quien: envio && quienEs(envio.actor_id, conocidos),
        fecha: envio?.fecha,
      };
    }),
  );
  return filas.sort((a, b) => (b.fecha ?? "").localeCompare(a.fecha ?? ""));
}

export function PorAprobar({ slug, filas }: { slug: string; filas: readonly Pendiente[] }) {
  return (
    <>
      <div className={p.head}>
        <div>
          <h1>Por aprobar</h1>
          <p className={p.muted}>
            {filas.length === 0
              ? "Nada pendiente"
              : `${filas.length} ${filas.length === 1 ? "enviada" : "enviadas"} a revisión`}
          </p>
        </div>
      </div>
      {filas.length === 0 ? (
        <div className={p.empty}>
          <h3>No hay nada para aprobar</h3>
          <p className={p.muted}>Cuando alguien envíe una propiedad a revisión, aparece acá.</p>
        </div>
      ) : (
        <div className={e.lista}>
          {filas.map((f) => (
            <Link key={f.referencia} className={e.fila} href={`/panel/${slug}/propiedad/${f.referencia}/revision`}>
              <span>
                <b>{f.nombre}</b>
                <small>{[f.referencia.toUpperCase(), f.zona].filter(Boolean).join(" · ")}</small>
              </span>
              <Estado tono={f.lista ? "ok" : "rev"}>{f.lista ? "Lista para aprobar" : "Falta el permiso"}</Estado>
              <span className={`${p.muted} ${p.small} ${e.cuando}`}>
                {[f.quien, f.fecha && diaYHora(f.fecha)].filter(Boolean).join(" · ")}
              </span>
            </Link>
          ))}
        </div>
      )}
    </>
  );
}
