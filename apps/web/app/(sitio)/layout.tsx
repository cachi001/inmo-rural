import type { ReactNode } from "react";

import { Encabezado } from "../../comun/Encabezado";

export default function Sitio({ children }: { children: ReactNode }) {
  return (
    <>
      <Encabezado />
      <main className="page">{children}</main>
    </>
  );
}
