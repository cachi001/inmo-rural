import { headers } from "next/headers";
import type { ReactNode } from "react";

import { Encabezado } from "../../comun/Encabezado";
import { Pie } from "../../publico/Pie";

export default async function Sitio({ children }: { children: ReactNode }) {
  return (
    <>
      <Encabezado actual={(await headers()).get("x-ruta") ?? undefined} />
      <main className="page">{children}</main>
      <Pie />
    </>
  );
}
