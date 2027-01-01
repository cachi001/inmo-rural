/**
 * Las dos rutas del panel que pasan fotos entre el navegador y la API, con el token del servidor:
 * subir una foto (E07_01), comprobar su recepción (E07_02) y ver la copia depurada (E07_04).
 */
import { auth } from "@clerk/nextjs/server";

import { baseDeLaApi } from "../cartera/acceso";
import { tipoDeError } from "../comun/permitidos";
import { registro } from "../comun/registro";
import { consultarSesion } from "../ingreso/consultarSesion";
import { conectar } from "../cartera/api";
import { copia, recepcionDe, subir } from "./api";
import { LIMITE_DE_BYTES, mensajeDe } from "./datos";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const MEDIOS = new Set(["image/jpeg", "image/png"]);
const SIN_CACHE = { "Cache-Control": "no-store" };

const respuesta = (estado: number, cuerpo: object) => Response.json(cuerpo, { status: estado, headers: SIN_CACHE });
const fallo = (estado: number) => {
  const r = mensajeDe(estado);
  return respuesta(estado, { mensaje: r.tipo === "error" ? r.mensaje : "", repetible: estado === 503 });
};

async function acceder(slug: string): Promise<{ token: string; agenciaId: string } | undefined> {
  const { getToken } = await auth();
  const token = await getToken();
  if (!token) return undefined;
  const sesion = await consultarSesion(baseDeLaApi(), token);
  const acceso = sesion.tipo === "accesos" ? sesion.accesos.find((a) => a.slug === slug) : undefined;
  return acceso && { token, agenciaId: acceso.agencia_id };
}

/** Solo desde el mismo sitio: otra página no puede subir fotos con la sesión de quien la visita. */
function mismoOrigen(request: Request): boolean {
  const origen = request.headers.get("origin");
  const anfitrion = request.headers.get("x-forwarded-host") ?? request.headers.get("host");
  if (!origen || !anfitrion) return false;
  try {
    return new URL(origen).host === anfitrion;
  } catch {
    return false;
  }
}

/** Solo consulta la recepción del propio intento. Nunca reenvía el archivo. */
export async function consultarRecepcion(request: Request, slug: string): Promise<Response> {
  const revision = request.headers.get("x-revision-id") ?? "";
  const clave = request.headers.get("idempotency-key") ?? "";
  if (!UUID.test(revision) || !UUID.test(clave)) return fallo(400);
  try {
    const acceso = await acceder(slug);
    if (!acceso) return fallo(403);
    const api = conectar(baseDeLaApi(), acceso.token, acceso.agenciaId);
    return respuesta(200, { foto: await recepcionDe(api, revision, clave) });
  } catch (error) {
    registro.error("Falló la consulta de recepción", { "error.type": tipoDeError(error) });
    return fallo(503);
  }
}

export async function subirFoto(request: Request, slug: string): Promise<Response> {
  if (!mismoOrigen(request)) return fallo(403);
  const tipo = (request.headers.get("content-type") ?? "").split(";")[0]?.trim().toLowerCase() ?? "";
  const revisionId = request.headers.get("x-revision-id") ?? "";
  const clave = request.headers.get("idempotency-key") ?? "";
  if (!UUID.test(revisionId) || !UUID.test(clave)) return fallo(400);
  if (!MEDIOS.has(tipo)) return fallo(415);
  const largo = Number(request.headers.get("content-length") ?? "0");
  if (largo > LIMITE_DE_BYTES) return fallo(413);
  if (!request.body) return fallo(400);
  try {
    const acceso = await acceder(slug);
    if (!acceso) return fallo(403);
    const nombre = request.headers.get("x-nombre-archivo");
    const r = await subir(baseDeLaApi(), acceso.token, acceso.agenciaId, {
      tipo, revisionId, clave, cuerpo: request.body, ...(nombre !== null && { nombre }),
    });
    if (r.status === 201) return respuesta(201, await r.json());
    return fallo(r.status);
  } catch (error) {
    registro.error("Falló la carga de una foto", { "error.type": tipoDeError(error) });
    return fallo(503);
  }
}

export async function verFoto(slug: string, archivoId: string): Promise<Response> {
  if (!UUID.test(archivoId)) return new Response(null, { status: 404, headers: SIN_CACHE });
  try {
    const acceso = await acceder(slug);
    if (!acceso) return new Response(null, { status: 403, headers: SIN_CACHE });
    const r = await copia(baseDeLaApi(), acceso.token, acceso.agenciaId, archivoId);
    const medio = r.headers.get("content-type") ?? "";
    if (r.status !== 200 || !MEDIOS.has(medio)) return new Response(null, { status: r.status === 200 ? 502 : r.status, headers: SIN_CACHE });
    return new Response(r.body, { status: 200, headers: { ...SIN_CACHE, "Content-Type": medio } });
  } catch (error) {
    registro.error("Falló la lectura de una foto", { "error.type": tipoDeError(error) });
    return new Response(null, { status: 503, headers: SIN_CACHE });
  }
}
