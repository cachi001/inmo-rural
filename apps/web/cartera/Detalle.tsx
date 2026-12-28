import Link from "next/link";
import type { ReactNode } from "react";

import { datosDe, estadoDe, type Oferta, type Revision, type Tipo } from "./ficha";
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
}: {
  slug: string;
  oferta: Oferta;
  tipo: Tipo;
  revision: Revision | undefined;
  /** La publicación y el historial (C-08). */
  publicacion?: ReactNode;
  /** Lo que se acaba de hacer, como «Publicada». */
  aviso?: string | undefined;
}) {
  const contenido = revision?.contenido;
  const estado = estadoDe(oferta);
  // La revisión enviada se mira en la revisión y no en el estado comercial: una reservada también puede estar enviada.
  const enviada = revision?.estado === "en_revision" || estado.grupo === "en_revision";
  const editable = !enviada && estado.grupo !== "vendida" && estado.texto !== "Retirada";
  const base = `/panel/${slug}/propiedad/${oferta.referencia}`;
  // Una sola acción va en un botón; dos, en un desplegable.
  const revisar = revision && revision.estado !== "aprobada";
  const editarBoton = (
    <Link className={estilos.btn} href={`${base}/editar`}>
      <Icono nombre="editar" /> Editar
    </Link>
  );
  const revisarBoton = (
    <Link className={estilos.btn} href={`${base}/revision`}>
      <Icono nombre="aprobar" /> Revisar
    </Link>
  );
  return (
    <>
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
            {[oferta.referencia.toUpperCase(), contenido?.zona].filter(Boolean).join(" · ")}
          </p>
        </div>
        <div className={estilos.row}>
          {editable && revisar ? (
            <details className={estilos.acciones}>
              <summary className={estilos.btn}>
                Acciones <Icono nombre="abajo" />
              </summary>
              <div className={estilos.desp}>
                <Link href={`${base}/editar`}>
                  <b>
                    <Icono nombre="editar" /> Editar
                  </b>
                  <small>Cambiar los datos del borrador</small>
                </Link>
                <Link href={`${base}/revision`}>
                  <b>
                    <Icono nombre="aprobar" /> Revisar
                  </b>
                  <small>Ver qué falta, dar el permiso y enviar</small>
                </Link>
              </div>
            </details>
          ) : editable ? (
            editarBoton
          ) : (
            revisar && revisarBoton
          )}
        </div>
      </div>
      <div className={publicacion ? estilos.cols : undefined}>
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
      {publicacion && <div>{publicacion}</div>}
      </div>
      {aviso && (
        <p className={estilos.listo} role="status">
          {aviso}
        </p>
      )}
    </>
  );
}
