import type { ReactNode } from "react";

import { Logotipo } from "../Logotipo";
import { Cruz, Rayas } from "./Iconos";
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
  const donde = (
    <div className={estilos.donde}>
      <small>{ambito}</small>
      <b>{lugar}</b>
    </div>
  );
  const enlaces = secciones.map(({ texto, href, actual }) => (
    <a key={href} href={href} aria-current={actual ? "page" : undefined}>
      {texto}
    </a>
  ));
  return (
    <div className={`${estilos.pantalla} ${estilos.app}`}>
      <aside className={estilos.lado}>
        <div className={estilos.marca}>
          <Logotipo />
        </div>
        {donde}
        <nav aria-label="Panel">{enlaces}</nav>
        {/* En el teléfono, lo mismo va en un menú que se abre desde arriba. */}
        <details className={estilos.menu}>
          <summary aria-label="Menú">
            <Rayas />
            <Cruz />
          </summary>
          <div className={estilos.hoja}>
            <div className={estilos.cajon}>
              <div className={estilos.encabezado}>
                <Logotipo />
              </div>
              {donde}
              <nav aria-label="Menú">{enlaces}</nav>
              <footer>
                <b>{quien}</b>
                <small>{perfil}</small>
                {cuenta}
              </footer>
            </div>
          </div>
        </details>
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
