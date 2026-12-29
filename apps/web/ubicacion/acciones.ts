"use server";

import { auth } from "@clerk/nextjs/server";
import { revalidatePath } from "next/cache";

import { baseDeLaApi } from "../cartera/acceso";
import { conectar } from "../cartera/api";
import { tipoDeError } from "../comun/permitidos";
import { registro } from "../comun/registro";
import { consultarSesion } from "../ingreso/consultarSesion";
import { guardar } from "./api";
import type { Parcela } from "./contorno";
import { type Lugar, type Resultado, SIN_CONFIRMAR } from "./datos";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** Quién puede guardar qué lo decide la API. Las coordenadas no se anotan en ningún registro. */
export async function guardarUbicacion(
  slug: string,
  oferta: { id: string; version: number },
  revisionId: string,
  lugar: Lugar,
  clave: string,
  /** El contorno y la confirmación de la fracción, solo si cambiaron. */
  parcela?: { datos: Parcela; clave: string },
): Promise<Resultado> {
  // Los identificadores van en la dirección del pedido: solo se admiten con su forma.
  if (![oferta.id, revisionId, clave, parcela?.clave ?? clave].every((id) => UUID.test(id))) {
    return { tipo: "error", mensaje: "No tenés acceso a esta propiedad." };
  }
  try {
    const { getToken } = await auth();
    const token = await getToken();
    const sesion = token ? await consultarSesion(baseDeLaApi(), token) : undefined;
    if (!token || sesion?.tipo !== "accesos") {
      return { tipo: "error", mensaje: "No pudimos comprobar tu acceso. Volvé a ingresar en otra pestaña y reintentá." };
    }
    const acceso = sesion.accesos.find((a) => a.slug === slug);
    if (!acceso) return { tipo: "error", mensaje: "No tenés acceso a esta inmobiliaria." };
    const api = conectar(baseDeLaApi(), token, acceso.agencia_id);
    const resultado = await guardar(api, oferta, revisionId, lugar, clave, acceso.perfil === "encargado", parcela);
    if (resultado.tipo === "guardada" || (resultado.tipo === "error" && resultado.avance)) revalidatePath("/panel/[slug]", "layout");
    return resultado;
  } catch (error) {
    registro.error("Falló el guardado de una ubicación", { "error.type": tipoDeError(error) });
    return SIN_CONFIRMAR;
  }
}
