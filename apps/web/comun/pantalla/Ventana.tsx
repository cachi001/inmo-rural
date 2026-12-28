"use client";

import { type ReactNode, useEffect, useRef } from "react";

import estilos from "./pantalla.module.css";

/** Ventana emergente. No se cierra al tocar afuera, para no perder lo escrito. */
export function Ventana({
  titulo,
  alCerrar,
  children,
}: {
  titulo: string;
  alCerrar: () => void;
  children: ReactNode;
}) {
  const ventana = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    const actual = ventana.current;
    if (!actual || actual.open) return;
    if (typeof actual.showModal === "function") actual.showModal();
    else actual.setAttribute("open", "");
  }, []);
  return (
    <dialog
      ref={ventana}
      className={estilos.ventana}
      aria-label={titulo}
      onCancel={(evento) => {
        evento.preventDefault();
        alCerrar();
      }}
    >
      <header>
        <h2>{titulo}</h2>
        <button type="button" aria-label="Cerrar" onClick={alCerrar}>
          ✕
        </button>
      </header>
      <div>{children}</div>
    </dialog>
  );
}
