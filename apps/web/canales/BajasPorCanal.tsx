import Link from "next/link";
import type { ReactNode } from "react";

import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import e from "./canales.module.css";
import { type Baja, cuando, vencimiento } from "./datos";

/** El recuadro de la propiedad: qué avisos externos faltan bajar y con qué constancia se bajaron. */
export function BajasPorCanal({
  bajas,
  seOfrece,
  slug,
  ahora,
}: {
  bajas: readonly Baja[] | "sin_servicio";
  seOfrece: boolean;
  slug: string;
  ahora: string;
}): ReactNode {
  // Sin canales de cuando dejó de ofrecerse no hay nada que controlar.
  if (bajas !== "sin_servicio" && bajas.length === 0 && !seOfrece) return null;
  return (
    <div className={p.box}>
      <h2>
        <Icono nombre="canales" /> Bajas por canal
      </h2>
      {bajas === "sin_servicio" ? (
        <p className={`${p.muted} ${p.small}`}>No pudimos cargarlas. Probá de nuevo en unos minutos.</p>
      ) : bajas.length === 0 ? (
        <p className={`${p.muted} ${p.small}`}>
          Mientras se ofrezca no hay avisos por bajar. Si se reserva, se cierra, se oculta o se retira, acá vas a ver qué
          falta.
        </p>
      ) : (
        <>
          {bajas.map((b) => (
            <div key={b.canal_id} className={e.fila}>
              <div>
                <div className={`${p.row} ${e.titulo}`}>
                  <b>{b.canal}</b>
                  <span
                    className={`${p.st} ${b.estado === "confirmada" ? p.ok : b.estado === "vencida" ? e.rojo : p.rev}`}
                  >
                    {b.estado === "confirmada" ? "Confirmada" : b.estado === "vencida" ? "Vencida" : "Pendiente"}
                  </span>
                </div>
                {b.estado === "confirmada" ? (
                  <>
                    <p className={`${p.muted} ${p.small}`}>
                      {[
                        b.confirmada_por,
                        b.confirmada_en && cuando(b.confirmada_en, ahora),
                        b.resultado === "no_publicada" && "no estaba publicada",
                      ]
                        .filter(Boolean)
                        .join(" · ")}
                    </p>
                    <p className={e.constancia}>{b.constancia}</p>
                  </>
                ) : (
                  <>
                    <p className={`${p.muted} ${p.small}`}>
                      Titular: {b.titular.nombre} · Suplente: {b.suplente.nombre}
                    </p>
                    <p className={`${e.vence} ${b.estado === "vencida" ? e.mal : ""}`}>{vencimiento(b, ahora)}</p>
                  </>
                )}
              </div>
            </div>
          ))}
          {bajas.some((b) => b.estado !== "confirmada") && (
            <div className={p.conAire}>
              <Link className={`${p.btn} ${p.sec}`} href={`/panel/${slug}/canales`}>
                Ver en Canales
              </Link>
            </div>
          )}
        </>
      )}
    </div>
  );
}
