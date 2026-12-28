"use client";

import { Icono } from "../../../../cartera/Icono";
import estilos from "../../../../cartera/panel.module.css";

export default function Falla({ reset }: { reset: () => void }) {
  return (
    <div className={estilos.empty}>
      <p className={estilos.grande}>
        <Icono nombre="alerta" />
      </p>
      <h3>No pudimos cargar los datos</h3>
      <p className={estilos.conAire}>
        <button type="button" className={estilos.btn} onClick={reset}>
          Reintentar
        </button>
      </p>
    </div>
  );
}
