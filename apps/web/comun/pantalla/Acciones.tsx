import type { ReactNode } from "react";

import { Puntos } from "./Iconos";
import estilos from "./pantalla.module.css";

/** Las acciones de una fila, detrás de un icono. Se abre una sola a la vez. */
export function MenuDeAcciones({ de, children }: { de: string; children: ReactNode }) {
  return (
    <details className={estilos.mas} name="acciones">
      <summary aria-label={`Acciones de ${de}`}>
        <Puntos />
      </summary>
      <div>{children}</div>
    </details>
  );
}
