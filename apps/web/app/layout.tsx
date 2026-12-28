import "../../../design-system/tokens.css";
import "../../../design-system/ui.css";
import "./marco.css";

import type { Metadata } from "next";
import { Figtree } from "next/font/google";
import { connection } from "next/server";
import type { ReactNode } from "react";

import logo from "../../../design-system/assets/logo.svg";
import { NOMBRE_DE_MARCA } from "../comun/marca";

// Se sirve desde la propia aplicación: la política de contenido no admite fuentes de afuera.
const figtree = Figtree({ subsets: ["latin"], variable: "--letra" });

export const metadata: Metadata = {
  title: NOMBRE_DE_MARCA,
  icons: { icon: logo.src },
};

export default async function Marco({ children }: { children: ReactNode }) {
  // La política de contenido usa un valor por pedido: ninguna página puede ser estática.
  await connection();
  return (
    <html lang="es" className={figtree.variable}>
      <body>{children}</body>
    </html>
  );
}
