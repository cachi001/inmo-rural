import type { ReactNode } from "react";

import p from "../cartera/panel.module.css";
import type { Fila, Linea } from "./datos";
import e from "./revision.module.css";

const TONO = { ok: p.ok, rev: p.rev, no: e.no, off: p.off } as const;

export function Estado({ tono, children }: { tono: keyof typeof TONO; children: ReactNode }) {
  return <span className={`${p.st} ${TONO[tono]}`}>{children}</span>;
}

/** Qué está listo y qué falta. Sin `filas`, la regla no respondió. */
export function AntesDePublicar({ filas }: { filas: readonly Fila[] | undefined }) {
  return (
    <div className={p.box}>
      <h2>Antes de publicar</h2>
      {filas ? (
        <ul className={e.chk}>
          {filas.map((f) => (
            <li key={f.texto}>
              <span>{f.texto}</span>
              <Estado tono={f.tono}>{f.estado}</Estado>
            </li>
          ))}
        </ul>
      ) : (
        <p className={`${p.muted} ${p.small}`}>Sin comprobar.</p>
      )}
    </div>
  );
}

export function Historial({ lineas }: { lineas: readonly Linea[] }) {
  return (
    <div className={p.box}>
      <h2>Historial</h2>
      {lineas.length > 0 ? (
        <ul className={e.hist}>
          {lineas.map((l) => (
            <li key={l.clave}>
              <b>{l.hecho}</b>
              <small>
                {l.quien} · {l.cuando}
              </small>
              {l.motivo && <q>{l.motivo}</q>}
            </li>
          ))}
        </ul>
      ) : (
        <p className={`${p.muted} ${p.small}`}>Todavía no se envió a revisión.</p>
      )}
    </div>
  );
}

export function Aviso({
  titulo,
  tono = "atencion",
  children,
}: {
  titulo: string;
  tono?: "atencion" | "bien" | "falla";
  children?: ReactNode;
}) {
  const clase = tono === "bien" ? e.bien : tono === "falla" ? e.falla : "";
  return (
    <div className={`${e.aviso} ${clase}`} role={tono === "falla" ? "alert" : undefined}>
      <div>
        <b>{titulo}</b>
        {children}
      </div>
    </div>
  );
}
