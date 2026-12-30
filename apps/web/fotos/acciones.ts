"use server";

import { auth } from "@clerk/nextjs/server";
import { revalidatePath } from "next/cache";

import { baseDeLaApi } from "../cartera/acceso";
import { type Api, conectar, ofertaPorReferencia, revisionDe } from "../cartera/api";
import { tipoDeError } from "../comun/permitidos";
import { registro } from "../comun/registro";
import { consultarSesion } from "../ingreso/consultarSesion";
import { darPermiso, guardarFotos } from "./api";
import { type AccionDePermiso, type Respuesta, SIN_CONFIRMAR } from "./datos";
import { MAXIMO_DE_FOTOS } from "./orden";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** Quién puede hacer qué lo decide la API: acá solo se arma el pedido con el acceso de la sesión. */
async function ejecutar(slug: string, ids: readonly string[], hacer: (api: Api) => Promise<Respuesta>): Promise<Respuesta> {
  // Los identificadores van en la dirección del pedido: solo se admiten con su forma.
  if (!ids.every((id) => UUID.test(id))) return { tipo: "error", mensaje: "No tenés acceso a esta propiedad." };
  try {
    const { getToken } = await auth();
    const token = await getToken();
    const sesion = token ? await consultarSesion(baseDeLaApi(), token) : undefined;
    if (!token || sesion?.tipo !== "accesos") {
      return { tipo: "error", mensaje: "No pudimos comprobar tu acceso. Volvé a ingresar en otra pestaña y reintentá." };
    }
    const acceso = sesion.accesos.find((a) => a.slug === slug);
    if (!acceso) return { tipo: "error", mensaje: "No tenés acceso a esta inmobiliaria." };
    const respuesta = await hacer(conectar(baseDeLaApi(), token, acceso.agencia_id));
    if (respuesta.tipo === "hecho") revalidatePath("/panel/[slug]", "layout");
    return respuesta;
  } catch (error) {
    registro.error("Falló una acción de las fotos", { "error.type": tipoDeError(error) });
    return SIN_CONFIRMAR;
  }
}

/** Guarda qué fotos lleva la ficha y en qué orden. Los demás datos se releen de la API, no del navegador. */
export async function guardarOrden(
  slug: string,
  referencia: string,
  version: number,
  fotos: readonly string[],
  clave: string,
): Promise<Respuesta> {
  if (fotos.length > MAXIMO_DE_FOTOS) return { tipo: "error", mensaje: `Una ficha lleva hasta ${MAXIMO_DE_FOTOS} fotos.` };
  if (new Set(fotos).size !== fotos.length) return { tipo: "error", mensaje: "Hay una foto repetida." };
  return ejecutar(slug, [...fotos, clave], async (api) => {
    const oferta = await ofertaPorReferencia(api, referencia);
    if (!oferta || oferta.referencia !== referencia) return { tipo: "error", mensaje: "No encontramos la propiedad." };
    const revision = await revisionDe(api, oferta);
    if (revision?.estado !== "borrador") return { tipo: "error", mensaje: "Esta revisión ya no se puede cambiar." };
    // La versión que vio la persona: si cambió algo mientras tanto, la API responde 409.
    return guardarFotos(api, { id: oferta.id, version }, revision.contenido, fotos, clave);
  });
}

export async function cambiarPermiso(
  slug: string,
  foto: { id: string; version: number },
  accion: AccionDePermiso,
  evidencia: string,
  clave: string,
): Promise<Respuesta> {
  if (accion !== "autorizar" && accion !== "revocar") return { tipo: "error", mensaje: "Esa acción no existe." };
  const limpia = evidencia.trim();
  if (!limpia) return { tipo: "error", mensaje: "Escribí la constancia del permiso del propietario." };
  if (limpia.length > 500) return { tipo: "error", mensaje: "La constancia puede tener hasta 500 caracteres." };
  return ejecutar(slug, [foto.id, clave], (api) => darPermiso(api, foto, accion, limpia, clave));
}
