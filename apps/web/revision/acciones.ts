"use server";

import { auth } from "@clerk/nextjs/server";
import { revalidatePath } from "next/cache";

import { baseDeLaApi } from "../cartera/acceso";
import { type Api, conectar } from "../cartera/api";
import { tipoDeError } from "../comun/permitidos";
import { registro } from "../comun/registro";
import { consultarSesion } from "../ingreso/consultarSesion";
import { darPermiso, decidir, type Oferta } from "./api";
import { type Accion, momentoDelDia, type Respuesta } from "./datos";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const ACCIONES: readonly Accion[] = ["pedir_difusion", "enviar", "aprobar", "rechazar", "reemplazar_borrador"];
const SIN_CONFIRMAR: Respuesta = {
  tipo: "error",
  mensaje: "No pudimos confirmar el cambio. Reintentá: no se va a repetir.",
  repetible: true,
};

/** Quién decide es la API: acá solo se arma el pedido con el acceso de la sesión. */
async function ejecutar(
  slug: string,
  ids: readonly string[],
  hacer: (api: Api) => Promise<Respuesta>,
): Promise<Respuesta> {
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
    registro.error("Falló una acción de la revisión", { "error.type": tipoDeError(error) });
    return SIN_CONFIRMAR;
  }
}

export async function decidirRevision(
  slug: string,
  oferta: Oferta,
  revisionId: string,
  accion: Accion,
  motivo: string,
  clave: string,
): Promise<Respuesta> {
  if (!ACCIONES.includes(accion)) return { tipo: "error", mensaje: "Esa acción no existe." };
  const limpio = motivo.trim();
  const conMotivo = accion === "rechazar" || accion === "reemplazar_borrador";
  if (conMotivo && !limpio) return { tipo: "error", mensaje: "Escribí el motivo." };
  if (limpio.length > 500) return { tipo: "error", mensaje: "El motivo puede tener hasta 500 caracteres." };
  return ejecutar(slug, [oferta.id, revisionId, clave], (api) =>
    decidir(api, oferta, revisionId, accion, conMotivo ? limpio : undefined, clave),
  );
}

export async function guardarPermiso(
  slug: string,
  oferta: Oferta,
  revisionId: string,
  permiso: { decision: "autorizada" | "bloqueada"; evidencia: string; fecha: string },
  clave: string,
): Promise<Respuesta> {
  const evidencia = permiso.evidencia.trim();
  if (!/[\p{L}\p{N}]/u.test(evidencia)) return { tipo: "error", mensaje: "Escribí la constancia del permiso." };
  if (evidencia.length > 500) return { tipo: "error", mensaje: "La constancia puede tener hasta 500 caracteres." };
  const confirmada_en = momentoDelDia(permiso.fecha);
  if (!confirmada_en) return { tipo: "error", mensaje: "Elegí la fecha en que se confirmó." };
  if (permiso.decision !== "autorizada" && permiso.decision !== "bloqueada") {
    return { tipo: "error", mensaje: "Elegí si autoriza o no." };
  }
  return ejecutar(slug, [oferta.id, revisionId, clave], (api) =>
    darPermiso(api, oferta, revisionId, { decision: permiso.decision, evidencia, confirmada_en }, clave),
  );
}
