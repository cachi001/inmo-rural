"use client";

import { Icono } from "../../../../cartera/Icono";
import estilos from "../../../../cartera/panel.module.css";

/** `retry` vuelve a pedir los datos al servidor; `reset` solo redibujaría el error. */
export default function Falla({ retry }: { retry: () => void }) {
  return (
    <div className={estilos.empty}>
      <p className={estilos.grande}>
        <Icono nombre="alerta" />
      </p>
      <h3>No pudimos cargar los datos</h3>
      <p className={estilos.conAire}>
        <button type="button" className={estilos.btn} onClick={() => retry()}>
          Reintentar
        </button>
      </p>
    </div>
  );
}
