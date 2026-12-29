/** Pedidos a la API desde el servidor. El token no sale de acá. */
import { crearCliente } from "@inmorural/cliente";

import type { Loteo, Oferta, Revision } from "./ficha";

export type Api = ReturnType<typeof conectar>;

export function conectar(base: string, token: string, agenciaId: string, pedir?: typeof fetch) {
  const autorizacion = `Bearer ${token}`;
  return {
    cliente: crearCliente(base),
    agenciaId,
    /** Opciones de cada pedido: el plazo se cuenta desde que se llama. */
    opciones: () => ({
      cache: "no-store" as const,
      signal: AbortSignal.timeout(8000),
      ...(pedir && { fetch: pedir }),
    }),
    autorizacion,
  };
}

/** Todas las páginas: el filtro por nombre y tipo se hace en el navegador. */
export async function todasLasOfertas(api: Api): Promise<Oferta[]> {
  const ofertas: Oferta[] = [];
  let cursor: string | undefined;
  do {
    const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas", {
      ...api.opciones(),
      headers: { Authorization: api.autorizacion },
      params: { path: { agenciaId: api.agenciaId }, query: { limite: 100, ...(cursor && { cursor }) } },
    });
    if (!data) throw new Error("La API no respondió la cartera");
    ofertas.push(...data.items);
    cursor = data.siguiente;
  } while (cursor);
  return ofertas;
}

/** Los loteos de la inmobiliaria, para elegir a cuál pertenece un lote. */
export async function todosLosLoteos(api: Api): Promise<Loteo[]> {
  const loteos: Loteo[] = [];
  let cursor: string | undefined;
  do {
    const { data } = await api.cliente.GET("/agencias/{agenciaId}/inmuebles", {
      ...api.opciones(),
      headers: { Authorization: api.autorizacion },
      params: { path: { agenciaId: api.agenciaId }, query: { tipo: "loteo", limite: 100, ...(cursor && { cursor }) } },
    });
    if (!data) throw new Error("La API no respondió los loteos");
    loteos.push(...data.items.map(({ id, codigo }) => ({ id, nombre: codigo })));
    cursor = data.siguiente;
  } while (cursor);
  return loteos;
}

/** Lo que cambia la revisión vigente; ocultar, mostrar o retirar no la cambian. */
const DEL_CICLO = new Set(["enviar", "publicar", "rechazar"]);

/** La última revisión, si la devolvieron: se corrige a partir de ella y no de lo publicado. */
async function devuelta(api: Api, oferta: Oferta): Promise<string | undefined> {
  if (oferta.resumen?.estado !== "rechazada") return undefined;
  let cursor: string | undefined;
  do {
    const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas/{ofertaId}/publicaciones", {
      ...api.opciones(),
      headers: { Authorization: api.autorizacion },
      params: { path: { agenciaId: api.agenciaId, ofertaId: oferta.id }, query: { limite: 25, ...(cursor && { cursor }) } },
    });
    // Sin historial no se sabe cuál corregir: mejor fallar que abrir otra y perder lo devuelto.
    if (!data) throw new Error("La API no respondió el historial");
    const ultimo = data.items.find((e) => DEL_CICLO.has(e.accion));
    if (ultimo) return ultimo.accion === "rechazar" ? ultimo.revision_id : undefined;
    cursor = data.siguiente;
  } while (cursor);
  return undefined;
}

/** La revisión que se edita o se muestra: la de trabajo, la devuelta o, si no hay, la publicada. */
export async function revisionDe(api: Api, oferta: Oferta): Promise<Revision | undefined> {
  const revisionId = oferta.revision_trabajo_id ?? (await devuelta(api, oferta)) ?? oferta.revision_publica_id;
  if (!revisionId) return undefined;
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}", {
    ...api.opciones(),
    headers: { Authorization: api.autorizacion },
    params: { path: { agenciaId: api.agenciaId, ofertaId: oferta.id, revisionId } },
  });
  if (!data) throw new Error("La API no respondió la revisión");
  return data;
}

export async function ofertaPorReferencia(api: Api, referencia: string): Promise<Oferta | undefined> {
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas", {
    ...api.opciones(),
    headers: { Authorization: api.autorizacion },
    params: { path: { agenciaId: api.agenciaId }, query: { referencia, limite: 1 } },
  });
  if (!data) throw new Error("La API no respondió la oferta");
  return data.items[0];
}
