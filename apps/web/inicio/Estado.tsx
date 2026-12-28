import type { ReactNode } from "react";

import type { EstadoDelServicio } from "./consultarEstado";
import estilos from "./estado.module.css";

export function Estado({
  estado,
  accion,
}: {
  estado: EstadoDelServicio;
  accion: ReactNode;
}) {
  return (
    <section className={estilos.estado} aria-live="polite">
      {estado === "disponible" ? (
        <>
          <span className="badge ok">Disponible</span>
          <h1>El servicio está funcionando</h1>
          <p>Todavía no hay secciones para mostrar.</p>
        </>
      ) : (
        <>
          <span className="badge bad">No disponible</span>
          <h1>No pudimos conectarnos</h1>
          <p>Puede ser algo momentáneo. Esperá unos segundos y volvé a intentar.</p>
          {accion}
        </>
      )}
    </section>
  );
}
