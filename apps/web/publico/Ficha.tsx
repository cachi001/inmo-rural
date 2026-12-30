import type { ReactNode } from "react";

import { Mapa } from "../ubicacion/Mapa";
import { CopiarEnlace, Imprimir } from "./Acciones";
import type { Antecedente, Ficha } from "./api";
import { consultaDe } from "./contacto";
import { AVISO_RETIRADA, caracteristicasDe, superficieDe, vistaDe } from "./datos";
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

/** Las fotos en orden, con la portada primero. Las sirve la API, que revalida cada una al pedirla. */
function Galeria({ titulo, imagenes }: { titulo: string; imagenes: readonly string[] }) {
  if (imagenes.length === 0) return null;
  return (
    <section className={e.galeria} aria-label="Fotos">
      {imagenes.map((src, i) => (
        <img
          key={src}
          src={src}
          alt={i === 0 ? `${titulo}, portada` : `${titulo}, foto ${i + 1} de ${imagenes.length}`}
          className={i === 0 ? e.portada : undefined}
          loading={i === 0 ? "eager" : "lazy"}
        />
      ))}
    </section>
  );
}

function Consultar({ ficha }: { ficha: Ficha }) {
  const consulta = consultaDe(ficha);
  if (!consulta) {
    return (
      <div className={e.renglon}>
        <span>Contacto</span>
        <b>{ficha.contacto}</b>
      </div>
    );
  }
  return (
    <div className={e.consultar}>
      <a className="btn primary block" href={consulta.enlace} rel="noreferrer">
        {consulta.texto}
      </a>
      <p className={`muted ${e.chica}`}>El mensaje ya lleva la referencia.</p>
    </div>
  );
}

/** La ficha de una oferta publicada y disponible, con sus fotos (C-11b). */
export function FichaPublica({ ficha }: { ficha: Ficha }) {
  const vista = vistaDe(ficha);
  const punto = ficha.ubicacion?.punto?.coordinates;
  const [longitud, latitud] = punto ?? [];
  const exacta = ficha.ubicacion?.precision === "exacta";
  const conSuperficie = Boolean(ficha.tipo === "casa" ? ficha.cubierta_m2 : ficha.ofrecida_m2);
  return (
    <>
      <article className={e.ficha} data-ancho>
        <Inmobiliaria nombre={ficha.agencia} />
        <div className={e.titulo}>
          <div>
            <h1>{ficha.titulo}</h1>
            <p className="muted">
              {ficha.zona} · ref. {ficha.referencia}
            </p>
          </div>
          <div className={e.acciones}>
            <CopiarEnlace url={ficha.url} />
            <a className="btn" href={`${rutaDe(ficha)}/qr`}>
              Código QR
            </a>
            <Imprimir />
          </div>
        </div>
        <Galeria titulo={ficha.titulo} imagenes={ficha.imagenes} />
        <div className={e.columnas}>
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
          </div>
          <aside className={e.precio} aria-label="Precio y contacto">
            <span className={`muted ${e.chica}`}>{vista.precio === "A consultar" ? "Precio" : "Precio total"}</span>
            <b className={e.monto}>{vista.precio}</b>
            {vista.porHectarea && <p className={`muted ${e.chica}`}>{vista.porHectarea}</p>}
            <p className={e.estado}>
              <span className="badge ok">Disponible</span>
            </p>
            {conSuperficie && (
              <div className={e.renglon}>
                <span>Superficie</span>
                <b>{superficieDe(ficha)}</b>
              </div>
            )}
            <div className={e.renglon}>
              <span>Publica</span>
              <b>{ficha.agencia}</b>
            </div>
            <Consultar ficha={ficha} />
            {punto && (
              <a className={`btn block ${e.recorrido}`} href={`${rutaDe(ficha)}/recorrido`}>
                Recorrido 3D
              </a>
            )}
          </aside>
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
const OTRAS = "Consultá a la inmobiliaria por otras propiedades.";

/** Reservada o cerrada: solo un aviso, sin datos comerciales. */
export function AvisoDeAntecedente({ antecedente }: { antecedente: Antecedente }) {
  const [nombre, color] = ESTADOS[antecedente.estado];
  return (
    <Tarjeta>
      <span className={`badge ${color}`}>{nombre}</span>
      <h1>{antecedente.mensaje.replace(/\.$/, "")}</h1>
      <p className="muted">{OTRAS}</p>
      <p className={`muted ${e.chica} ${e.nota}`}>ref. {antecedente.referencia}</p>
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
      <h1>{AVISO_RETIRADA}</h1>
      <p className="muted">{OTRAS}</p>
    </Tarjeta>
  );
}
