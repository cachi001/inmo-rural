import { Icono } from "./Icono";
import { clases } from "../comun/clases";
import e from "./catalogo.module.css";
import type { Pagina } from "./api";
import { cuenta, iniciales, tarjetasDe } from "./datos";
import { CambiarFiltros, Filtros } from "./Filtros";
import { type Busqueda, criterios, direccion } from "./busqueda";
import { Propiedad } from "./Propiedad";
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
      <a className={e.volver} href="/">← Inicio</a>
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
      <div className={e.barra}>
        <Filtros slug={slug} busqueda={busqueda} />
        {pagina && <b role="status">{cuenta(pagina.items.length, Boolean(busqueda.cursor ?? pagina.siguiente))}</b>}
        {Boolean(pagina?.items.length) && (
          <a className={clases(e.boton, e.segundo)} href={direccion(slug, { ...busqueda, mapa: !busqueda.mapa })}>
            <Icono de={busqueda.mapa ? "lista" : "mapa"} />
            {busqueda.mapa ? "Ver lista" : "Ver mapa"}
          </a>
        )}
      </div>
      {busqueda.puestos > 0 && (
        <nav className={e.criterios} aria-label="Filtros aplicados">
          {criterios(busqueda).map(({ texto, campos }, i) => (
            <a key={i} aria-label={`Quitar ${texto}`} href={direccion(slug, { campos, mapa: busqueda.mapa })}>
              {texto} <span aria-hidden="true">×</span>
            </a>
          ))}
          <a href={direccion(slug, { mapa: busqueda.mapa })}>Limpiar filtros</a>
        </nav>
      )}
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
    <div className={e.inmobiliaria}>
      <h1>Propiedades rurales</h1>
    </div>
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
  const volver = direccion(slug, busqueda);
  if (tarjetas.length === 0) {
    return (
      <section className={e.vacio}>
        <Icono de="buscar" />
        <h2>No encontramos propiedades con estos filtros</h2>
        <p className={e.tenue}>
          {campos.zona ? "Probá sin la zona para conservar los otros criterios." :
            campos.total || campos.hectarea ? "Al poner un precio máximo, se excluyen las propiedades a consultar." :
            "Quitá un criterio para ampliar la búsqueda."}
        </p>
        {campos.zona ? (
          <a className={e.boton} href={direccion(slug, { campos: { ...campos, zona: "" }, mapa })}>Quitar zona</a>
        ) : (
          <CambiarFiltros />
        )}
      </section>
    );
  }
  return (
    <>
      {mapa ? (
        <Mapa tarjetas={tarjetas} volver={volver} />
      ) : (
        <ul className={e.lista}>
          {tarjetas.map((tarjeta, indice) => (
            <li key={tarjeta.href}>
              <Propiedad tarjeta={tarjeta} volver={volver} prioritaria={indice === 0} />
            </li>
          ))}
        </ul>
      )}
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

/** No hay nada para mostrar y los filtros no son el problema. */
export function SinPropiedades({ general = false }: { general?: boolean }) {
  return (
    <div className={e.catalogo}>
      <a className={e.volver} href="/">← Inicio</a>
      <section className={clases(e.vacio, e.sinOfertas)}>
        <Icono de="buscar" />
        <h1>Todavía no hay propiedades publicadas</h1>
        <p className={e.tenue}>
          {general ? "Volvé a mirar más adelante." : "Podés explorar las publicaciones de otras inmobiliarias."}
        </p>
        {!general && <a className={e.boton} href="/propiedades">Explorar propiedades</a>}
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
