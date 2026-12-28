import { auth } from "@clerk/nextjs/server";

import { ClaveVencida, PasoDeClave } from "../../../acceso/ElegirClave";
import { consultarSesion } from "../../../ingreso/consultarSesion";
import estilos from "../../../ingreso/ingreso.module.css";
import { Panel } from "../../../ingreso/Panel";
import { Salir } from "../../../panel/Salir";

export default async function PaginaDePanel() {
  const { getToken } = await auth.protect();
  const token = await getToken();
  const sesion = token
    ? await consultarSesion(process.env.INMORURAL_API_URL ?? "http://api:8000", token)
    : ({ tipo: "falla" } as const);
  const salir = <Salir className={estilos.segundo} />;
  // Las demás páginas privadas mandan acá mientras falte el cambio.
  if (sesion.tipo === "clave-temporal") {
    return sesion.estado === "vigente" ? <PasoDeClave /> : <ClaveVencida salir={salir} />;
  }
  return <Panel sesion={sesion} salir={salir} />;
}
