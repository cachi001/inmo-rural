"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { type ReactNode, useEffect, useRef } from "react";
import { Icono } from "./Icono";
import { SECCIONES } from "./Pasos";
import { SalidaDelEditor } from "./SalidaDelEditor";
import { GuardadoEnSesion } from "./GuardadoEnSesion";
import { VistaPrevia } from "./VistaPrevia";
import type { Campos } from "./ficha";
import ui from "./carga.module.css";

export function IndicadorDeCarga({ base, actual, pendientes }: {
  base: string | undefined;
  actual: "Datos" | "Ubicación" | "Fotos" | "Revisión";
  pendientes?: readonly string[];
}) {
  const paso = SECCIONES.findIndex(([nombre]) => nombre === actual);
  return (
    <nav className={ui.pasos} aria-label="Pasos de carga">
      {SECCIONES.map(([nombre, , tramo], i) => {
        const contenido = <><b aria-hidden="true">{i < paso && !pendientes?.includes(nombre) ? <Icono nombre="tilde" /> : i + 1}</b>{nombre}</>;
        if (i === paso) return <span key={nombre} aria-current="step">{contenido}</span>;
        return base ? <Link key={nombre} href={base + "/" + tramo}>{contenido}</Link>
          : <span key={nombre} aria-disabled="true">{contenido}</span>;
      })}
    </nav>
  );
}

export function PasoCarga({
  destino, paso, campos, cambiado, ocupado, bloqueado, conflicto = false, fallo, guardar, children, portada, continuar, volver = false,
  navegar, apertura, resumenFotos,
}: {
  destino: { slug: string; titulo: string; oferta: { referencia: string }; revision: { estado: string } };
  paso: "Ubicación" | "Fotos";
  campos: Campos | undefined;
  cambiado: boolean;
  ocupado: boolean;
  bloqueado: boolean;
  conflicto?: boolean;
  fallo?: string | undefined;
  guardar: (ruta: string) => void;
  children: ReactNode;
  portada: string | undefined;
  continuar: string;
  volver?: boolean;
  navegar?: (ruta: string) => void;
  resumenFotos?: string | undefined;
  apertura?: "abriendo" | "demora" | undefined;
}) {
  const router = useRouter();
  const ficha = useRef<HTMLElement>(null);
  useEffect(() => {
    if (fallo || conflicto) ficha.current?.querySelector('[role="alert"]')?.scrollIntoView({ block: "center" });
  }, [fallo, conflicto]);
  const cartera = "/panel/" + destino.slug;
  const base = cartera + "/propiedad/" + destino.oferta.referencia;
  const borrador = destino.revision.estado === "borrador";
  const atras = base + (paso === "Fotos" ? "/ubicacion" : "/editar");
  const proximo = base + (volver || paso === "Fotos" ? "/revision" : "/fotos");
  const ir = (ruta: string) => {
    if (ocupado || conflicto) return;
    if (cambiado && !bloqueado) guardar(ruta);
    else if (navegar) navegar(ruta);
    else router.push(ruta);
  };
  return (
    <div className={ui.carga}>
      {/* Al abrir Revisión ya se guardó. No interceptar el enlace de recuperación. */}
      <SalidaDelEditor cambiado={cambiado} guardando={ocupado && !apertura} conflicto={conflicto}
        guardar={guardar} descartar={(ruta) => router.push(ruta)} />
      <div className={ui.cabecera}>
        <Link href={cartera}><Icono nombre="volver" /> Propiedades</Link>
        {!bloqueado && <button type="button" disabled={ocupado || conflicto} onClick={() => ir(cartera)}>
          <Icono nombre="guardar" /> Guardar y salir
        </button>}
      </div>
      <div className={ui.titulo}>
        <h1>{destino.titulo}</h1>
        <span className={ui.estado}>{borrador ? "Borrador" : "Solo lectura"}</span>
        <span className={ui.avance} role="status">
          {apertura ? null : ocupado ? "Procesando…" : cambiado ? "Cambios sin guardar" : <GuardadoEnSesion ruta={base} />}
        </span>
      </div>
      <IndicadorDeCarga base={base} actual={paso} />
      <div className={ui.columnas}>
        <section ref={ficha} className={ui.ficha}>
          {children}
          <div className={paso === "Fotos" && !bloqueado && !apertura
            ? `${ui.acciones} ${ui.avanceMovil}` : ui.acciones}>
            {resumenFotos && !apertura && <span className={ui.resumenFotos}>{resumenFotos}</span>}
            <Link className={ui.secundario} href={atras}><Icono nombre="volver" /> Atrás</Link>
            {apertura !== "demora" && (
              <button type="button" className={ui.primario} disabled={ocupado || conflicto} onClick={() => ir(proximo)}>
                {apertura ? "Abriendo Revisión…" : (
                  <>
                    {volver ? cambiado ? "Guardar y volver a revisión" : "Volver a revisión" : bloqueado ? "Continuar" : continuar} <Icono nombre="seguir" />
                  </>
                )}
              </button>
            )}
          </div>
        </section>
        {campos && <VistaPrevia campos={campos} propiedad={base} borrador={borrador} portada={portada} paso={paso} />}
      </div>
    </div>
  );
}
