import { OPERACIONES, TIPOS } from "../cartera/ficha";
import type { Antecedente, Ficha } from "./api";
import { AVISO_RETIRADA, vistaDe } from "./datos";
import e from "./publico.module.css";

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

/** La ficha: fotos, título, zona, superficie, precio y contacto. Sin mapa. */
export function FichaPublica({ ficha }: { ficha: Ficha }) {
  const vista = vistaDe(ficha);
  const caracteristicas: [string, string][] = [
    ["Operación", OPERACIONES[ficha.operacion]],
    ["Tipo", TIPOS[ficha.tipo]],
    ["Superficie", vista.superficie],
    ...(ficha.financiacion ? ([["Financiación", ficha.financiacion]] satisfies [string, string][]) : []),
  ];
  return (
    <article className={e.ficha}>
      <div className={e.titlebar}>
        <div>
          <h1>{ficha.titulo}</h1>
          <p className={e.muted}>
            {ficha.zona} · ref. {ficha.referencia}
          </p>
        </div>
      </div>
      <Galeria titulo={ficha.titulo} imagenes={ficha.imagenes} />
      <div className={e.two}>
        <div>
          {ficha.descripcion && (
            <section className={e.block}>
              <h2>Sobre la propiedad</h2>
              <p>{ficha.descripcion}</p>
            </section>
          )}
          <section className={e.block}>
            <h2>Características</h2>
            <dl className={e.specs}>
              {caracteristicas.map(([clave, valor]) => (
                <div key={clave}>
                  <dt>{clave}</dt>
                  <dd>{valor}</dd>
                </div>
              ))}
            </dl>
          </section>
          {ficha.destacados && ficha.destacados.length > 0 && (
            <section className={e.block}>
              <h2>Destacados</h2>
              <ul>
                {ficha.destacados.map((d) => (
                  <li key={d}>{d}</li>
                ))}
              </ul>
            </section>
          )}
        </div>
        <aside className={e.price} aria-label="Precio y contacto">
          <span className={`${e.muted} ${e.small}`}>Precio total</span>
          <b className={e.big}>{vista.precio}</b>
          {vista.porHectarea && <p className={`${e.muted} ${e.small}`}>{vista.porHectarea}</p>}
          <span className={e.st}>Disponible</span>
          <div className={e.kv}>
            <span>Superficie</span>
            <b>{vista.superficie}</b>
          </div>
          <div className={e.kv}>
            <span>Publica</span>
            <b>{ficha.agencia}</b>
          </div>
          <div className={e.kv}>
            <span>Contacto</span>
            <b>{ficha.contacto}</b>
          </div>
        </aside>
      </div>
    </article>
  );
}

const ESTADOS: Record<Antecedente["estado"], string> = {
  reservada: "Reservada",
  vendida: "Vendida",
  alquilada: "Alquilada",
};

/** Reservada o cerrada: solo un aviso, sin datos comerciales. */
export function AvisoDeAntecedente({ antecedente }: { antecedente: Antecedente }) {
  return (
    <section className={e.aviso}>
      <span className={`${e.st} ${e.res}`}>{ESTADOS[antecedente.estado]}</span>
      <h1>{antecedente.mensaje}</h1>
      <p className={e.muted}>ref. {antecedente.referencia}</p>
    </section>
  );
}

/** No se distingue oculta de inexistente: decirlo revelaría lo que la inmobiliaria no muestra. */
export function AvisoNoEncontrada() {
  return (
    <section className={e.aviso}>
      <h1>No encontramos esta página</h1>
      <p className={e.muted}>Puede que la propiedad ya no esté publicada. Consultá a la inmobiliaria.</p>
    </section>
  );
}

/** Retirada: un aviso neutro, sin nada de la oferta. */
export function AvisoDeRetiro() {
  return (
    <section className={e.aviso}>
      <h1>{AVISO_RETIRADA}</h1>
      <p className={e.muted}>Consultá a la inmobiliaria por otras propiedades.</p>
    </section>
  );
}
