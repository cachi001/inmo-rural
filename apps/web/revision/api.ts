/** Pedidos de la revisión a la API (E02_10, E02_11, E02_12, E02_14). El token no sale del servidor. */
import type { Api } from "../cartera/api";
import { type Accion, type Evento, type Permiso, type Respuesta, respuestaDe } from "./datos";

const encabezados = (api: Api) => ({ ...api.opciones(), headers: { Authorization: api.autorizacion } });

const camposDe = (cuerpo: unknown): string[] =>
  typeof cuerpo === "object" && cuerpo !== null && "campos" in cuerpo && Array.isArray(cuerpo.campos)
    ? cuerpo.campos.filter((c): c is string => typeof c === "string")
    : [];

/** Qué falta para publicar. Sin la regla RN08 la API responde 503: no se puede decir. */
export async function vistaPrevia(
  api: Api,
  ofertaId: string,
  revisionId: string,
  version?: number,
): Promise<{ faltantes: string[] } | "sin_servicio"> {
  const resultado = await api.cliente.GET(
    "/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/previa",
    { ...encabezados(api), params: { path: { agenciaId: api.agenciaId, ofertaId, revisionId } } },
  ).catch(() => undefined);
  if (!resultado) return "sin_servicio";
  const { data, response } = resultado;
  if (data) {
    if (version !== undefined && (data.version_oferta !== version || data.revision_id !== revisionId)) return "sin_servicio";
    return { faltantes: data.faltantes };
  }
  if (response.status >= 500 || response.status === 429) return "sin_servicio";
  throw new Error("La API no respondió la vista previa");
}

/** El historial editorial, del más nuevo al más viejo. */
export async function historial(api: Api, ofertaId: string, limite = 50): Promise<Evento[]> {
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas/{ofertaId}/publicaciones", {
    ...encabezados(api),
    params: { path: { agenciaId: api.agenciaId, ofertaId }, query: { limite } },
  });
  if (!data) throw new Error("La API no respondió el historial");
  return data.items;
}

/** Nombre de cada integrante por su membresía. Quien no puede ver el equipo ve el historial sin nombres. */
export async function nombres(api: Api): Promise<Map<string, string>> {
  const nombres = new Map<string, string>();
  let cursor: string | undefined;
  do {
    const { data } = await api.cliente.GET("/agencias/{agenciaId}/miembros", {
      ...encabezados(api),
      params: { path: { agenciaId: api.agenciaId }, query: { limite: 100, ...(cursor && { cursor }) } },
    });
    if (!data) return nombres;
    for (const m of data.items) nombres.set(m.id, m.nombre);
    cursor = data.siguiente;
  } while (cursor);
  return nombres;
}

export type Oferta = { id: string; version: number };

/** Enviar, aprobar, devolver o tomar el borrador. */
export async function decidir(
  api: Api,
  oferta: Oferta,
  revisionId: string,
  accion: Accion,
  motivo: string | undefined,
  clave: string,
): Promise<Respuesta> {
  const { response, error } = await api.cliente.POST("/agencias/{agenciaId}/ofertas/{ofertaId}/revision", {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, ofertaId: oferta.id },
      header: { "Idempotency-Key": clave, "X-Version-Esperada": oferta.version },
    },
    body: { revision_id: revisionId, accion, ...(motivo && { motivo }) },
  });
  return respuestaDe(response.status, camposDe(error));
}

/** El permiso del propietario sobre el borrador. */
export async function darPermiso(
  api: Api,
  oferta: Oferta,
  revisionId: string,
  permiso: Permiso,
  clave: string,
): Promise<Respuesta> {
  const { response, error } = await api.cliente.PUT(
    "/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/difusion",
    {
      ...encabezados(api),
      params: {
        path: { agenciaId: api.agenciaId, ofertaId: oferta.id, revisionId },
        header: { "Idempotency-Key": clave, "X-Version-Esperada": oferta.version },
      },
      body: permiso,
    },
  );
  return respuestaDe(response.status, camposDe(error));
}
