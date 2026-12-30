/** El pedido de E02_13. El token no sale del servidor. */
import type { Api } from "../cartera/api";
import { falloDe, type Sobre } from "../disponibilidad/api";
import type { Respuesta } from "../disponibilidad/datos";
import { type Accion, respuestaDe } from "./datos";

export async function cambiar(
  api: Api,
  oferta: Sobre,
  accion: Accion,
  motivo: string,
  clave: string,
): Promise<Respuesta> {
  const { response, error } = await api.cliente.POST("/agencias/{agenciaId}/ofertas/{ofertaId}/visibilidad", {
    ...api.opciones(),
    headers: { Authorization: api.autorizacion },
    params: {
      path: { agenciaId: api.agenciaId, ofertaId: oferta.id },
      header: { "Idempotency-Key": clave, "X-Version-Esperada": oferta.version },
    },
    body: { accion, motivo },
  });
  return respuestaDe(accion, response.status, falloDe(error));
}
