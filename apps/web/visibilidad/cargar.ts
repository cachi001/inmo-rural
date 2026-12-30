/** Si se ve en el sitio, leído en el servidor. Al navegador no va ningún punto. */
import type { Api } from "../cartera/api";
import type { Oferta } from "../cartera/ficha";
import { vistaPrevia } from "../revision/api";
import type { Evento } from "../revision/datos";
import { ubicacionDe } from "../ubicacion/api";
import { barreraDe, type Situacion } from "./datos";

export async function situacionDe(api: Api, oferta: Oferta, eventos: readonly Evento[]): Promise<Situacion> {
  // Sin nada publicado se cuenta la ubicación del borrador.
  const revision = oferta.revision_publica_id ?? oferta.revision_trabajo_id;
  if (!revision) return {};
  const { lugar } = await ubicacionDe(api, oferta.id, revision);
  const precision = lugar.precision === "exacta" || lugar.punto_publico ? lugar.precision : undefined;
  const barrera = barreraDe(oferta, eventos, precision);
  const comun = { ...(precision && { precision }), ...(barrera && { barrera }) };
  if (precision !== "exacta") return comun;
  // `Oferta` no informa el vencimiento: lo dicen los faltantes de la vista previa.
  const previa = await vistaPrevia(api, oferta.id, revision);
  if (previa === "sin_servicio") return comun;
  return { ...comun, permiso: previa.faltantes.includes("permiso_precision") ? "vencido" : "vigente" };
}
