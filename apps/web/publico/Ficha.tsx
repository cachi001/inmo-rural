import { Icono } from "../catalogo/Icono";
import type { ReactNode } from "react";

import { Mapa } from "../ubicacion/Mapa";
import { CopiarEnlace, Imprimir } from "./Acciones";
import type { Antecedente, Ficha } from "./api";
import { regreso } from "../catalogo/busqueda";
import { OPERACIONES, TIPOS } from "../cartera/ficha";
import { Consultar } from "./Consultar";
import { AVISO_RETIRADA, caracteristicasDe, vistaDe } from "./datos";
import { Galeria } from "./Galeria";
import { Hoja } from "./Hoja";
import { Codigo, Inmobiliaria } from "./Partes";
import e from "./publico.module.css";
import { UbicacionExacta } from "./UbicacionExacta";

const rutaDe = (ficha: Ficha) => new URL(ficha.url).pathname;

function Bloque({ titulo, children }: { titulo: string; children: ReactNode }) {
  return (
    <section className={e.bloque}>
      <h2>{titulo}</h2>
      {children}
    </section>
  );
}

export function FichaPublica({ ficha, volver }: { ficha: Ficha; volver?: string | string[] | undefined }) {
  const ruta = rutaDe(ficha);
  const origen = regreso(ruta, volver);
  const agencia = ruta.slice(0, ruta.lastIndexOf("/"));
  const vista = vistaDe(ficha);
  const punto = ficha.ubicacion?.punto?.coordinates;
  const [longitud, latitud] = punto ?? [];
  const exacta = ficha.ubicacion?.precision === "exacta";
  return (
    <>
      <article className={e.ficha} data-ancho>
        <a className={e.volver} href={origen.href}>← {origen.texto}</a>
        <div className={e.titulo}>
          <div>
            <h1>{ficha.titulo}</h1>
            <p className={`muted ${e.zona}`}><Icono de="lugar" />{ficha.zona} · Ref. {ficha.referencia.toUpperCase()}</p>
          </div>
          <details className={e.compartir}>
            <summary className="btn">Compartir y QR</summary>
            <div className={e.acciones}>
              <CopiarEnlace url={ficha.url} />
              <a className="btn" href={`${ruta}/qr`}>Código QR</a>
              <Imprimir />
            </div>
          </details>
        </div>
        <div className={e.columnas}>
          <Galeria ficha={ficha} />
          <aside className={e.precio} aria-label="Precio y contacto">
            <div className={e.meta}>
              <span>{TIPOS[ficha.tipo]} en {OPERACIONES[ficha.operacion].toLowerCase()}</span>
              <b>{vista.superficie}</b>
            </div>
            <b className={e.monto}><span className={e.soloLectura}>Precio total: </span>{vista.precio}</b>
            {vista.porHectarea && <p className="muted">{vista.porHectarea}</p>}
            <p className={e.estado}><Icono de="check" /> Disponible</p>
            <a href={agencia} className={e.agencia} aria-description="Ver propiedades de la inmobiliaria">
              <Inmobiliaria nombre={ficha.agencia} sobre="Publica" />
              <span aria-hidden="true">→</span>
            </a>
            <Consultar ficha={ficha} />
          </aside>
          <div>
            {ficha.descripcion && (
              <Bloque titulo="Sobre la propiedad">
                <p className={e.relato}>{ficha.descripcion}</p>
              </Bloque>
            )}
            <Bloque titulo="Características">
              <dl className={e.caracteristicas}>
                {caracteristicasDe(ficha).map(([clave, valor]) => (
                  <div key={clave}>
                    <dt>{clave}</dt>
                    <dd>{valor}</dd>
                  </div>
                ))}
              </dl>
            </Bloque>
            {ficha.destacados && ficha.destacados.length > 0 && (
              <Bloque titulo="Destacados">
                <ul className={e.destacados}>
                  {ficha.destacados.map((d) => (
                    <li key={d}>{d}</li>
                  ))}
                </ul>
              </Bloque>
            )}
            {exacta && (
              <Bloque titulo="Ubicación">
                <UbicacionExacta ficha={ficha} />
              </Bloque>
            )}
            {!exacta && longitud !== undefined && latitud !== undefined && (
              <Bloque titulo="Ubicación">
                <Mapa chico alPublico puntos={{ publico: [longitud, latitud] }} sinMapa="El resto de la ficha se puede usar igual." />
                <p className={`muted ${e.chica} ${e.nota}`}>
                  <b>{ficha.zona}</b> · Zona aproximada: no marca la entrada ni el lugar exacto. La inmobiliaria te indica cómo
                  llegar.
                </p>
              </Bloque>
            )}
            {punto && <a className="btn" href={`${ruta}/recorrido`}>Recorrido 3D</a>}
            <a className={e.volver} href={agencia}>Más de {ficha.agencia} →</a>
          </div>
        </div>
      </article>
      <Hoja ficha={ficha} />
    </>
  );
}

