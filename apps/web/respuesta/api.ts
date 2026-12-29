/** Pedidos de la respuesta a la API (E04_04 y E04_06). El token no sale del servidor. */
import type { Api } from "../cartera/api";
import { type AlCopiar, type AlPreparar, alCopiar, alPreparar } from "./datos";

const encabezados = (api: Api) => ({ ...api.opciones(), headers: { Authorization: api.autorizacion } });

export async function preparar(api: Api, ofertaId: string, versionOferta: number, clave: string): Promise<AlPreparar> {
  const { data, response } = await api.cliente.POST("/agencias/{agenciaId}/preparaciones", {
    ...encabezados(api),
    params: { path: { agenciaId: api.agenciaId }, header: { "Idempotency-Key": clave } },
    body: { oferta_id: ofertaId, version_oferta: versionOferta },
  });
  const cuerpo =
    data?.texto && data.url
      ? { id: data.id, version: data.version, texto: data.texto, url: data.url, vence_en: data.vence_en }
      : undefined;
  return alPreparar(response.status, cuerpo);
}

export async function copiar(api: Api, preparacionId: string, version: number, clave: string): Promise<AlCopiar> {
  const { data, response } = await api.cliente.POST("/agencias/{agenciaId}/preparaciones/{preparacionId}/salida", {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, preparacionId },
      header: { "Idempotency-Key": clave, "X-Version-Esperada": version },
    },
    body: { accion: "copiar" },
  });
  return alCopiar(response.status, data);
}
