/** Lo que necesitan las pantallas de la revisión, leído en el servidor. */
import type { Api } from "../cartera/api";
import { historial, nombres } from "./api";
import { type Evento, type Linea, lineas, quienEs } from "./datos";

export type Publicacion = {
  eventos: Evento[];
  lineas: Linea[];
  nombres: Map<string, string>;
};

export async function publicacion(api: Api, ofertaId: string): Promise<Publicacion> {
  const [eventos, conocidos] = await Promise.all([historial(api, ofertaId), nombres(api)]);
  return { eventos, lineas: lineas(eventos, conocidos), nombres: conocidos };
}

/** Quién hizo por última vez esa acción sobre la revisión, y con qué motivo. */
export function ultimo(
  { eventos, nombres }: Publicacion,
  accion: Evento["accion"],
  revisionId?: string,
): { quien: string; motivo?: string } | undefined {
  const evento = eventos.find((e) => e.accion === accion && (!revisionId || e.revision_id === revisionId));
  return evento && { quien: quienEs(evento.actor_id, nombres), ...(evento.motivo && { motivo: evento.motivo }) };
}
