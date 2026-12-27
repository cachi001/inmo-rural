import { tipoDeError } from "../comun/permitidos";
import { registro } from "../comun/registro";
import { cabecerasDeTraza } from "../comun/telemetria";

export type EstadoDelServicio = "disponible" | "no-disponible";

const ESPERA_MAXIMA_MS = 4000;

function esListo(cuerpo: unknown): boolean {
  return (
    typeof cuerpo === "object" &&
    cuerpo !== null &&
    "estado" in cuerpo &&
    cuerpo.estado === "listo"
  );
}

/** Lee el estado real. Ante cualquier duda, informa que no está disponible. */
export async function consultarEstado(
  api: string,
  esperaMs = ESPERA_MAXIMA_MS,
): Promise<EstadoDelServicio> {
  try {
    const respuesta = await fetch(`${api}/salud/listo`, {
      cache: "no-store",
      headers: cabecerasDeTraza(),
      signal: AbortSignal.timeout(esperaMs),
    });
    if (!respuesta.ok) return "no-disponible";
    const cuerpo: unknown = await respuesta.json();
    return esListo(cuerpo) ? "disponible" : "no-disponible";
  } catch (error) {
    registro.warn("La API no responde", { "error.type": tipoDeError(error) });
    return "no-disponible";
  }
}
