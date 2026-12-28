import type { ReactNode } from "react";

import { Embudo, Lupa } from "./Iconos";
import estilos from "./pantalla.module.css";

/** Buscador y, aparte, los filtros que no son el estado. Rigen mientras se escribe o se elige. */
export function Buscador({
  texto,
  valor,
  alEscribir,
  children,
}: {
  texto: string;
  valor: string;
  alEscribir: (valor: string) => void;
  children: ReactNode;
}) {
  return (
    <div className={estilos.busca}>
      <label>
        <Lupa />
        <input
          type="search"
          value={valor}
          placeholder={texto}
          aria-label={texto}
          onChange={(evento) => alEscribir(evento.target.value)}
        />
      </label>
      <details className={estilos.masFiltros}>
        <summary>
          <Embudo />
          Filtros
        </summary>
        <div>{children}</div>
      </details>
    </div>
  );
}
