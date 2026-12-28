import type { Api, Resultado } from "../comun/resultado";

export type Cambio =
  | { tipo: "cambiada" }
  /** La respuesta se perdió: puede haber quedado la nueva o la temporal. */
  | { tipo: "sin-confirmar" }
  /** La sesión ya no pide un cambio, o la temporal venció. */
  | { tipo: "volver-a-mirar" }
  | { tipo: "no-admitida" }
  | { tipo: "reintentar"; espera: boolean };

/** Cambia la contraseña. Ante la duda consulta la sesión, como pide el contrato. */
export async function cambiarClave(api: Api, clave: string): Promise<Cambio> {
  const resultado: Resultado<unknown> = await api((cliente, comunes) =>
    cliente.PUT("/me/clave", { ...comunes, body: { clave } }),
  );
  if (resultado.bien) return { tipo: "cambiada" };
  switch (resultado.fallo.estado) {
    case 400:
    case 422:
      return { tipo: "no-admitida" };
    case 403:
    case 404:
    case 409:
      return { tipo: "volver-a-mirar" };
    case 429:
      return { tipo: "reintentar", espera: true };
    case 401:
      return { tipo: "sin-confirmar" };
    case 503: {
      const sesion = await api((cliente, comunes) => cliente.GET("/me", comunes));
      if (sesion.bien) return sesion.datos.clave_temporal ? { tipo: "reintentar", espera: false } : { tipo: "cambiada" };
      // El cambio cierra todas las sesiones: sin sesión, lo más probable es que se haya hecho.
      return sesion.fallo.estado === 401
        ? { tipo: "sin-confirmar" }
        : { tipo: "reintentar", espera: false };
    }
  }
}

/** Lo que falla antes de mandar nada. */
export function errorDeClave(clave: string, repetida: string): { clave?: string; repetida?: string } {
  if (clave.length < 15) return { clave: "Usá 15 caracteres como mínimo." };
  if (clave.length > 72) return { clave: "Usá 72 caracteres como máximo." };
  return clave === repetida ? {} : { repetida: "Las contraseñas no coinciden." };
}
