import type { ReactNode } from "react";

import { clases } from "../comun/clases";
import { Marco } from "../comun/pantalla/Marco";
import estilos from "../comun/pantalla/pantalla.module.css";
import type { Acceso } from "../ingreso/consultarSesion";
import { nombreCorto, PERFIL } from "./perfiles";
import { Salir } from "./Salir";

export function MarcoDeAgencia({
  acceso,
  seccion,
  nombre,
  children,
}: {
  acceso: Acceso;
  seccion: "usuarios" | "inmobiliaria";
  /** El de la persona, si la pantalla lo conoce: la sesión no lo trae. */
  nombre?: string | undefined;
  children: ReactNode;
}) {
  const base = `/panel/${acceso.slug}`;
  const boton = clases(estilos.boton, estilos.secundario);
  return (
    <Marco
      ambito="Inmobiliaria"
      lugar={acceso.nombre}
      secciones={[
        // La API rechaza la lista de usuarios para este perfil.
        ...(acceso.perfil === "colaborador"
          ? []
          : [{ texto: "Usuarios", href: `${base}/usuarios`, actual: seccion === "usuarios" }]),
        {
          texto: "Mi inmobiliaria",
          href: `${base}/inmobiliaria`,
          actual: seccion === "inmobiliaria",
        },
      ]}
      quien={nombre ? nombreCorto(nombre) : "Tu cuenta"}
      perfil={PERFIL[acceso.perfil]}
      cuenta={
        <>
          <a className={boton} href="/panel">
            Cambiar de lugar
          </a>
          <Salir className={boton} />
        </>
      }
    >
      {children}
    </Marco>
  );
}
