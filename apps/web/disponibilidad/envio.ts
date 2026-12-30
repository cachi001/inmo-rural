/** Mandar lo que se confirma en una ventana, sin hacerlo dos veces. */
import { useState } from "react";

import type { Intentos } from "../comun/intento";
import type { Sobre } from "./api";
import type { Campo, Operacion, Respuesta } from "./datos";

export type Contexto = {
  slug: string;
  oferta: Sobre & { referencia: string; operacion: Operacion; disponibilidad: string; visibilidad: string };
  nombre: string;
  encargado: boolean;
  /** La reserva activa, si la hay, y quién la hizo. */
  reservaId?: string;
  reservo?: string;
  /** Hay una revisión abierta: al cerrar ya no se puede publicar. */
  sinAprobar?: boolean;
};

/** Viven en <Operar>, no en la ventana: cancelar después de un corte no pierde la clave. */
export type Envio = { intentos: () => Intentos; alResponder: (respuesta: Respuesta) => void; alDudar: () => void };
export type DeVentana = { contexto: Contexto; envio: Envio; alCerrar: () => void };

/** Repite la clave mientras el pedido no se resolvió; si cambia lo que se manda, usa otra. */
export function usarEnvio({ intentos, alResponder, alDudar }: Envio) {
  const [ocupado, setOcupado] = useState(false);
  const [fallo, setFallo] = useState<Extract<Respuesta, { tipo: "error" }>>();
  const enviar = async (cuerpo: unknown, pedir: (clave: string) => Promise<Respuesta>) => {
    setOcupado(true);
    setFallo(undefined);
    let r: Respuesta;
    try {
      r = await pedir(intentos().para(cuerpo).clave);
    } catch {
      // Un corte de red: no se sabe si llegó, así que se reintenta con la misma clave.
      r = { tipo: "error", mensaje: "No pudimos confirmar el cambio. Reintentá: no se va a repetir.", repetible: true };
    }
    setOcupado(false);
    if (r.tipo === "error" && r.repetible) alDudar();
    else intentos().cerrar();
    if (r.tipo === "error") setFallo(r);
    else alResponder(r);
  };
  const de = (campo: Campo) => (fallo?.campo === campo ? fallo.mensaje : undefined);
  /** Al corregir un campo, su error deja de valer. */
  const alCambiar = (cambiar: (valor: string) => void) => (evento: { target: { value: string } }) => {
    // Lo que no depende de lo escrito no se arregla escribiendo.
    if (!fallo?.definitivo) setFallo(undefined);
    cambiar(evento.target.value);
  };
  return { ocupado, enviar, de, alCambiar, fallo, general: fallo?.campo ? undefined : fallo?.mensaje };
}
