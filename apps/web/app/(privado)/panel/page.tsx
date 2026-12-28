import { SignOutButton } from "@clerk/nextjs";
import { auth } from "@clerk/nextjs/server";

import { consultarSesion } from "../../../ingreso/consultarSesion";
import estilos from "../../../ingreso/ingreso.module.css";
import { Panel } from "../../../ingreso/Panel";

export default async function PaginaDePanel() {
  const { getToken } = await auth.protect();
  const token = await getToken();
  const sesion = token
    ? await consultarSesion(process.env.INMORURAL_API_URL ?? "http://api:8000", token)
    : ({ tipo: "falla" } as const);
  return (
    <Panel
      sesion={sesion}
      salir={
        <SignOutButton redirectUrl="/ingresar">
          <button type="button" className={estilos.segundo}>
            Cerrar sesión
          </button>
        </SignOutButton>
      }
    />
  );
}
