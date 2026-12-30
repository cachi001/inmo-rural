"use client";

import { type ReactNode, useEffect, useRef } from "react";

import p from "../cartera/panel.module.css";
import r from "../revision/revision.module.css";
import d from "./disponibilidad.module.css";

/** Una ventana con un formulario: centrada en la computadora y desde abajo en el celular. */
export function Ventana({
  titulo,
  texto,
  boton,
  peligro,
  apagado,
  soloCerrar,
  ocupado,
  error,
  children,
  alConfirmar,
  alCerrar,
}: {
  titulo: string;
  texto: string;
  boton: string;
  peligro?: true;
  apagado?: boolean;
  /** Un aviso: el único botón cierra. */
  soloCerrar?: true;
  ocupado: boolean;
  /** Lo que no es de un campo. */
  error?: ReactNode;
  children?: ReactNode;
  alConfirmar: () => void;
  alCerrar: () => void;
}) {
  const ventana = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    const actual = ventana.current;
    if (actual && !actual.open) actual.showModal();
  }, []);
  return (
    <dialog
      ref={ventana}
      className={`${r.hoja} ${d.ventana}`}
      aria-labelledby="titulo-ventana"
      aria-describedby="texto-ventana"
      onCancel={(evento) => {
        evento.preventDefault();
        if (!ocupado) alCerrar();
      }}
      // Con varios Escape seguidos el navegador la cierra igual: si hay un pedido en curso, se vuelve a abrir.
      onClose={() => {
        if (ocupado) ventana.current?.showModal();
        else alCerrar();
      }}
    >
      <form
        noValidate
        onSubmit={(evento) => {
          evento.preventDefault();
          if (!ocupado && !apagado) alConfirmar();
        }}
      >
        <h2 id="titulo-ventana">{titulo}</h2>
        <p id="texto-ventana" className={`${p.muted} ${p.small}`}>
          {texto}
        </p>
        {children}
        {error && (
          <p className={r.error} role="alert">
            {error}
          </p>
        )}
        <div className={r.pie}>
          {!soloCerrar && (
            <button type="button" className={`${p.btn} ${p.sec}`} disabled={ocupado} onClick={alCerrar}>
              Cancelar
            </button>
          )}
          <button type="submit" className={`${p.btn} ${peligro ? r.peligro : ""}`} disabled={ocupado || apagado}>
            {ocupado ? "Un momento…" : boton}
          </button>
        </div>
      </form>
    </dialog>
  );
}

/** Un campo con su ayuda y su error, enlazados para quien usa lector de pantalla. */
export function Campo({
  id,
  rotulo,
  ayuda,
  error,
  children,
}: {
  id: string;
  rotulo: string;
  ayuda?: string | undefined;
  error?: string | undefined;
  children: (atributos: { id: string; "aria-invalid"?: true; "aria-describedby"?: string }) => ReactNode;
}) {
  const descrito = [error && `${id}-error`, ayuda && `${id}-ayuda`].filter(Boolean).join(" ");
  return (
    <div className={r.campo}>
      <label htmlFor={id}>{rotulo}</label>
      {children({ id, ...(error && { "aria-invalid": true }), ...(descrito && { "aria-describedby": descrito }) })}
      {error && (
        <p id={`${id}-error`} className={r.error} role="alert">
          {error}
        </p>
      )}
      {ayuda && (
        <p id={`${id}-ayuda`} className={d.ayuda}>
          {ayuda}
        </p>
      )}
    </div>
  );
}
