import { clases } from "../clases";
import type { Fallo } from "../resultado";
import estilos from "./pantalla.module.css";
import { Cabecera } from "./Piezas";

/** Cuando la API no dio los datos de la pantalla. */
export function Falla({ fallo, href }: { fallo: Fallo; href: string }) {
  const sinPermiso = fallo.estado === 403;
  return (
    <div className={estilos.angosto}>
      <Cabecera
        titulo={sinPermiso ? "No tenés permiso para ver esto" : "No pudimos cargar los datos"}
        bajada={
          sinPermiso
            ? "Si lo necesitás, pedíselo a quien administra."
            : fallo.estado === 429
              ? "Hay demasiados pedidos. Esperá un momento y probá de nuevo."
              : "Puede ser algo momentáneo. Esperá unos segundos y probá de nuevo."
        }
      />
      <a className={clases(estilos.boton, estilos.ancho)} href={sinPermiso ? "/panel" : href}>
        {sinPermiso ? "Volver al inicio" : "Reintentar"}
      </a>
    </div>
  );
}
