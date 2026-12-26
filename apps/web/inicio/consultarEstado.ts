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
      signal: AbortSignal.timeout(esperaMs),
    });
    if (!respuesta.ok) return "no-disponible";
    const cuerpo: unknown = await respuesta.json();
    return esListo(cuerpo) ? "disponible" : "no-disponible";
  } catch {
    return "no-disponible";
  }
}
