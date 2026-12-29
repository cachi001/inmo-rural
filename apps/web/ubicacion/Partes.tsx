import type { ReactNode } from "react";

import p from "../cartera/panel.module.css";
import { type Clave, dicha, type Precision, PUNTOS } from "./datos";
import u from "./ubicacion.module.css";

const CLASE: Record<Clave, string | undefined> = { privado: u.privado, publico: u.publico, entrada: u.entrada };

export const Pin = ({ clave }: { clave: Clave }) => (
  <span className={`${u.pin} ${CLASE[clave]}`} aria-hidden="true">
    {PUNTOS[clave].letra}
  </span>
);

export const SoloElNombre = ({ paraje, children }: { paraje: string | undefined; children: ReactNode }) => (
  <>
    <p className={p.small}>{paraje ? <>Solo el nombre: <b>{paraje}</b>.</> : "Solo el nombre del paraje, que falta cargar."}</p>
    <p className={`${p.muted} ${p.small} ${u.nota}`}>{children}</p>
  </>
);

/** Lo mismo que va a leer quien abra la ficha. */
export function QueVeElVisitante({
  paraje,
  precision,
  conZona,
}: {
  paraje: string | undefined;
  precision: Precision;
  conZona: boolean;
}) {
  return (
    <div className={p.box}>
      <h2>Qué ve el visitante</h2>
      {conZona ? (
        <div className={u.visita}>
          <Pin clave="publico" />
          <p>
            <b>{paraje ?? "Falta el paraje"}</b>
            <br />
            <span className={p.muted}>Ubicación aproximada, por {dicha(precision)}. Sin indicaciones para llegar.</span>
          </p>
        </div>
      ) : (
        <SoloElNombre paraje={paraje}>Se puede publicar así, sin marcar una zona.</SoloElNombre>
      )}
    </div>
  );
}
