"use server";

import { auth } from "@clerk/nextjs/server";

import { baseDeLaApi } from "../cartera/acceso";
import { type Api, conectar } from "../cartera/api";
import { tipoDeError } from "../comun/permitidos";
import { registro } from "../comun/registro";
import { consultarSesion } from "../ingreso/consultarSesion";
import { copiar, preparar } from "./api";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const SIN_CONFIRMAR = { tipo: "error", mensaje: "No pudimos confirmarlo. Reintentá.", repetible: true } as const;

type Falla = { tipo: "error"; mensaje: string; repetible?: true };

/** Quién puede es la API: acá solo se arma el pedido con el acceso de la sesión. Nunca se registra el texto. */
async function ejecutar<T>(slug: string, ids: readonly string[], hacer: (api: Api) => Promise<T>): Promise<T | Falla> {
  if (!ids.every((id) => UUID.test(id))) return { tipo: "error", mensaje: "No tenés acceso a esta propiedad." } satisfies Falla;
  try {
    const { getToken } = await auth();
    const token = await getToken();
    const sesion = token ? await consultarSesion(baseDeLaApi(), token) : undefined;
    if (!token || sesion?.tipo !== "accesos") {
      const mensaje = "No pudimos comprobar tu acceso. Volvé a ingresar en otra pestaña y reintentá.";
      return { tipo: "error", mensaje, repetible: true };
    }
    const acceso = sesion.accesos.find((a) => a.slug === slug);
    if (!acceso) return { tipo: "error", mensaje: "No tenés acceso a esta inmobiliaria." };
    return await hacer(conectar(baseDeLaApi(), token, acceso.agencia_id));
  } catch (error) {
    registro.error("Falló una acción de la respuesta", { "error.type": tipoDeError(error) });
    return SIN_CONFIRMAR;
  }
}

const esVersion = (v: number) => Number.isSafeInteger(v) && v >= 1;
const RECARGAR: Falla = { tipo: "error", mensaje: "Volvé a cargar la página." };

export async function prepararRespuesta(slug: string, ofertaId: string, versionOferta: number, clave: string) {
  if (!esVersion(versionOferta)) return RECARGAR;
  return ejecutar(slug, [ofertaId, clave], (api) => preparar(api, ofertaId, versionOferta, clave));
}

export async function copiarRespuesta(slug: string, preparacionId: string, version: number, clave: string) {
  if (!esVersion(version)) return RECARGAR;
  return ejecutar(slug, [preparacionId, clave], (api) => copiar(api, preparacionId, version, clave));
}
