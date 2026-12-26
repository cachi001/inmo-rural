import "../../../design-system/tokens.css";
import "../../../design-system/ui.css";
import "./marco.css";

import type { Metadata } from "next";
import { connection } from "next/server";
import type { ReactNode } from "react";

import logo from "../../../design-system/assets/logo.svg";
import { NOMBRE_DE_MARCA } from "../comun/marca";
import { Menu } from "../comun/Menu";
import { entradas } from "../generado/menu";

export const metadata: Metadata = {
  title: NOMBRE_DE_MARCA,
  icons: { icon: logo.src },
};

export default async function Marco({ children }: { children: ReactNode }) {
  // La política de contenido usa un valor por pedido: ninguna página puede ser estática.
  await connection();
  return (
    <html lang="es">
      <body>
        <header className="top">
          <img src={logo.src} width={32} height={32} alt="Logo provisorio" />
          <span>{NOMBRE_DE_MARCA}</span>
          <Menu entradas={entradas} />
        </header>
        <main className="page">{children}</main>
      </body>
    </html>
  );
}
