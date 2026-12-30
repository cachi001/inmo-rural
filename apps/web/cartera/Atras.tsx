"use client";

import Link from "next/link";
import { useSelectedLayoutSegments } from "next/navigation";

import { Icono } from "./Icono";
import estilos from "./panel.module.css";

/** Secciones sin un «Volver» propio. Las demás pantallas traen el suyo. */
const SECCIONES = new Set(["respuesta", "por-aprobar", "usuarios", "inmobiliaria", "canales"]);

export function Atras({ base }: { base: string }) {
  const [seccion, ...resto] = useSelectedLayoutSegments();
  if (!seccion || resto.length > 0 || !SECCIONES.has(seccion)) return null;
  return (
    <Link className={estilos.atras} href={base}>
      <Icono nombre="volver" /> Volver a Propiedades
    </Link>
  );
}
