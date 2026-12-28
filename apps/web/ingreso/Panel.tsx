import type { ReactNode } from "react";

import type { Sesion } from "./consultarSesion";
import estilos from "./ingreso.module.css";
import { Tarjeta } from "./Tarjeta";

/** Nombres que ve la persona para cada perfil del contrato. */
const PERFIL = { responsable: "Responsable", operador: "Operador", soporte: "Soporte" } as const;

export function Panel({ sesion, salir }: { sesion: Sesion; salir: ReactNode }) {
  if (sesion.tipo === "accesos") {
    return (
      <Tarjeta titulo="¿Dónde querés entrar?">
        <ul className={estilos.lista}>
          {sesion.accesos.map((acceso) => (
            <li key={acceso.membresia_id}>
              <a className={estilos.elegir} href={`/panel/${acceso.slug}`}>
                <b>{acceso.nombre}</b>
                <span className={estilos.nota}>{PERFIL[acceso.perfil]}</span>
              </a>
            </li>
          ))}
        </ul>
        <div className={estilos.acciones}>{salir}</div>
      </Tarjeta>
    );
  }
  const sinAcceso = sesion.tipo === "sin-acceso";
  return (
    <Tarjeta
      titulo={sinAcceso ? "Todavía no tenés acceso" : "No pudimos comprobar tu acceso"}
      bajada={
        sinAcceso
          ? "Pedile al responsable de tu inmobiliaria que habilite tu cuenta."
          : "Hasta confirmarlo no se muestra ningún dato."
      }
    >
      <div className={estilos.acciones}>
        <a className={estilos.boton} href="/panel">
          {sinAcceso ? "Volver a comprobar" : "Reintentar"}
        </a>
        {salir}
      </div>
    </Tarjeta>
  );
}
