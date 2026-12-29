"use client";

import { useEffect, useState } from "react";
import { flushSync } from "react-dom";

/** Copia el enlace público. Si el navegador no deja, lo muestra para copiarlo a mano. */
export function CopiarEnlace({ url }: { url: string }) {
  const [estado, setEstado] = useState<"listo" | "copiado" | "fallo">("listo");
  useEffect(() => {
    if (estado !== "copiado") return;
    const reloj = setTimeout(() => setEstado("listo"), 2500);
    return () => clearTimeout(reloj);
  }, [estado]);
  const copiar = async () => {
    try {
      await navigator.clipboard.writeText(url);
      setEstado("copiado");
    } catch {
      setEstado("fallo");
    }
  };
  if (estado === "fallo") {
    return <input className="btn" readOnly value={url} aria-label="Enlace para copiar" autoFocus onFocus={(e) => e.target.select()} />;
  }
  return (
    <button type="button" className="btn" onClick={copiar}>
      <span aria-live="polite">{estado === "copiado" ? "Enlace copiado" : "Copiar enlace"}</span>
    </button>
  );
}

export function Imprimir({ texto = "Imprimir", principal = false }: { texto?: string; principal?: boolean }) {
  return (
    <button type="button" className={principal ? "btn primary" : "btn"} onClick={() => window.print()}>
      {texto}
    </button>
  );
}

const DIA = new Intl.DateTimeFormat("es-AR", {
  day: "2-digit",
  month: "2-digit",
  year: "numeric",
  timeZone: "America/Argentina/Buenos_Aires",
});

/** El día en que se imprime, aunque la ficha haya quedado abierta desde antes. */
export function FechaDeImpresion({ abierta }: { abierta: string }) {
  const [fecha, setFecha] = useState(abierta);
  useEffect(() => {
    const alImprimir = () => flushSync(() => setFecha(new Date().toISOString()));
    window.addEventListener("beforeprint", alImprimir);
    return () => window.removeEventListener("beforeprint", alImprimir);
  }, []);
  return DIA.format(new Date(fecha));
}