/** Una tarjeta sola en el medio: el QR y los avisos. */
function Tarjeta({ impresa = true, children }: { impresa?: boolean; children: ReactNode }) {
  return (
    <div className={`${e.centro} ${impresa ? "" : e.soloPantalla}`} data-ancho>
      <section className={e.tarjeta}>{children}</section>
    </div>
  );
}

/** El QR para compartir o imprimir. Solo de una oferta disponible. */
export function PaginaDeCodigo({ ficha }: { ficha: Ficha }) {
  return (
    <>
      <Tarjeta impresa={false}>
        <Inmobiliaria nombre={ficha.agencia} />
        <h1>{ficha.titulo}</h1>
        <p className={`muted ${e.chica}`}>ref. {ficha.referencia}</p>
        <Codigo url={ficha.url} />
        <p className={`muted ${e.chica}`}>Lleva siempre a esta propiedad y muestra si sigue disponible.</p>
        <div className={e.acciones}>
          <Imprimir texto="Imprimir ficha" principal />
          <a className="btn" href={rutaDe(ficha)}>
            Volver a la ficha
          </a>
        </div>
      </Tarjeta>
      <Hoja ficha={ficha} />
    </>
  );
}

const ESTADOS: Record<Antecedente["estado"], [string, string]> = {
  reservada: ["Reservada", "warn"],
  vendida: ["Vendida", "done"],
  alquilada: ["Alquilada", "done"],
};
function Alternativas() {
  return <a className={`btn primary ${e.alternativas}`} href="/propiedades">Explorar propiedades</a>;
}

/** Reservada o cerrada: solo un aviso, sin datos comerciales. */
export function AvisoDeAntecedente({ antecedente }: { antecedente: Antecedente }) {
  const [nombre, color] = ESTADOS[antecedente.estado];
  return (
    <Tarjeta>
      <span className={`badge ${color}`}>{nombre}</span>
      <h1>{antecedente.mensaje.replace(/\.$/, "")}</h1>
      <p className="muted">La referencia {antecedente.referencia.toUpperCase()} ya no está disponible para una nueva consulta.</p>
      <Alternativas />
    </Tarjeta>
  );
}

/** No se distingue oculta de inexistente: decirlo revelaría lo que la inmobiliaria no muestra. */
export function AvisoNoEncontrada() {
  return (
    <Tarjeta>
      <h1>No encontramos esta página</h1>
      <p className="muted">Puede que la propiedad ya no esté publicada. Revisá el enlace o consultá a la inmobiliaria.</p>
    </Tarjeta>
  );
}

/** Retirada: un aviso neutro, sin nada de la oferta. */
export function AvisoDeRetiro() {
  return (
    <Tarjeta>
      <Icono de="buscar" />
      <h1>{AVISO_RETIRADA}</h1>
      <p className="muted">Podés seguir explorando las propiedades disponibles.</p>
      <Alternativas />
    </Tarjeta>
  );
}
