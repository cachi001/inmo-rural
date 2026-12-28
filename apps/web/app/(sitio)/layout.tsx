import type { ReactNode } from "react";

import { Logotipo } from "../../comun/Logotipo";
import { Menu } from "../../comun/Menu";
import { entradas } from "../../generado/menu";

export default function Sitio({ children }: { children: ReactNode }) {
  return (
    <>
      <header className="top">
        <Logotipo />
        <Menu entradas={entradas} />
        <a className="ingresar" href="/ingresar">
          Ingresar
        </a>
      </header>
      <main className="page">{children}</main>
    </>
  );
}
