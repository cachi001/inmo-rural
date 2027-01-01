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
  solicitud?: boolean;
  quien: string | undefined;
  fecha: string | undefined;
};

/** Pedidos de difusión vigentes y revisiones enviadas, de más reciente a más antigua. */
export async function pendientes(api: Api): Promise<Pendiente[]> {
  const [ofertas, conocidos] = await Promise.all([todasLasOfertas(api), nombres(api)]);
  // Por la revisión y no por el estado comercial: una reservada también se aprueba.
  // Lo cerrado o retirado no admite ninguna decisión.
  const pendientes = ofertas.filter(
    (o) =>
      (o.resumen?.estado === "en_revision" ||
        (o.resumen?.estado === "borrador" && !!o.resumen.difusion_solicitada_en)) &&
      o.visibilidad !== "retirada" &&
      o.disponibilidad !== "vendida" &&
      o.disponibilidad !== "alquilada",
  );
  const filas = await Promise.all(
    pendientes.map(async (o): Promise<Pendiente> => {
      if (o.resumen?.difusion_solicitada_en) {
        return {
          referencia: o.referencia, nombre: o.resumen.titulo ?? "Sin nombre", zona: o.resumen.zona,
          solicitud: true, lista: false, quien: undefined, fecha: o.resumen.difusion_solicitada_en,
        };
      }
      const [revision, eventos] = await Promise.all([revisionDe(api, o), historial(api, o.id, 25)]);
      const envio = eventos.find((e) => e.accion === "enviar" && e.revision_id === o.revision_trabajo_id);
      return {
        referencia: o.referencia,
        nombre: o.resumen?.titulo ?? "Sin nombre",
        zona: o.resumen?.zona,
        lista: revision?.estado === "en_revision" && revision.autorizacion?.decision === "autorizada",
        quien: envio && quienEs(envio.actor_id, conocidos),
        fecha: envio?.fecha,
      };
    }),
  );
  return filas.sort((a, b) => (b.fecha ?? "").localeCompare(a.fecha ?? ""));
}

export function PorAprobar({ slug, filas }: { slug: string; filas: readonly Pendiente[] }) {
  const pedidos = filas.filter((f) => f.solicitud).length;
  const enviadas = filas.length - pedidos;
  return (
    <>
      <div className={p.head}>
        <div>
          <h1>Por aprobar</h1>
          <p className={p.muted}>
            {filas.length === 0
              ? "Nada pendiente"
              : [
                  pedidos ? `${pedidos} para registrar permiso` : "",
                  enviadas ? `${enviadas} ${enviadas === 1 ? "enviada" : "enviadas"} a revisión` : "",
                ].filter(Boolean).join(" · ")}
          </p>
        </div>
      </div>
      {filas.length === 0 ? (
        <div className={p.empty}>
          <h3>No hay nada para aprobar</h3>
          <p className={p.muted}>Acá aparecen los pedidos de permiso y las propiedades enviadas a revisión.</p>
        </div>
      ) : (
        <div className={e.lista}>
          {filas.map((f) => (
            <Link key={f.referencia} className={e.fila} href={`/panel/${slug}/propiedad/${f.referencia}/revision`}>
              <span>
                <b>{f.nombre}</b>
                <small>{[f.referencia.toUpperCase(), f.zona].filter(Boolean).join(" · ")}</small>
              </span>
              <Estado tono={f.lista ? "ok" : "rev"}>{f.solicitud ? "Registrar permiso" : f.lista ? "Lista para aprobar" : "Falta el permiso"}</Estado>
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
