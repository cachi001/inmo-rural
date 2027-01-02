import { headers } from "next/headers";
import type { ReactNode } from "react";

import { Encabezado } from "../../comun/Encabezado";
import { Pie } from "../../publico/Pie";

export default async function Sitio({ children }: { children: ReactNode }) {
  return (
    <>
      {/* WebKit móvil omite los enlaces al tabular sin un índice explícito. */}
      <a tabIndex={0} className="salto-publico salto-consulta" href="#consultar-propiedad">Ir a la consulta</a>
      <a tabIndex={0} className="salto-publico salto-contenido" href="#contenido">Saltar al contenido</a>
      <Encabezado actual={(await headers()).get("x-ruta") ?? undefined} />
      <main id="contenido" tabIndex={-1} className="page">{children}</main>
      <Pie />
    </>
  );
}
