import { auth } from "@clerk/nextjs/server";
import { notFound, redirect } from "next/navigation";

import { type Api, crearApi } from "../comun/resultado";
import { cabecerasDeTraza } from "../comun/telemetria";
import { type Acceso, consultarSesion } from "../ingreso/consultarSesion";

const base = () => process.env.INMORURAL_API_URL ?? "http://api:8000";
const LECTURA_MS = 8000;

export type SesionAbierta = {
  api: Api;
  accesos: readonly Acceso[];
  administra: boolean;
  persona: string;
};

/**
 * Primer paso de toda página privada. Con la contraseña temporal sin cambiar, sin acceso
 * o sin respuesta de la API manda a `/panel`, que muestra lo que corresponde.
 */
export async function exigirSesion(): Promise<SesionAbierta> {
  const { getToken } = await auth.protect();
  const token = await getToken();
  const sesion = token ? await consultarSesion(base(), token) : undefined;
  if (sesion?.tipo !== "accesos") redirect("/panel");
  const api = crearApi(async () => token, base(), (pedido) => {
    for (const [nombre, valor] of Object.entries(cabecerasDeTraza())) pedido.headers.set(nombre, valor);
    return fetch(pedido, { cache: "no-store", signal: AbortSignal.timeout(LECTURA_MS) });
  });
  return { api, accesos: sesion.accesos, administra: sesion.administra, persona: sesion.persona };
}

/** La sesión y el vínculo con una inmobiliaria. Una ajena se ve igual que una que no existe. */
export async function exigirAcceso(
  params: Promise<{ slug: string }>,
): Promise<SesionAbierta & { acceso: Acceso }> {
  const [sesion, { slug }] = await Promise.all([exigirSesion(), params]);
  const acceso = sesion.accesos.find((a) => a.slug === slug);
  if (!acceso) notFound();
  return { ...sesion, acceso };
}
