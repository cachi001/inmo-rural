import type { ReactNode } from "react";

import type { Oferta } from "../cartera/ficha";
import p from "../cartera/panel.module.css";
import { quienEs } from "../revision/datos";
import { Aviso } from "../revision/Partes";
import r from "../revision/revision.module.css";
import type { Comercial } from "./cargar";
import { enDolares, fecha, fechaYHora, lineas, type Operaciones } from "./datos";
import d from "./disponibilidad.module.css";
import { BotonDeImporte } from "./Operar";

type Nombres = ReadonlyMap<string, string>;

function Pares({ pares }: { pares: readonly (readonly [string, string])[] }) {
  return pares.map(([nombre, valor]) => (
    <div key={nombre} className={r.kv}>
      <span>{nombre}</span>
      <b>{valor}</b>
    </div>
  ));
}

function Historial({ operaciones, nombres }: { operaciones: Operaciones; nombres: Nombres }) {
  const lista = lineas(operaciones, nombres);
  return (
    <div className={p.box}>
      <h2>Historial comercial</h2>
      {lista.length > 0 ? (
        <ul className={r.hist}>
          {lista.map((l) => (
            <li key={l.clave}>
              <b>{l.hecho}</b>
              <small>{[l.quien, l.cuando].filter(Boolean).join(" · ")}</small>
            </li>
          ))}
        </ul>
      ) : (
        <p className={`${p.muted} ${p.small}`}>Todavía no tuvo reservas ni cierres.</p>
      )}
    </div>
  );
}

function ImportePrivado({ importes, nombres }: { importes: NonNullable<Comercial["importes"]>; nombres: Nombres }) {
  const ultimosPrimero = importes.historial.toReversed();
  const vigente = ultimosPrimero[0];
  return (
    <div className={p.box}>
      <h2>Importe de la venta</h2>
      <p className={d.importe}>{vigente ? enDolares(vigente.importe_usd) : "Pendiente"}</p>
      <p className={d.ayuda}>Privado: solo lo ve el encargado.</p>
      <BotonDeImporte
        cierre={{ id: importes.cierre_id, version: importes.version }}
        {...(vigente && { vigente: vigente.importe_usd })}
      />
      {ultimosPrimero.length > 0 && (
        <ul className={`${r.hist} ${d.importes}`}>
          {ultimosPrimero.map((v) => (
            <li key={v.numero}>
              <b>{enDolares(v.importe_usd)}</b>
              <small>
                {quienEs(v.actor_id, nombres)} · {fechaYHora(v.fecha)}
              </small>
              <q>{v.motivo}</q>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

const COMO_TERMINO: Record<string, string> = { vendida: "Vendida", alquilada: "Alquilada" };

/** Los cuadros del detalle: la reserva o el cierre, el importe privado, el origen y el historial. */
export function CuadrosComerciales({ comercial, nombres }: { comercial: Comercial; nombres: Nombres }) {
  const { operaciones, importes, origen } = comercial;
  const activa = operaciones?.reservas.find((x) => x.estado === "activa");
  const cierre = operaciones?.cierre;
  return (
    <>
      {activa && (
        <div className={p.box}>
          <h2>Reserva</h2>
          <Pares
            pares={[
              ["Reservó", quienEs(activa.responsable_id, nombres)],
              ["Desde", fechaYHora(activa.creado_en)],
            ]}
          />
          <p className={`${p.muted} ${p.small} ${r.nota}`}>
            No vence sola: sigue hasta que el encargado la libere o la cierre.
          </p>
        </div>
      )}
      {cierre && (
        <div className={p.box}>
          <h2>{cierre.tipo === "venta" ? "Venta" : "Alquiler"}</h2>
          <Pares
            pares={[
              ["Fecha", fecha(cierre.fecha)],
              ["Registró", quienEs(cierre.actor_id, nombres)],
            ]}
          />
        </div>
      )}
      {importes && <ImportePrivado importes={importes} nombres={nombres} />}
      {origen && (
        <div className={p.box}>
          <h2>Origen</h2>
          <Pares
            pares={[
              ["Referencia anterior", origen.referencia.toUpperCase()],
              ["Cómo terminó", COMO_TERMINO[origen.disponibilidad] ?? "Retirada"],
            ]}
          />
        </div>
      )}
      {operaciones && <Historial operaciones={operaciones} nombres={nombres} />}
    </>
  );
}

/** Lo que hay que saber antes de ofrecerla o de seguir. */
export function AvisosComerciales({
  oferta,
  encargado,
  origen,
}: {
  oferta: Oferta;
  encargado: boolean;
  origen: Comercial["origen"];
}): ReactNode {
  if (oferta.disponibilidad === "reservada") {
    if (!encargado) {
      const cierre = oferta.operacion === "venta" ? "la venta" : "el alquiler";
      return (
        <Aviso titulo="Está reservada: no la ofrezcas">
          <p>Solo el encargado puede liberar la reserva o registrar {cierre}.</p>
        </Aviso>
      );
    }
    if (oferta.visibilidad === "oculta") {
      return (
        <Aviso titulo="También está oculta">
          <p>No se ve en el sitio. Liberar la reserva o cerrarla no la vuelve a mostrar.</p>
        </Aviso>
      );
    }
  }
  if (origen && oferta.visibilidad === "borrador" && !oferta.revision_publica_id) {
    const sinPrecio = oferta.resumen?.precio?.modo === "pendiente";
    return (
      <Aviso titulo={`Copiada de ${origen.referencia.toUpperCase()}`} tono="bien">
        <p>
          {sinPrecio
            ? "Falta el precio y el permiso del propietario. Nadie la ve hasta que se apruebe."
            : "Nadie la ve hasta que se apruebe. El permiso del propietario se da de nuevo."}
        </p>
      </Aviso>
    );
  }
  return null;
}
