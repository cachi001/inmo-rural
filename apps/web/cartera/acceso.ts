/** Quién entra a esta inmobiliaria. La web no decide permisos: pregunta a la API. */
import { auth } from "@clerk/nextjs/server";
import { notFound, redirect } from "next/navigation";
import { cache } from "react";

import { type Acceso, consultarSesion } from "../ingreso/consultarSesion";
import { type Api, conectar, ofertaPorReferencia, revisionDe } from "./api";
import { esReferencia, type Oferta, type Revision, type Tipo } from "./ficha";

export const baseDeLaApi = (): string => process.env.INMORURAL_API_URL ?? "http://api:8000";

export const exigirAcceso = cache(
  async (slug: string): Promise<{ acceso: Acceso; accesos: readonly Acceso[]; api: Api }> => {
    const { getToken } = await auth.protect();
    const token = await getToken();
    if (!token) redirect("/panel");
    const sesion = await consultarSesion(baseDeLaApi(), token);
    if (sesion.tipo !== "accesos") redirect("/panel");
    const acceso = sesion.accesos.find((a) => a.slug === slug);
    if (!acceso) notFound();
    return { acceso, accesos: sesion.accesos, api: conectar(baseDeLaApi(), token, acceso.agencia_id) };
  },
);

export type Propiedad = { oferta: Oferta; tipo: Tipo; revision: Revision | undefined };

/** La propiedad de la dirección, o «no existe» si no es de esta inmobiliaria. */
export async function exigirPropiedad(slug: string, ref: string): Promise<Propiedad> {
  const { api } = await exigirAcceso(slug);
  const referencia = ref.toLowerCase();
  if (!esReferencia(referencia)) notFound();
  const oferta = await ofertaPorReferencia(api, referencia);
  if (!oferta?.resumen) notFound();
  return { oferta, tipo: oferta.resumen.tipo, revision: await revisionDe(api, oferta) };
}
