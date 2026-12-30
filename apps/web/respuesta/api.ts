/** Pedidos de la respuesta a la API (E04_04 a E04_06, y ET_01 ante la duda). El token no sale del servidor. */
import type { Api } from "../cartera/api";
import { type AlCopiar, type AlPreparar, alCopiar, alPreparar, SIN_CONFIRMAR } from "./datos";

const encabezados = (api: Api) => ({ ...api.opciones(), headers: { Authorization: api.autorizacion } });

/**
 * Sin respuesta confiable (corte, 5xx o éxito sin contenido) no se sabe si se hizo: antes de ofrecer un
 * reintento se pregunta por la clave original (ET_01).
 */
const incierto = (r: AlPreparar | AlCopiar, estado: number) => r.tipo === "error" && (estado < 300 || estado >= 500);

/** `undefined` si no hay respuesta confiable. */
async function pedirPreparacion(api: Api, ofertaId: string, versionOferta: number, clave: string) {
  try {
    const { data, response } = await api.cliente.POST("/agencias/{agenciaId}/preparaciones", {
      ...encabezados(api),
      params: { path: { agenciaId: api.agenciaId }, header: { "Idempotency-Key": clave } },
      body: { oferta_id: ofertaId, version_oferta: versionOferta },
    });
    const r = alPreparar(response.status, conContenido(data));
    return incierto(r, response.status) ? undefined : r;
  } catch {
    return undefined;
  }
}

async function pedirSalida(api: Api, preparacionId: string, version: number, clave: string) {
  try {
    const { data, response } = await api.cliente.POST("/agencias/{agenciaId}/preparaciones/{preparacionId}/salida", {
      ...encabezados(api),
      params: {
        path: { agenciaId: api.agenciaId, preparacionId },
        header: { "Idempotency-Key": clave, "X-Version-Esperada": version },
      },
      body: { accion: "copiar" },
    });
    const r = alCopiar(response.status, data);
    return incierto(r, response.status) ? undefined : r;
  } catch {
    return undefined;
  }
}

const conContenido = (data: { id: string; version: number; texto?: string; url?: string; vence_en: string } | undefined) =>
  data?.texto && data.url
    ? { id: data.id, version: data.version, texto: data.texto, url: data.url, vence_en: data.vence_en }
    : undefined;

/**
 * El recurso, solo si ET_01 da por confirmado ese comando. Un 404 no prueba que haya fallado: el
 * reintento usa la misma clave.
 */
async function confirmado(api: Api, clave: string, operacion: "E04_04" | "E04_06"): Promise<string | undefined> {
  try {
    const { data } = await api.cliente.GET("/agencias/{agenciaId}/comandos/{clave}", {
      ...encabezados(api),
      params: { path: { agenciaId: api.agenciaId, clave } },
    });
    return data?.estado === "confirmado" && data.operacion === operacion ? data.recurso_id : undefined;
  } catch {
    return undefined;
  }
}

export async function preparar(api: Api, ofertaId: string, versionOferta: number, clave: string): Promise<AlPreparar> {
  const directa = await pedirPreparacion(api, ofertaId, versionOferta, clave);
  if (directa) return directa;
  const preparacionId = await confirmado(api, clave, "E04_04");
  if (!preparacionId) return SIN_CONFIRMAR;
  const { data, response } = await api.cliente.GET("/agencias/{agenciaId}/preparaciones/{preparacionId}", {
    ...encabezados(api),
    params: { path: { agenciaId: api.agenciaId, preparacionId } },
  });
  // Se hizo, pero mientras tanto perdió vigencia: no hay texto que recuperar.
  if (data?.estado === "caducada" || data?.estado === "cancelada") return { tipo: "cambio" };
  const cuerpo = conContenido(data);
  return cuerpo ? { tipo: "preparada", preparacion: cuerpo } : alPreparar(response.status, undefined);
}

export async function copiar(api: Api, preparacionId: string, version: number, clave: string): Promise<AlCopiar> {
  const directa = await pedirSalida(api, preparacionId, version, clave);
  if (directa) return directa;
  if (!(await confirmado(api, clave, "E04_06"))) return SIN_CONFIRMAR;
  // Misma clave: no repite el efecto, y la API vuelve a revalidar antes de entregar. No se guarda el texto.
  return (await pedirSalida(api, preparacionId, version, clave)) ?? SIN_CONFIRMAR;
}
