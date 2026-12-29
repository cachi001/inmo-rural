import Link from "next/link";
import type { ReactNode } from "react";

import type { Comercial } from "../disponibilidad/cargar";
import { accionesDe, estaCerrada } from "../disponibilidad/datos";
import { Acciones, AvisoDeConflicto, type Enlace, Operar } from "../disponibilidad/Operar";
import { AvisosComerciales, CuadrosComerciales } from "../disponibilidad/Partes";
import type { Acceso } from "../ingreso/consultarSesion";
import { datosDe, dichoDelLoteo, estadoDe, type Oferta, type Revision, type Tipo } from "./ficha";
import { Icono, type NombreDeIcono } from "./Icono";
import estilos from "./panel.module.css";

const ICONO_DE: Partial<Record<string, NombreDeIcono>> = {
  Operación: "operacion",
  Tipo: "propiedades",
  Superficie: "superficie",
  "Precio por hectárea": "precio",
  "Precio total": "precio",
  Precio: "precio",
  Acceso: "camino",
  Agua: "agua",
  Mejoras: "mejoras",
};

export function Detalle({
  slug,
  oferta,
  tipo,
  revision,
  publicacion,
  aviso,
  perfil,
  comercial,
  nombres = new Map(),
}: {
  slug: string;
  oferta: Oferta;
  tipo: Tipo;
  revision: Revision | undefined;
  /** La publicación y el historial (C-08). */
  publicacion?: ReactNode;
  /** Lo que se acaba de hacer, como «Publicada». */
  aviso?: string | undefined;
  perfil: Acceso["perfil"];
  /** Reservas, cierre e importe según el perfil (C-12). */
  comercial: Comercial;
  nombres?: ReadonlyMap<string, string>;
}) {
  const contenido = revision?.contenido;
  const estado = estadoDe(oferta);
  // La revisión enviada se mira en la revisión y no en el estado comercial: una reservada también puede estar enviada.
  const enviada = revision?.estado === "en_revision" || estado.grupo === "en_revision";
  const abierta = !estaCerrada(oferta) && oferta.visibilidad !== "retirada";
  const sinAprobar = abierta && revision !== undefined && revision.estado !== "aprobada";
  const base = `/panel/${slug}/propiedad/${oferta.referencia}`;
  const reservada = oferta.disponibilidad === "reservada";
  const enlaces: Enlace[] = [];
  if (abierta && !enviada) {
    enlaces.push({
      texto: "Editar",
      detalle: reservada
        ? "Sigue reservada mientras se corrige"
        : oferta.visibilidad === "borrador"
          ? "Cambiar los datos del borrador"
          : "Cambiar los datos y enviarlos a revisión",
      href: `${base}/editar`,
      icono: "editar",
    });
  }
  if (revision) {
    enlaces.push({
      texto: "Fotos",
      detalle: perfil === "encargado" ? "Elegir, ordenar y autorizar las fotos" : "Subir, elegir y ordenar las fotos",
      href: `${base}/fotos`,
      icono: "foto",
    });
  }
  if (sinAprobar) {
    enlaces.push({
      texto: "Revisar",
      detalle: "Ver qué falta, dar el permiso y enviar",
      href: `${base}/revision`,
      icono: "aprobar",
    });
  }
  const reserva = comercial.operaciones?.reservas.find((r) => r.estado === "activa");
  const comercialPrimero = Boolean(reserva ?? comercial.operaciones?.cierre ?? comercial.origen);
  return (
    <Operar
      slug={slug}
      oferta={{
        id: oferta.id,
        version: oferta.version,
        referencia: oferta.referencia,
        operacion: oferta.operacion,
        disponibilidad: oferta.disponibilidad,
        visibilidad: oferta.visibilidad,
      }}
      nombre={contenido?.titulo ?? oferta.referencia.toUpperCase()}
      encargado={perfil === "encargado"}
      sinAprobar={sinAprobar}
      {...(reserva && { reservaId: reserva.id })}
    >
      <Link className={estilos.back} href={`/panel/${slug}`}>
        <Icono nombre="volver" /> Volver a Propiedades
      </Link>
      <div className={estilos.head}>
        <div>
          <h1>
            {contenido?.titulo ?? "Sin nombre"} <span className={`${estilos.st} ${estilos[estado.tono]}`}>{estado.texto}</span>
          </h1>
          <p className={`${estilos.muted} ${estilos.dato}`}>
            <Icono nombre="lugar" />
            {[oferta.referencia.toUpperCase(), dichoDelLoteo(oferta), contenido?.zona].filter(Boolean).join(" · ")}
          </p>
        </div>
        <div className={estilos.row}>
          <Acciones acciones={accionesDe(perfil, oferta)} enlaces={enlaces} />
        </div>
      </div>
      <AvisoDeConflicto
        siNo={<AvisosComerciales oferta={oferta} encargado={perfil === "encargado"} origen={comercial.origen} />}
      />
      <div className={`${estilos.cols} ${comercialPrimero ? estilos.comercialPrimero : ""}`}>
        <div className={estilos.box}>
          <h2>
            <Icono nombre="datos" /> Datos
          </h2>
          <dl className={estilos.specs}>
            {datosDe(oferta, tipo, contenido).map(([nombre, valor]) => (
              <div key={nombre}>
                <dt>
                  <Icono nombre={ICONO_DE[nombre] ?? "datos"} />
                  {nombre}
                </dt>
                <dd>{valor}</dd>
              </div>
            ))}
          </dl>
          {contenido?.descripcion && <p className={estilos.conAire}>{contenido.descripcion}</p>}
        </div>
        <div className={estilos.lado}>
          <div>
            <CuadrosComerciales comercial={comercial} nombres={nombres} />
          </div>
          {publicacion && <div>{publicacion}</div>}
        </div>
      </div>
      {aviso && (
        <p className={estilos.listo} role="status">
          {aviso}
        </p>
      )}
    </Operar>
  );
}
