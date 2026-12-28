"use client";

import { useRef, useState } from "react";

import { crearIntentos, intentar, type Intento, type Intentos } from "./intento";
import type { Fallo, Resultado } from "./resultado";

/** Un envío por vez. No guarda la respuesta: puede traer una contraseña. */
export function useEnvio<C, T>(enviar: (cuerpo: C, intento: Intento) => Promise<Resultado<T>>): {
  ocupado: boolean;
  fallo: Fallo | undefined;
  mandar: (cuerpo: C) => Promise<Resultado<T> | undefined>;
} {
  const [ocupado, setOcupado] = useState(false);
  const [fallo, setFallo] = useState<Fallo>();
  const intentos = useRef<Intentos>(undefined);
  const enCurso = useRef(false);

  const mandar = async (cuerpo: C) => {
    if (enCurso.current) return undefined;
    enCurso.current = true;
    setOcupado(true);
    setFallo(undefined);
    intentos.current ??= crearIntentos();
    const resultado = await intentar(intentos.current, cuerpo, enviar);
    enCurso.current = false;
    setOcupado(false);
    if (!resultado.bien) setFallo(resultado.fallo);
    return resultado;
  };

  return { ocupado, fallo, mandar };
}
