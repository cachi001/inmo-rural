import type { Fallo, Resultado } from "./resultado";

/** Identifica un intento. Se repite tal cual en cada reintento. */
export type Intento = {
  /** Va en `Idempotency-Key`. */
  clave: string;
  /** Identificador propuesto para lo que se crea. */
  id: string;
};

export type Intentos = {
  para: (cuerpo: unknown) => Intento;
  cerrar: () => void;
};

/** Con estas respuestas el pedido no terminó, así que se puede repetir con la misma clave. */
const SIN_RESOLVER: readonly Fallo["estado"][] = [401, 429, 503];

/** Mantiene la clave mientras no cambie lo que se manda. */
export function crearIntentos(nuevo: () => string = () => crypto.randomUUID()): Intentos {
  let actual: { huella: string; intento: Intento } | undefined;
  return {
    para(cuerpo) {
      const huella = JSON.stringify(cuerpo) ?? "";
      if (actual?.huella !== huella) actual = { huella, intento: { clave: nuevo(), id: nuevo() } };
      return actual.intento;
    },
    cerrar() {
      actual = undefined;
    },
  };
}

export async function intentar<C, T>(
  intentos: Intentos,
  cuerpo: C,
  enviar: (cuerpo: C, intento: Intento) => Promise<Resultado<T>>,
): Promise<Resultado<T>> {
  const resultado = await enviar(cuerpo, intentos.para(cuerpo));
  if (resultado.bien || !SIN_RESOLVER.includes(resultado.fallo.estado)) intentos.cerrar();
  return resultado;
}
