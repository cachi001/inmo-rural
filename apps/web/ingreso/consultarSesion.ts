import { type components, crearCliente } from "@inmorural/cliente";

export type Acceso = components["schemas"]["MiAcceso"];

export type Sesion =
  | { tipo: "accesos"; accesos: readonly Acceso[]; administra: boolean; persona: string }
  /** Falta elegir la contraseña propia: hasta entonces no se muestra nada más. */
  | { tipo: "clave-temporal"; estado: components["schemas"]["EstadoClaveTemporal"] }
  | { tipo: "sin-acceso" }
  | { tipo: "falla" };

/** Pregunta a la API qué puede ver esta persona. La web no decide permisos. */
export async function consultarSesion(
  base: string,
  token: string,
  pedir: typeof fetch = fetch,
): Promise<Sesion> {
  try {
    const { data, response } = await crearCliente(base).GET("/me", {
      headers: { Authorization: `Bearer ${token}` },
      cache: "no-store",
      signal: AbortSignal.timeout(5000),
      fetch: pedir,
    });
    if (response.status === 403) return { tipo: "sin-acceso" };
    if (!data) return { tipo: "falla" };
    if (data.clave_temporal) return { tipo: "clave-temporal", estado: data.clave_temporal };
    return data.accesos.length === 0 && !data.es_administrador
      ? { tipo: "sin-acceso" }
      : { tipo: "accesos", accesos: data.accesos, administra: data.es_administrador, persona: data.persona_id };
  } catch {
    return { tipo: "falla" };
  }
}
