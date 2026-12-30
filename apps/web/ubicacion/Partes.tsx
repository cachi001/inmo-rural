import Link from "next/link";
import type { ReactNode } from "react";

import p from "../cartera/panel.module.css";
import e from "../revision/revision.module.css";
import { ofrecidaDeLote } from "./contorno";
import { type Clave, dicha, type Precision, PUNTOS } from "./datos";
import u from "./ubicacion.module.css";

const CLASE: Record<Clave, string | undefined> = { privado: u.privado, publico: u.publico, entrada: u.entrada };

export const Pin = ({ clave }: { clave: Clave }) => (
  <span className={`${u.pin} ${CLASE[clave]}`} aria-hidden="true">
    {PUNTOS[clave].letra}
  </span>
);

/** El lote de la ficha: su loteo y su número, si es parte de uno, y lo que se ofrece. */
export type Lote = { loteo?: string | undefined; numero?: string | undefined; ofrecida: string | undefined };

/** Lo que se vende de un lote. Se ve igual en «Ubicación» y en «Revisión». */
export function Fraccion({
  lote,
  dibujo,
  confirmada,
  children,
}: {
  lote: Lote;
  /** Cuánto mide el dibujo, o por qué no se sabe. */
  dibujo: string;
  confirmada: boolean;
  children?: ReactNode;
}) {
  const filas: [string, string][] = [
    ...(lote.loteo && lote.numero ? [["Lote", `${lote.numero} · Loteo ${lote.loteo}`] satisfies [string, string]] : []),
    ["Superficie ofrecida", lote.ofrecida ? ofrecidaDeLote(lote.ofrecida) : "Falta cargarla"],
    ["Medida del dibujo", dibujo],
  ];
  return (
    <div className={p.box}>
      <h2 className={u.conEstado}>
        Fracción que se vende
        <span className={`${p.st} ${confirmada ? p.ok : p.rev}`}>{confirmada ? "Confirmada" : "Sin confirmar"}</span>
      </h2>
      {filas.map(([nombre, valor]) => (
        <div className={e.kv} key={nombre}>
          <span>{nombre}</span>
          <b>{valor}</b>
        </div>
      ))}
      {children}
    </div>
  );
}

/** El recorrido 3D muestra el contorno de una exacta con permiso vigente (M25); el de una aproximada, nunca. */
const publicacionDelContorno = (precision: Precision) =>
  precision === "exacta"
    ? "El contorno se publica en el recorrido 3D mientras el permiso del propietario esté vigente."
    : "El contorno no se publica.";

/** En «Revisión». Al navegador no va el contorno, solo cuánto mide. */
export const FraccionEnRevision = ({
  enlace,
  precision,
  ...resto
}: {
  lote: Lote;
  dibujo: string;
  confirmada: boolean;
  enlace: string;
  precision: Precision;
}) => (
  <Fraccion {...resto}>
    <p className={`${p.muted} ${p.small} ${u.bajo}`}>
      {publicacionDelContorno(precision)} <Link href={enlace}>Ver en el mapa</Link>
    </p>
  </Fraccion>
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
  conContorno = false,
}: {
  paraje: string | undefined;
  precision: Precision;
  conZona: boolean;
  conContorno?: boolean;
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
            <span className={p.muted}>Ubicación aproximada, por {dicha(precision)}. Sin indicaciones para llegar.
              {conContorno && ` ${publicacionDelContorno(precision)}`}
            </span>
          </p>
        </div>
      ) : (
        <SoloElNombre paraje={paraje}>
          Se puede publicar así, sin marcar una zona.
          {conContorno && ` ${publicacionDelContorno(precision)}`}
        </SoloElNombre>
      )}
    </div>
  );
}
