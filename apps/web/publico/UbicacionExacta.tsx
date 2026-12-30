"use client";

import { useEffect, useState } from "react";

import { Mapa } from "../ubicacion/Mapa";
import type { Ficha } from "./api";
import { coordenadasDe } from "./datos";
import x from "./exacta.module.css";

type Par = readonly [longitud: number, latitud: number];
const parDe = (punto: { coordinates: number[] } | undefined): Par | undefined => {
  const [longitud, latitud] = punto?.coordinates ?? [];
  return longitud === undefined || latitud === undefined ? undefined : [longitud, latitud];
};

/** Copia las coordenadas de la entrada. Si el navegador no deja, las muestra para copiarlas a mano. */
function CopiarCoordenadas({ texto }: { texto: string }) {
  const [estado, setEstado] = useState<"listo" | "copiado" | "fallo">("listo");
  useEffect(() => {
    if (estado !== "copiado") return;
    const reloj = setTimeout(() => setEstado("listo"), 2500);
    return () => clearTimeout(reloj);
  }, [estado]);
  const copiar = async () => {
    try {
      await navigator.clipboard.writeText(texto);
      setEstado("copiado");
    } catch {
      setEstado("fallo");
    }
  };
  if (estado === "fallo") {
    return (
      <input
        className={x.boton}
        readOnly
        value={texto}
        aria-label="Coordenadas para copiar"
        autoFocus
        onFocus={(e) => e.target.select()}
      />
    );
  }
  return (
    <button type="button" className={x.boton} onClick={() => void copiar()}>
      <span aria-live="polite">{estado === "copiado" ? "Coordenadas copiadas" : "Copiar coordenadas"}</span>
    </button>
  );
}

/** La API solo manda una exacta con el permiso vigente, y la entrada solo si se permitió mostrar cómo llegar. */
export function UbicacionExacta({ ficha }: { ficha: Pick<Ficha, "zona" | "ubicacion"> }) {
  const lugar = parDe(ficha.ubicacion?.punto);
  const entrada = parDe(ficha.ubicacion?.llegada);
  if (!lugar && !entrada) return null;
  return (
    <>
      <Mapa
        chico
        alPublico
        nombres={{ publico: "La propiedad", entrada: "La entrada" }}
        puntos={{ ...(lugar && { publico: lugar }), ...(entrada && { entrada }) }}
        sinMapa="El resto de la ficha se puede usar igual."
      />
      <p className={x.texto}>
        <b>{ficha.zona}</b> · Ubicación exacta, autorizada por el propietario.
        {!entrada && " Para saber cómo llegar, consultá a la inmobiliaria."}
      </p>
      {entrada && (
        <>
          <div className={x.entrada}>
            <span>
              <b>Entrada</b>
              <small>{coordenadasDe(entrada)}</small>
            </span>
            <CopiarCoordenadas texto={coordenadasDe(entrada)} />
          </div>
          {lugar && <p className={x.texto}>En el mapa: punto verde, la propiedad; punto blanco, la entrada.</p>}
        </>
      )}
    </>
  );
}
