"use client";

/** La ficha completa de lo elegido, al costado del mapa. La lee de la API, que decide qué se ve. */
import { useEffect, useState, useSyncExternalStore } from "react";

import { type Ficha, type Lectura, leerFicha } from "../publico/api";
import { consultaDe } from "../publico/contacto";
import { caracteristicasDe, vistaDe } from "../publico/datos";
import { ESTADOS } from "./datos";
import e from "./recorrido.module.css";

export function DatosDeFicha({ ficha, slug }: { ficha: Ficha; slug: string }) {
  const vista = vistaDe(ficha);
  const consulta = consultaDe(ficha);
  const [portada, ...resto] = ficha.imagenes;
  return (
    <>
      {portada && <img className={e.portada} src={portada} alt={`${ficha.titulo}, portada`} />}
      {resto.length > 0 && (
        <div className={e.fotos}>
          {resto.map((src, i) => (
            <a key={src} href={src} target="_blank" rel="noreferrer">
              <img src={src} alt={`${ficha.titulo}, foto ${i + 2}`} loading="lazy" />
            </a>
          ))}
        </div>
      )}
      <h2>{ficha.titulo}</h2>
      <p className={e.tenue}>
        {ficha.zona} · ref. {ficha.referencia}
      </p>
      <p className={e.precio}>{vista.precio}</p>
      {vista.porHectarea && <p className={e.tenue}>{vista.porHectarea}</p>}
      {ficha.descripcion && <p className={e.relato}>{ficha.descripcion}</p>}
      <dl className={e.datos}>
        {caracteristicasDe(ficha).map(([clave, valor]) => (
          <div key={clave}>
            <dt>{clave}</dt>
            <dd>{valor}</dd>
          </div>
        ))}
      </dl>
      {ficha.destacados && ficha.destacados.length > 0 && (
        <ul className={e.destacados}>
          {ficha.destacados.map((d) => (
            <li key={d}>{d}</li>
          ))}
        </ul>
      )}
      <p className={e.tenue}>
        Publica <b>{ficha.agencia}</b>
      </p>
      {consulta ? (
        <a className="btn primary block" href={consulta.enlace} rel="noreferrer">
          {consulta.texto}
        </a>
      ) : (
        <p>
          Contacto: <b>{ficha.contacto}</b>
        </p>
      )}
      <a className={e.ver} href={`/${slug}/${ficha.referencia}`}>
        Abrir la ficha en su página
      </a>
    </>
  );
}

const ANGOSTO = "(max-width: 1199px)";
const alCambiarElAncho = (avisar: () => void) => {
  const consulta = window.matchMedia(ANGOSTO);
  consulta.addEventListener("change", avisar);
  return () => consulta.removeEventListener("change", avisar);
};

type Lote = { numero: string; estado: keyof typeof ESTADOS };

type Props = {
  slug: string;
  referencia: string;
  lote: Lote | undefined;
  pedida: boolean | undefined;
  alPedir: (abrir: boolean) => void;
};

export function PanelDeFicha({ slug, referencia, lote, pedida, alPedir }: Props) {
  const [leida, setLeida] = useState<{ referencia: string; lectura: Lectura | null }>();
  // Si no entra al costado, la ficha empieza plegada: primero se ve el mapa.
  const angosto = useSyncExternalStore(alCambiarElAncho, () => window.matchMedia(ANGOSTO).matches, () => false);
  const abierta = pedida ?? !angosto;
  useEffect(() => {
    let vigente = true;
    leerFicha(window.location.origin, slug, referencia)
      .then((lectura) => vigente && setLeida({ referencia, lectura }))
      .catch(() => vigente && setLeida({ referencia, lectura: null }));
    return () => {
      vigente = false;
    };
  }, [slug, referencia]);

  // Lo leído de otro lote no se muestra mientras llega el elegido.
  const lectura = leida?.referencia === referencia ? leida.lectura : undefined;
  return (
    <aside className={e.ficha} data-abierta={abierta} aria-label="Ficha de la propiedad">
      <button type="button" className={e.plegar} aria-expanded={abierta} onClick={() => alPedir(!abierta)}>
        {abierta ? "Ocultar ficha" : "Ver ficha"}
      </button>
      {abierta && (
        <div className={e.hoja}>
          {lote && (
            <p className={e.cabecera} data-estado={lote.estado}>
              <span className={e.numero}>{lote.numero}</span>
              <b className={e.estado}>{ESTADOS[lote.estado].texto}</b>
            </p>
          )}
          {lectura === undefined && <p className={e.tenue}>Cargando la ficha…</p>}
          {lectura === null && <p>No se pudo cargar la ficha. Probá de nuevo.</p>}
          {lectura?.tipo === "ficha" && <DatosDeFicha ficha={lectura.ficha} slug={slug} />}
          {lectura?.tipo === "antecedente" && <p>{lectura.antecedente.mensaje}</p>}
          {(lectura?.tipo === "retirada" || lectura?.tipo === "no_encontrada") && <p>Esta propiedad ya no está publicada.</p>}
        </div>
      )}
    </aside>
  );
}
