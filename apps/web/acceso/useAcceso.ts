"use client";

import { useEffect, useState } from "react";
import { flushSync } from "react-dom";

import { type Acceso, alDejarLaPagina, YA_ENTREGADA } from "./olvidar";

/**
 * Guarda la contraseña temporal solo en la memoria de esta pantalla. No va a la dirección,
 * al almacenamiento del navegador, al historial ni a los registros.
 */
export function useAcceso(): [Acceso | undefined, (acceso: Acceso) => void] {
  const [acceso, setAcceso] = useState<Acceso>();
  const visible = acceso?.tipo === "clave_temporal";
  useEffect(() => {
    if (!visible) return;
    // Sin esperar: la página puede quedar congelada apenas termina el aviso.
    return alDejarLaPagina(() => flushSync(() => setAcceso(YA_ENTREGADA)));
  }, [visible]);
  return [acceso, setAcceso];
}
