"use client";

import { useSelectedLayoutSegment } from "next/navigation";
import type { ReactNode } from "react";

import estilos from "./panel.module.css";

const SEGMENTOS = ["usuarios", "inmobiliaria", "por-aprobar", "respuesta", "canales"] as const;

/** Los enlaces del menú. Saber en cuál se está lo resuelve el navegador. */
export function Seccion({
  href,
  segmento,
  children,
}: {
  href: string;
  /** El tramo de la dirección de la sección; las propiedades son todo lo demás. */
  segmento?: (typeof SEGMENTOS)[number];
  children: ReactNode;
}) {
  const actual = useSelectedLayoutSegment();
  const esta = segmento ? actual === segmento : !SEGMENTOS.some((s) => s === actual);
  return (
    <a className={estilos.it} href={href} aria-current={esta ? "page" : undefined}>
      {children}
    </a>
  );
}
