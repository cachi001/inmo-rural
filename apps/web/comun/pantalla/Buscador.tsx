import type { ReactNode } from "react";

import { Embudo, Lupa } from "./Iconos";
import estilos from "./pantalla.module.css";

/** Buscador y, aparte, los filtros que no son el estado. Rigen mientras se escribe o se elige. */
export function Buscador({
  texto,
  etiqueta,
  deshabilitado = false,
  valor,
  alEscribir,
  children,
}: {
  texto: string;
  etiqueta?: string | undefined;
  deshabilitado?: boolean;
  valor: string;
  alEscribir: (valor: string) => void;
  children: ReactNode;
}) {
  return (
    <div className={estilos.busca}>
      {etiqueta && <span className={estilos.etiquetaBusca}>{etiqueta}</span>}
      <label>
        <Lupa />
        <input
          type="search"
          disabled={deshabilitado}
          value={valor}
          placeholder={texto}
          aria-label={etiqueta ?? texto}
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
