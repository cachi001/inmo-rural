import type { ReactNode } from "react";

import { PERFIL } from "../panel/perfiles";
import type { Sesion } from "./consultarSesion";
import estilos from "./ingreso.module.css";
import { Tarjeta } from "./Tarjeta";

export function Panel({
  sesion,
  salir,
}: {
  sesion: Exclude<Sesion, { tipo: "clave-temporal" }>;
  salir: ReactNode;
}) {
  if (sesion.tipo === "accesos") {
    return (
      <Tarjeta titulo="¿Dónde querés entrar?">
        <ul className={estilos.lista}>
          {sesion.administra && (
            <li>
              <a className={estilos.elegir} href="/administracion">
                <b>Administración de InmoRural</b>
                <span className={estilos.nota}>Plataforma</span>
              </a>
            </li>
          )}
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
          ? "Pedile al encargado de tu inmobiliaria que habilite tu cuenta."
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
