/** Pedidos de disponibilidad a la API (E05_01 a E05_08). El token no sale del servidor. */
import type { Api } from "../cartera/api";
import { type Fallo, type Importes, type Operacion, type Operaciones, type Respuesta, respuestaDe } from "./datos";

const encabezados = (api: Api) => ({ ...api.opciones(), headers: { Authorization: api.autorizacion } });

export function falloDe(cuerpo: unknown): Fallo {
  if (typeof cuerpo !== "object" || cuerpo === null) return { campos: [] };
  const campos =
    "campos" in cuerpo && Array.isArray(cuerpo.campos)
      ? cuerpo.campos.filter((c): c is string => typeof c === "string")
      : [];
  const version = "version_actual" in cuerpo ? cuerpo.version_actual : undefined;
  return { campos, ...(typeof version === "number" && { version }) };
}

/** Reservas y cierre, sin importes. Solo para encargado y vendedor. */
export async function operaciones(api: Api, ofertaId: string): Promise<Operaciones> {
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas/{ofertaId}/operaciones", {
    ...encabezados(api),
    params: { path: { agenciaId: api.agenciaId, ofertaId } },
  });
  if (!data) throw new Error("La API no respondió las operaciones");
  return data;
}

/** El detalle privado de una venta. Solo para el encargado. */
export async function importes(api: Api, cierreId: string): Promise<Importes> {
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/cierres/{cierreId}/importes", {
    ...encabezados(api),
    params: { path: { agenciaId: api.agenciaId, cierreId } },
  });
  if (!data) throw new Error("La API no respondió los importes");
  return data;
}

/** De qué oferta viene una reoferta. */
export async function origen(
  api: Api,
  ofertaId: string,
): Promise<{ referencia: string; disponibilidad: string } | undefined> {
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas/{ofertaId}", {
    ...encabezados(api),
    params: { path: { agenciaId: api.agenciaId, ofertaId } },
  });
  return data && { referencia: data.referencia, disponibilidad: data.disponibilidad };
}

/** Sobre qué se escribe, con la versión que la persona estaba viendo. */
export type Sobre = { id: string; version: number };

const escritura = (clave: string, version: number) => ({
  "Idempotency-Key": clave,
  "X-Version-Esperada": version,
});

export async function reservar(api: Api, oferta: Sobre, clave: string): Promise<Respuesta> {
  const { response, error } = await api.cliente.POST("/agencias/{agenciaId}/ofertas/{ofertaId}/reservas", {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, ofertaId: oferta.id },
      header: escritura(clave, oferta.version),
    },
    body: { confirmado: true },
  });
  return respuestaDe(response.status, falloDe(error));
}

export async function liberar(
  api: Api,
  oferta: Sobre,
  reservaId: string,
  motivo: string,
  clave: string,
): Promise<Respuesta> {
  const { response, error } = await api.cliente.POST(
    "/agencias/{agenciaId}/ofertas/{ofertaId}/reservas/{reservaId}/liberacion",
    {
      ...encabezados(api),
      params: {
        path: { agenciaId: api.agenciaId, ofertaId: oferta.id, reservaId },
        header: escritura(clave, oferta.version),
      },
      body: { motivo },
    },
  );
  return respuestaDe(response.status, falloDe(error));
}

export async function cerrar(
  api: Api,
  oferta: Sobre,
  cierre: { tipo: Operacion; fecha: string; importe?: string },
  clave: string,
): Promise<Respuesta> {
  const { fecha, importe } = cierre;
  const { response, error } = await api.cliente.POST("/agencias/{agenciaId}/ofertas/{ofertaId}/cierres", {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, ofertaId: oferta.id },
      header: escritura(clave, oferta.version),
    },
    body:
      cierre.tipo === "venta"
        ? { tipo: "venta", fecha, ...(importe && { importe_usd: importe }) }
        : { tipo: "alquiler", fecha },
  });
  return respuestaDe(response.status, falloDe(error));
}

export async function corregirImporte(
  api: Api,
  cierre: Sobre,
  importe: string,
  motivo: string,
  clave: string,
): Promise<Respuesta> {
  const { response, error } = await api.cliente.POST("/agencias/{agenciaId}/cierres/{cierreId}/importes", {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, cierreId: cierre.id },
      header: escritura(clave, cierre.version),
    },
    body: { importe_usd: importe, motivo },
  });
  return respuestaDe(response.status, falloDe(error));
}

export async function reofertar(
  api: Api,
  oferta: Sobre,
  nueva: { referencia: string; operacion: Operacion },
  clave: string,
): Promise<Respuesta> {
  const { data, response, error } = await api.cliente.POST("/agencias/{agenciaId}/ofertas/{ofertaId}/reofertas", {
    ...encabezados(api),
    params: {
      path: { agenciaId: api.agenciaId, ofertaId: oferta.id },
      header: escritura(clave, oferta.version),
    },
    body: nueva,
  });
  if (data) return { tipo: "hecho", referencia: data.referencia };
  return respuestaDe(response.status, falloDe(error));
}
