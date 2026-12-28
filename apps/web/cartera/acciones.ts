"use server";

import { auth } from "@clerk/nextjs/server";
import { revalidatePath } from "next/cache";

import { tipoDeError } from "../comun/permitidos";
import { registro } from "../comun/registro";
import { consultarSesion } from "../ingreso/consultarSesion";
import { baseDeLaApi } from "./acceso";
import { type Api, conectar } from "./api";
import { type Campos, type Extras, SIN_CONFIRMAR } from "./ficha";
import { cargar, type Claves, guardar, type Resultado } from "./guardado";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** No redirige si falla: la persona no tiene que perder lo que escribió. */
async function ejecutar(slug: string, hacer: (api: Api) => Promise<Resultado>): Promise<Resultado> {
  try {
    const { getToken } = await auth();
    const token = await getToken();
    const sesion = token ? await consultarSesion(baseDeLaApi(), token) : undefined;
    if (!token || sesion?.tipo !== "accesos") {
      return { tipo: "error", mensaje: "No pudimos comprobar tu acceso. Volvé a ingresar en otra pestaña y reintentá." };
    }
    const acceso = sesion.accesos.find((a) => a.slug === slug);
    if (!acceso) return { tipo: "error", mensaje: "No tenés acceso a esta inmobiliaria." };
    const resultado = await hacer(conectar(baseDeLaApi(), token, acceso.agencia_id));
    if (resultado.tipo === "guardado") revalidatePath("/panel/[slug]", "layout");
    return resultado;
  } catch (error) {
    registro.error("Falló el guardado de una propiedad", { "error.type": tipoDeError(error) });
    return { tipo: "error", mensaje: SIN_CONFIRMAR };
  }
}

export async function cargarPropiedad(slug: string, campos: Campos, claves: Claves): Promise<Resultado> {
  return ejecutar(slug, (api) => cargar(api, campos, claves));
}

export async function guardarBorrador(
  slug: string,
  oferta: { id: string; version: number },
  campos: Campos,
  extras: Extras,
  clave: string,
): Promise<Resultado> {
  // El identificador va en la dirección del pedido: solo se admite con su forma.
  if (!UUID.test(oferta.id)) return { tipo: "error", mensaje: "No tenés acceso a esta propiedad." };
  return ejecutar(slug, (api) => guardar(api, oferta, campos.tipo, campos, extras, clave));
}
