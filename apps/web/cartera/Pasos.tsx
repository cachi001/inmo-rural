"use client";

import Link from "next/link";
import { useState } from "react";

import { Icono } from "./Icono";
import estilos from "./panel.module.css";

export const SECCIONES = [
  ["Datos", "datos", "editar"],
  ["Ubicación", "lugar", "ubicacion"],
  ["Fotos", "foto", "fotos"],
  ["Revisión", "tilde", "revision"],
] as const;

/** Las secciones de la propiedad. Con cambios a medio guardar, avisa antes de salir. */
export function Pasos({
  actual,
  base,
  cambiado,
}: {
  actual: "Datos" | "Ubicación" | "Fotos";
  /** La dirección de la propiedad. Sin ella todavía no se guardó: no hay otra sección para abrir. */
  base: string | undefined;
  cambiado: boolean;
}) {
  const [destino, setDestino] = useState<string>();
  return (
    <>
      <nav className={estilos.pasos} aria-label="Secciones de la propiedad">
        {SECCIONES.map(([nombre, icono, tramo]) => {
          const contenido = (
            <>
              <Icono nombre={icono} />
              {nombre}
            </>
          );
          if (nombre === actual) {
            return (
              <span key={nombre} aria-current="step">
                {contenido}
              </span>
            );
          }
          if (!base || !tramo) {
            return (
              <span key={nombre} aria-disabled>
                {contenido}
                <small>{tramo ? "Al guardar" : "Pronto"}</small>
              </span>
            );
          }
          const href = `${base}/${tramo}`;
          return (
            <Link
              key={nombre}
              href={href}
              onClick={(evento) => {
                if (!cambiado) return;
                evento.preventDefault();
                setDestino(href);
              }}
            >
              {contenido}
            </Link>
          );
        })}
      </nav>
      {destino && cambiado && (
        <div className={`${estilos.alerta} ${estilos.aviso}`} role="alert">
          <h2>
            <Icono nombre="alerta" /> Hay cambios sin guardar
          </h2>
          <p>Si cambiás de sección se pierden, y la revisión muestra lo último guardado. Guardá antes de seguir.</p>
          <p className={estilos.conAire}>
            <Link className={`${estilos.btn} ${estilos.sec}`} href={destino}>
              Ir sin guardar
            </Link>
          </p>
        </div>
      )}
    </>
  );
}
