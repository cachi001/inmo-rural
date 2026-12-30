import { clases } from "../comun/clases";
import e from "./catalogo.module.css";
import type { Pagina } from "./api";
import { cuenta, iniciales, notaDelMapa, type Tarjeta, tarjetasDe } from "./datos";
import { Filtros } from "./Filtros";
import { type Busqueda, direccion } from "./busqueda";
import { Mapa } from "./Mapa";

/**
 * Los enlaces son `<a>` a propósito: cada página pública tiene su política de contenido, y solo el
 * catálogo habilita el mapa. Pasar de una a otra sin recargar arrastraría la política anterior.
 */
export function Catalogo({
  slug,
  inmobiliaria,
  busqueda,
  pagina,
}: {
  slug: string;
  /** Nada en la lista de todas; ahí `slug` es «propiedades». */
  inmobiliaria: string | undefined;
  busqueda: Busqueda;
  /** Nada si los filtros están mal: no se muestra un resultado que no corresponde. */
  pagina: Pagina | undefined;
}) {
  return (
    <div className={e.catalogo}>
      {inmobiliaria === undefined ? (
        <Encabezado />
      ) : (
        <div className={e.inmobiliaria}>
          <span className={e.monograma} aria-hidden="true">
            {iniciales(inmobiliaria)}
          </span>
          <h1>Propiedades de {inmobiliaria}</h1>
        </div>
      )}
      <Filtros slug={slug} busqueda={busqueda} />
      {pagina ? (
        <Resultados slug={slug} busqueda={busqueda} pagina={pagina} general={inmobiliaria === undefined} />
      ) : (
        <Revisar />
      )}
    </div>
  );
}

/** El de la lista de todas. */
function Encabezado() {
  return (
    <>
      <a className={e.volver} href="/">
        ← Inicio
      </a>
      <div className={e.inmobiliaria}>
        <h1>Todas las propiedades</h1>
      </div>
    </>
  );
}

function Revisar() {
  return (
    <section className={e.vacio}>
      <h2>Revisá los filtros</h2>
      <p className={e.tenue}>Corregí lo que está marcado para ver las propiedades.</p>
    </section>
  );
}

function Resultados({
  slug,
  busqueda,
  pagina,
  general,
}: {
  slug: string;
  busqueda: Busqueda;
  pagina: Pagina;
  general: boolean;
}) {
  const { campos, mapa, cursor } = busqueda;
  const tarjetas = tarjetasDe(general ? undefined : slug, pagina);
  const enElMapa = tarjetas.filter((t) => t.punto);
  if (tarjetas.length === 0) {
    return (
      <>
        <div className={e.barra}>
          <b role="status">{cuenta(0, false)}</b>
        </div>
        <section className={e.vacio}>
          <h2>No hay propiedades con esos filtros</h2>
          <p className={e.tenue}>
            Probá con otra superficie o quitá el precio máximo. Las que tienen precio a consultar no entran cuando ponés un
            máximo.
          </p>
          <a className={clases(e.boton, e.segundo)} href={direccion(slug, { mapa })}>
            Limpiar filtros
          </a>
        </section>
      </>
    );
  }
  return (
    <>
      <div className={e.barra}>
        <b role="status">{cuenta(tarjetas.length, Boolean(cursor ?? pagina.siguiente))}</b>
        <a className={clases(e.boton, e.segundo)} href={direccion(slug, { campos, mapa: !mapa, cursor })}>
          {mapa ? "Ocultar mapa" : "Ver en el mapa"}
        </a>
      </div>
      {mapa && (
        <>
          <Mapa tarjetas={enElMapa} />
          <p className={clases(e.tenue, e.chico, e.nota)}>{notaDelMapa(tarjetas.length - enElMapa.length)}</p>
        </>
      )}
      <ul className={e.lista}>
        {tarjetas.map((tarjeta) => (
          <li key={tarjeta.href}>
            <Propiedad tarjeta={tarjeta} />
          </li>
        ))}
      </ul>
      {(cursor || pagina.siguiente) && (
        <nav className={e.paginas} aria-label="Páginas">
          {cursor && (
            <a className={clases(e.boton, e.segundo)} href={direccion(slug, { campos, mapa })}>
              Volver al principio
            </a>
          )}
          {pagina.siguiente && (
            <a className={e.boton} href={direccion(slug, { campos, mapa, cursor: pagina.siguiente })}>
              Página siguiente
            </a>
          )}
        </nav>
      )}
    </>
  );
}

function Propiedad({ tarjeta }: { tarjeta: Tarjeta }) {
  return (
    <a className={e.tarjeta} href={tarjeta.href}>
      {/* Decorativa: el título que sigue ya nombra la propiedad. */}
      {tarjeta.portada && <img className={e.portada} src={tarjeta.portada} alt="" loading="lazy" decoding="async" />}
      <span className={e.clase}>{tarjeta.clase}</span>
      <h2>{tarjeta.titulo}</h2>
      <p className={e.tenue}>{tarjeta.zona}</p>
      {tarjeta.inmobiliaria && <p className={e.tenue}>{tarjeta.inmobiliaria}</p>}
      <p className={e.tenue}>{tarjeta.superficie}</p>
      <p className={e.precio}>{tarjeta.precio}</p>
      {tarjeta.porHectarea && <p className={clases(e.tenue, e.chico)}>{tarjeta.porHectarea}</p>}
      <p className={clases(e.tenue, e.chico)}>ref. {tarjeta.referencia}</p>
    </a>
  );
}

/** No hay nada para mostrar y los filtros no son el problema. */
export function SinPropiedades({ general = false }: { general?: boolean }) {
  return (
    <div className={e.catalogo}>
      {general ? (
        <Encabezado />
      ) : (
        <div className={e.inmobiliaria}>
          <h1>Propiedades</h1>
        </div>
      )}
      <section className={e.vacio}>
        <h2>Todavía no hay propiedades publicadas</h2>
        <p className={e.tenue}>
          {general ? "Volvé a mirar más adelante." : "Volvé a mirar más adelante o consultá a la inmobiliaria."}
        </p>
      </section>
    </div>
  );
}

export function Aviso({ titulo, detalle }: { titulo: string; detalle: string }) {
  return (
    <div className={e.centro}>
      <section className={e.aviso}>
        <h1>{titulo}</h1>
        <p className={e.tenue}>{detalle}</p>
      </section>
    </div>
  );
}
