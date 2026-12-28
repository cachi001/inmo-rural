import { SignOutButton } from "@clerk/nextjs";
import type { ReactNode } from "react";

import { NOMBRE_DE_MARCA } from "../comun/marca";
import type { Acceso } from "../ingreso/consultarSesion";
import { Icono } from "./Icono";
import estilos from "./panel.module.css";

const PERFIL = { encargado: "Encargado", vendedor: "Vendedor", colaborador: "Colaborador" } as const;

/** Barra del panel, como en la maqueta. El menú lleva solo las secciones construidas. */
export function Marco({
  acceso,
  accesos,
  persona,
  children,
}: {
  acceso: Acceso;
  accesos: readonly Acceso[];
  persona: string;
  children: ReactNode;
}) {
  const seccion = (
    <a className={estilos.it} href={`/panel/${acceso.slug}`} aria-current="page">
      <Icono nombre="propiedades" />
      <span>Propiedades</span>
    </a>
  );
  return (
    <div className={estilos.app}>
      <nav className={estilos.side} aria-label="Panel">
        <a className={estilos.brand} href={`/panel/${acceso.slug}`}>
          <svg viewBox="0 0 34 20" fill="none" stroke="currentColor" strokeWidth="3.4" strokeLinecap="round" aria-hidden="true">
            <path d="M2 14c6-6 12-6 17-2s9 3 13-1" />
            <path d="M2 7c5-5 11-6 16-3" opacity=".5" />
          </svg>
          {NOMBRE_DE_MARCA}
        </a>
        <details className={estilos.sw} name="lado">
          <summary aria-label="Cambiar de inmobiliaria">
            <Icono nombre="inmobiliaria" />
            <span className={estilos.who}>
              <small>Inmobiliaria</small>
              <b>{acceso.nombre.replace(/^Inmobiliaria /, "")}</b>
            </span>
            <Icono nombre="flecha" />
          </summary>
          <div className={estilos.pop}>
            {accesos.map((a) => (
              <a
                key={a.membresia_id}
                className={estilos.opcion}
                href={`/panel/${a.slug}`}
                aria-current={a.slug === acceso.slug ? "true" : undefined}
              >
                <b>{a.nombre}</b>
                <small>{PERFIL[a.perfil]}</small>
              </a>
            ))}
          </div>
        </details>
        {seccion}
        <details className={estilos.navm} name="lado">
          <summary aria-label="Abrir el menú">
            <Icono nombre="menu" />
          </summary>
          <div>{seccion}</div>
        </details>
        <details className={estilos.user} name="lado">
          <summary aria-label="Tu cuenta">
            <span className={estilos.av}>
              <Icono nombre="perfil" />
            </span>
            <span className={estilos.who}>
              <b>{persona}</b>
              <small>{PERFIL[acceso.perfil]}</small>
            </span>
            <Icono nombre="flecha" />
          </summary>
          <div className={estilos.pop}>
            <SignOutButton redirectUrl="/ingresar">
              <button type="button" className={estilos.salir}>
                <Icono nombre="salir" /> Cerrar sesión
              </button>
            </SignOutButton>
          </div>
        </details>
      </nav>
      <main className={estilos.main}>{children}</main>
    </div>
  );
}
