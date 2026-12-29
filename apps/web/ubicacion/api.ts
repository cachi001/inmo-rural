/** Pedidos de la ubicación a la API (E03_01 y E03_02). El token no sale del servidor. */
import type { Api } from "../cartera/api";
import { diferencias, errorDe, type Lugar, marcasDe, type Resultado } from "./datos";

const RUTA = "/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}";
const encabezados = (api: Api) => ({ ...api.opciones(), headers: { Authorization: api.autorizacion } });

const camposDe = (cuerpo: unknown): string[] =>
  typeof cuerpo === "object" && cuerpo !== null && "campos" in cuerpo && Array.isArray(cuerpo.campos)
    ? cuerpo.campos.filter((c): c is string => typeof c === "string")
    : [];

export type Guardada = { lugar: Lugar; version: number };

/** El cliente lee cada par como una lista; el contrato asegura que son dos números. */
const leido = ({ lugar }: { lugar: unknown }): Lugar => lugar as Lugar;

export async function ubicacionDe(api: Api, ofertaId: string, revisionId: string): Promise<Guardada> {
  const { data } = await api.cliente.GET(`${RUTA}/ubicacion`, {
    ...encabezados(api),
    params: { path: { agenciaId: api.agenciaId, ofertaId, revisionId } },
  });
  if (!data) throw new Error("La API no respondió la ubicación");
  return { lugar: leido(data), version: data.version_oferta };
}

export async function guardar(
  api: Api,
  oferta: { id: string; version: number },
  revisionId: string,
  lugar: Lugar,
  clave: string,
  /** Solo el encargado confirma. Los demás no lo piden, y la API conserva lo confirmado si la entrada no cambió. */
  confirma: boolean,
): Promise<Resultado> {
  const { data, response, error } = await api.cliente.PUT(`${RUTA}/lugar`, {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, ofertaId: oferta.id, revisionId },
      header: { "Idempotency-Key": clave, "X-Version-Esperada": oferta.version },
    },
    body: confirma ? lugar : { ...lugar, confirmar_entrada: false },
  });
  if (data) return { tipo: "guardada", version: data.version_oferta, lugar: leido(data) };
  if (response.status !== 409) return errorDe(response.status, camposDe(error));

  const actual = await ubicacionDe(api, oferta.id, revisionId);
  // Un guardado propio cuya respuesta se perdió no es «otra persona».
  const igual = diferencias(marcasDe(actual.lugar), marcasDe(lugar)).length === 0;
  return { tipo: igual ? "guardada" : "conflicto", ...actual };
}
