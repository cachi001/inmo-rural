"use client";

import { useSelectedLayoutSegment } from "next/navigation";
import type { ReactNode } from "react";

import estilos from "./panel.module.css";

/** Los enlaces del menú. Saber en cuál se está lo resuelve el navegador. */
export function Seccion({
  href,
  segmento,
  children,
}: {
  href: string;
  /** El tramo de la dirección de la sección; las propiedades son todo lo demás. */
  segmento?: "usuarios" | "inmobiliaria";
  children: ReactNode;
}) {
  const actual = useSelectedLayoutSegment();
  const esta = segmento ? actual === segmento : actual !== "usuarios" && actual !== "inmobiliaria";
  return (
    <a className={estilos.it} href={href} aria-current={esta ? "page" : undefined}>
      {children}
    </a>
  );
}
