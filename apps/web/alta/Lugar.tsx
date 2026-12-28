"use client";

import { useEffect, useState } from "react";

import { Lista } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import type { Errores } from "../comun/validar";
import { type Lugar as Opcion, pedirLocalidades } from "./pedirLocalidades";

/** Provincia y localidad. Las localidades llegan de a una provincia. */
export function Lugar({
  provincias,
  provincia: inicial = "",
  localidad = "",
  localidades: precargadas,
  errores,
}: {
  provincias: readonly Opcion[];
  provincia?: string | undefined;
  localidad?: string | undefined;
  localidades?: readonly Opcion[] | undefined;
  errores: Errores;
}) {
  const [provincia, setProvincia] = useState(inicial);
  const [localidades, setLocalidades] = useState(precargadas);
  const [fallo, setFallo] = useState(false);
  const [vuelta, setVuelta] = useState(0);
  const faltan = provincia !== "" && !localidades;

  useEffect(() => {
    if (!faltan) return;
    const corte = new AbortController();
    pedirLocalidades(provincia, corte.signal).then(setLocalidades, () => {
      if (!corte.signal.aborted) setFallo(true);
    });
    return () => corte.abort();
  }, [faltan, provincia, vuelta]);

  return (
    <>
      <div className={estilos.dos}>
        <Lista
          etiqueta="Provincia"
          name="provincia_id"
          value={provincia}
          error={errores.provincia_id}
          onChange={(evento) => {
            setLocalidades(undefined);
            setFallo(false);
            setProvincia(evento.target.value);
          }}
        >
          <option value="">Elegí una provincia</option>
          {provincias.map(({ id, nombre }) => (
            <option key={id} value={id}>
              {nombre}
            </option>
          ))}
        </Lista>
        <Lista
          // Al cambiar la lista se descarta la localidad anterior.
          key={localidades ? provincia : "vacia"}
          etiqueta="Localidad"
          name="localidad_id"
          defaultValue={provincia === inicial ? localidad : ""}
          error={errores.localidad_id}
        >
          <option value="">
            {localidades ? "Elegí una localidad" : faltan && !fallo ? "Cargando…" : "Primero elegí la provincia"}
          </option>
          {localidades?.map(({ id, nombre }) => (
            <option key={id} value={id}>
              {nombre}
            </option>
          ))}
        </Lista>
      </div>
      {fallo && (
        <p className={estilos.rotulo} role="alert">
          No pudimos cargar las localidades.{" "}
          <button
            type="button"
            className={estilos.enlace}
            onClick={() => {
              setFallo(false);
              setVuelta(vuelta + 1);
            }}
          >
            Reintentar
          </button>
        </p>
      )}
    </>
  );
}
