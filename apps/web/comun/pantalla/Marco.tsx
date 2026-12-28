import type { ReactNode } from "react";

import { Logotipo } from "../Logotipo";
import estilos from "./pantalla.module.css";

export type Seccion = { texto: string; href: string; actual: boolean };

/** El panel de la maqueta: menú a un costado, o arriba en el teléfono. */
export function Marco({
  ambito,
  lugar,
  secciones,
  quien,
  perfil,
  cuenta,
  children,
}: {
  ambito: string;
  lugar: string;
  secciones: readonly Seccion[];
  quien: string;
  perfil: string;
  cuenta: ReactNode;
  children: ReactNode;
}) {
  return (
    <div className={`${estilos.pantalla} ${estilos.app}`}>
      <aside className={estilos.lado}>
        <div className={estilos.marca}>
          <Logotipo />
        </div>
        <div className={estilos.donde}>
          <small>{ambito}</small>
          <b>{lugar}</b>
        </div>
        <nav aria-label="Panel">
          {secciones.map(({ texto, href, actual }) => (
            <a key={href} href={href} aria-current={actual ? "page" : undefined}>
              {texto}
            </a>
          ))}
        </nav>
        <details className={estilos.quien}>
          <summary>
            {quien}
            <small>{perfil}</small>
          </summary>
          <div className={estilos.cuenta}>{cuenta}</div>
        </details>
      </aside>
      <main className={estilos.contenido}>{children}</main>
    </div>
  );
}
