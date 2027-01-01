import { SignOutButton } from "@clerk/nextjs";
import type { ReactNode } from "react";

import { NOMBRE_DE_MARCA } from "../comun/marca";
import type { Acceso } from "../ingreso/consultarSesion";
import { Atras } from "./Atras";
import { Icono } from "./Icono";
import estilos from "./panel.module.css";
import { Seccion } from "./Secciones";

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
  const base = `/panel/${acceso.slug}`;
  const inmobiliaria = acceso.nombre.replace(/^Inmobiliaria /, "");
  const cuenta = `${persona} ${PERFIL[acceso.perfil]}`;
  const secciones = (
    <>
      <Seccion href={base}>
        <Icono nombre="propiedades" />
        <span>Propiedades</span>
      </Seccion>
      {/* El colaborador no prepara respuestas; la API lo vuelve a decidir en cada acción. */}
      {acceso.perfil !== "colaborador" && (
        <Seccion href={`${base}/respuesta`} segmento="respuesta">
          <Icono nombre="respuesta" />
          <span>Responder consultas</span>
        </Seccion>
      )}
      {/* Solo el encargado aprueba; la API lo vuelve a decidir en cada acción. */}
      {acceso.perfil === "encargado" && (
        <Seccion href={`${base}/por-aprobar`} segmento="por-aprobar">
          <Icono nombre="aprobar" />
          <span>Por aprobar</span>
        </Seccion>
      )}
      {/* El colaborador no lleva el control de los canales; la API lo rechaza. */}
      {acceso.perfil !== "colaborador" && (
        <Seccion href={`${base}/canales`} segmento="canales">
          <Icono nombre="canales" />
          <span>Canales</span>
        </Seccion>
      )}
      {/* La API rechaza la lista de usuarios para el colaborador. */}
      {acceso.perfil !== "colaborador" && (
        <Seccion href={`${base}/usuarios`} segmento="usuarios">
          <Icono nombre="usuarios" />
          <span>Usuarios</span>
        </Seccion>
      )}
      <Seccion href={`${base}/inmobiliaria`} segmento="inmobiliaria">
        <Icono nombre="inmobiliaria" />
        <span>Mi inmobiliaria</span>
      </Seccion>
    </>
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
          <summary aria-label={`Inmobiliaria ${inmobiliaria} · Cambiar de inmobiliaria`}>
            <Icono nombre="inmobiliaria" />
            <span className={estilos.who}>
              <small>Inmobiliaria</small>{" "}
              <b>{inmobiliaria}</b>
            </span>
            <Icono nombre="abajo" />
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
        {secciones}
        <details className={estilos.navm} name="lado">
          <summary aria-label="Abrir el menú">
            <Icono nombre="menu" />
          </summary>
          <div>{secciones}</div>
        </details>
        <details className={estilos.user} name="lado">
          <summary aria-label={persona === "Tu cuenta" ? cuenta : `${cuenta} · Tu cuenta`}>
            <span className={estilos.av}>
              <Icono nombre="perfil" />
            </span>
            <span className={estilos.who}>
              <b>{persona}</b>{" "}
              <small>{PERFIL[acceso.perfil]}</small>
            </span>
            <Icono nombre="abajo" />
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
      <main className={estilos.main}>
        <Atras base={base} />
        {children}
      </main>
    </div>
  );
}
