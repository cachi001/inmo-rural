/** Pedidos de las fotos a la API (E07_01 a E07_05 y E02_08). El token no sale del servidor. */
import type { Api } from "../cartera/api";
import type { Edicion } from "../cartera/ficha";
import { type AccionDePermiso, type Archivo, esFotoRecibida, mensajeDe, type Respuesta } from "./datos";

const encabezados = (api: Api) => ({ ...api.opciones(), headers: { Authorization: api.autorizacion } });

const camposDe = (cuerpo: unknown): string[] =>
  typeof cuerpo === "object" && cuerpo !== null && "campos" in cuerpo && Array.isArray(cuerpo.campos)
    ? cuerpo.campos.filter((c): c is string => typeof c === "string")
    : [];

/** Un listado sin la marca de recepción (API anterior) no acredita ninguna subida. */
export async function recepcionDe(api: Api, revision: string, clave: string): Promise<Archivo | null> {
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/archivos", {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId },
      header: { "X-Revision-Id": revision, "Idempotency-Key": clave },
    },
  });
  if (data?.recepcion_verificada !== true || data.siguiente !== undefined
      || !Array.isArray(data.items) || data.items.length > 1
      || (data.items.length === 1 && !esFotoRecibida(data.items[0]))) {
    throw new Error("La API no confirmó la consulta de recepción");
  }
  return data.items[0] ?? null;
}

/** Incluye las revisiones anteriores de la misma oferta, también al cambiar de página. */
export async function archivosDe(api: Api, ofertaId: string): Promise<Archivo[]> {
  const archivos: Archivo[] = [];
  const recorridos = new Set<string>();
  let cursor: string | undefined;
  do {
    const { data } = await api.cliente.GET("/agencias/{agenciaId}/archivos", {
      ...encabezados(api),
      params: { path: { agenciaId: api.agenciaId }, query: { ofertaId, limite: 100, ...(cursor && { cursor }) } },
    });
    if (!data) throw new Error("La API no respondió las fotos");
    archivos.push(...data.items);
    cursor = data.siguiente;
    if (cursor) {
      if (recorridos.has(cursor)) throw new Error("La API repitió una página de fotos");
      recorridos.add(cursor);
    }
  } while (cursor);
  return archivos;
}

/** Una foto elegida que ya no está en la lista (E07_03), para mostrar su estado. */
export async function archivo(api: Api, archivoId: string): Promise<Archivo | undefined> {
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/archivos/{archivoId}", {
    ...encabezados(api),
    params: { path: { agenciaId: api.agenciaId, archivoId } },
  });
  return data;
}

/** Guarda el borrador con las mismas datos y estas fotos, en este orden. */
export async function guardarFotos(
  api: Api,
  oferta: { id: string; version: number },
  contenido: Edicion,
  fotos: readonly string[],
  clave: string,
): Promise<Respuesta> {
  const { data, response, error } = await api.cliente.PUT("/agencias/{agenciaId}/ofertas/{ofertaId}/borrador", {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, ofertaId: oferta.id },
      header: { "Idempotency-Key": clave, "X-Version-Esperada": oferta.version },
    },
    body: { ...contenido, fotos: [...fotos] },
  });
  if (data) return { tipo: "hecho", version: data.version_oferta };
  return mensajeDe(response.status, camposDe(error));
}

export async function darPermiso(
  api: Api,
  foto: { id: string; version: number },
  accion: AccionDePermiso,
  evidencia: string,
  clave: string,
): Promise<Respuesta> {
  const { data, response, error } = await api.cliente.POST("/agencias/{agenciaId}/archivos/{archivoId}/permiso", {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, archivoId: foto.id },
      header: { "Idempotency-Key": clave, "X-Version-Esperada": foto.version },
    },
    body: { accion, evidencia },
  });
  if (data) return { tipo: "hecho", version: data.version };
  return mensajeDe(response.status, camposDe(error));
}

/** La copia depurada, tal como la entrega la API (E07_04). Nunca el original. */
export async function copia(base: string, token: string, agenciaId: string, archivoId: string): Promise<Response> {
  return fetch(`${base}/api/v1/agencias/${agenciaId}/archivos/${archivoId}/contenido`, {
    headers: { Authorization: `Bearer ${token}` },
    cache: "no-store",
    redirect: "error",
    signal: AbortSignal.timeout(8000),
  });
}

/** Sube una foto al borrador (E07_01). El cuerpo pasa tal cual, sin leerlo. */
export async function subir(
  base: string,
  token: string,
  agenciaId: string,
  pedido: { tipo: string; revisionId: string; clave: string; nombre?: string; cuerpo: ReadableStream<Uint8Array> },
): Promise<Response> {
  return fetch(`${base}/api/v1/agencias/${agenciaId}/archivos`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
      "Content-Type": pedido.tipo,
      "Idempotency-Key": pedido.clave,
      "X-Revision-Id": pedido.revisionId,
      ...(pedido.nombre !== undefined && { "X-Nombre-Archivo": pedido.nombre }),
    },
    body: pedido.cuerpo,
    // Node exige declararlo para mandar un cuerpo en partes.
    duplex: "half",
    cache: "no-store",
    redirect: "error",
    signal: AbortSignal.timeout(30000),
  } as RequestInit & { duplex: "half" });
}
