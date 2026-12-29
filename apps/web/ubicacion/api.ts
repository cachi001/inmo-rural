/** Pedidos de la ubicación y la parcela a la API (E03_01 a E03_03). El token no sale del servidor. */
import type { Api } from "../cartera/api";
import type { Parcela } from "./contorno";
import { diferencias, errorDe, type Leida, type Lugar, marcasLeidas, type Resultado } from "./datos";

const RUTA = "/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}";
const encabezados = (api: Api) => ({ ...api.opciones(), headers: { Authorization: api.autorizacion } });

const camposDe = (cuerpo: unknown): string[] =>
  typeof cuerpo === "object" && cuerpo !== null && "campos" in cuerpo && Array.isArray(cuerpo.campos)
    ? cuerpo.campos.filter((c): c is string => typeof c === "string")
    : [];

export type Guardada = Leida & { version: number };

type Respuesta = { lugar: unknown; parcela?: unknown; area_calculada_m2?: string; version_oferta: number };
/** El cliente lee cada par como una lista; el contrato asegura que son dos números. */
const leida = ({ lugar, parcela, area_calculada_m2, version_oferta }: Respuesta): Guardada => ({
  lugar: lugar as Lugar,
  version: version_oferta,
  ...(parcela ? { parcela: parcela as Parcela } : {}),
  ...(area_calculada_m2 && { area: area_calculada_m2 }),
});

export async function ubicacionDe(api: Api, ofertaId: string, revisionId: string): Promise<Guardada> {
  const { data } = await api.cliente.GET(`${RUTA}/ubicacion`, {
    ...encabezados(api),
    params: { path: { agenciaId: api.agenciaId, ofertaId, revisionId } },
  });
  if (!data) throw new Error("La API no respondió la ubicación");
  return leida(data);
}

export async function guardar(
  api: Api,
  oferta: { id: string; version: number },
  revisionId: string,
  lugar: Lugar,
  clave: string,
  /** Solo el encargado confirma. Los demás no lo piden, y la API conserva lo confirmado si la entrada no cambió. */
  confirma: boolean,
  /** Solo si cambió: el contorno y la confirmación van en otro pedido, sobre la versión que deja el primero. */
  parcela?: { datos: Parcela; clave: string },
): Promise<Resultado> {
  const mio: Leida = { lugar, ...(parcela && { parcela: parcela.datos }) };
  const { data, response, error } = await api.cliente.PUT(`${RUTA}/lugar`, {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, ofertaId: oferta.id, revisionId },
      header: { "Idempotency-Key": clave, "X-Version-Esperada": oferta.version },
    },
    body: confirma ? lugar : { ...lugar, confirmar_entrada: false },
  });
  if (data) {
    const puntos = leida(data);
    if (!parcela) return { tipo: "guardada", ...puntos };
    const datos = confirma ? parcela.datos : { ...parcela.datos, confirmar_fraccion: false };
    return guardarParcela(api, oferta.id, revisionId, puntos, { ...parcela, datos }, mio);
  }
  if (response.status !== 409) return errorDe(response.status, camposDe(error));
  return comparar(api, oferta.id, revisionId, mio);
}

async function guardarParcela(
  api: Api,
  ofertaId: string,
  revisionId: string,
  puntos: Guardada,
  parcela: { datos: Parcela; clave: string },
  mio: Leida,
): Promise<Resultado> {
  let estado: number;
  let campos: string[];
  try {
    const { data, response, error } = await api.cliente.PUT(`${RUTA}/parcela`, {
      ...encabezados(api),
      params: {
        path: { agenciaId: api.agenciaId, ofertaId, revisionId },
        header: { "Idempotency-Key": parcela.clave, "X-Version-Esperada": puntos.version },
      },
      body: parcela.datos,
    });
    if (data) return { tipo: "guardada", ...leida(data) };
    estado = response.status;
    campos = camposDe(error);
  } catch {
    // Se cortó: los puntos ya están guardados y de la parcela no se sabe.
    estado = 0;
    campos = [];
  }
  if (estado === 409) return comparar(api, ofertaId, revisionId, mio);
  const fallo = errorDe(estado, campos);
  return fallo.tipo === "error" ? { ...fallo, avance: puntos } : fallo;
}

/** Un guardado propio cuya respuesta se perdió no es «otra persona». */
async function comparar(api: Api, ofertaId: string, revisionId: string, mio: Leida): Promise<Resultado> {
  const actual = await ubicacionDe(api, ofertaId, revisionId);
  const sinCambios = mio.parcela ? mio : { ...actual, lugar: mio.lugar };
  const igual = diferencias(marcasLeidas(actual), marcasLeidas(sinCambios)).length === 0;
  return { tipo: igual ? "guardada" : "conflicto", ...actual };
}
