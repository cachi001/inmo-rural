import type { ReactNode } from "react";

import { clases } from "../comun/clases";
import { Marco } from "../comun/pantalla/Marco";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Salir } from "../panel/Salir";

export function MarcoDeAdministracion({ children }: { children: ReactNode }) {
  const boton = clases(estilos.boton, estilos.secundario);
  return (
    <Marco
      ambito="Panel"
      lugar="Administración"
      secciones={[{ texto: "Inmobiliarias", href: "/administracion", actual: true }]}
      quien="Admin"
      perfil="Plataforma"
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
