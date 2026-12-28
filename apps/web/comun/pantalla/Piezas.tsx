import type { ReactNode } from "react";

import { clases } from "../clases";
import estilos from "./pantalla.module.css";

export function Aviso({
  tipo,
  children,
}: {
  tipo: "bien" | "atencion" | "mal" | "informe";
  children: ReactNode;
}) {
  return (
    <div className={clases(estilos.aviso, estilos[tipo])} role={tipo === "mal" ? "alert" : "status"}>
      {children}
    </div>
  );
}

export type Tono = "bien" | "atencion" | "mal" | "apagado";
const TONOS = {
  bien: estilos.estadoBien,
  atencion: estilos.estadoAtencion,
  mal: estilos.estadoMal,
  apagado: undefined,
};

export function Estado({ tono, children }: { tono: Tono; children: ReactNode }) {
  return <span className={clases(estilos.estado, TONOS[tono])}>{children}</span>;
}

/** Pares de nombre y valor. Saltea los que no tienen dato. */
export function Pares({ datos }: { datos: readonly (readonly [string, ReactNode])[] }) {
  return (
    <dl className={estilos.datos}>
      {datos.map(([nombre, valor]) =>
        valor ? (
          <div className={estilos.par} key={nombre}>
            <dt>{nombre}</dt>
            <dd>{valor}</dd>
          </div>
        ) : null,
      )}
    </dl>
  );
}

export function Cabecera({
  titulo,
  bajada,
  children,
}: {
  titulo: string;
  bajada?: ReactNode;
  children?: ReactNode;
}) {
  return (
    <div className={estilos.cabecera}>
      <div>
        <h1>{titulo}</h1>
        {bajada && <p className={estilos.tenue}>{bajada}</p>}
      </div>
      {children}
    </div>
  );
}

export function Volver({ href, children }: { href: string; children: ReactNode }) {
  return (
    <a className={estilos.volver} href={href}>
      ← {children}
    </a>
  );
}

/** Un paso numerado del formulario de alta. */
export function Paso({
  numero,
  titulo,
  bajada,
  children,
}: {
  numero: number;
  titulo: string;
  bajada: string;
  children: ReactNode;
}) {
  return (
    <section className={estilos.caja}>
      <h2>
        <span className={estilos.numero}>{numero}</span>
        {titulo}
      </h2>
      <p className={estilos.tenue}>{bajada}</p>
      {children}
    </section>
  );
}
