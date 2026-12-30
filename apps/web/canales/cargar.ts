/** Las bajas por canal de una propiedad, leídas en el servidor. */
import type { Api } from "../cartera/api";
import type { Baja } from "./datos";

/** Si no se pueden leer, la propiedad se muestra igual y lo dice. */
export async function bajasDe(api: Api, ofertaId: string): Promise<Baja[] | "sin_servicio"> {
  try {
    const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas/{ofertaId}/bajas", {
      ...api.opciones(),
      headers: { Authorization: api.autorizacion },
      params: { path: { agenciaId: api.agenciaId, ofertaId } },
    });
    return data ? data.items : "sin_servicio";
  } catch {
    return "sin_servicio";
  }
}
