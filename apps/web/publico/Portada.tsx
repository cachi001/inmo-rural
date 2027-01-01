/** La portada y las páginas informativas, como en las maquetas de C-04. Sin JavaScript propio. */
import type { ReactNode } from "react";

import { LARGO_DE_ZONA, RANGOS } from "../catalogo/busqueda";
import type { Tarjeta } from "../catalogo/datos";
import { NOMBRE_DE_MARCA } from "../comun/marca";
import e from "./portada.module.css";

const VALORES: [string, string, string][] = [
  [
    "Información al día",
    "Antes de compartir una propiedad se comprueba que siga disponible y con el precio vigente.",
    "M5 6h14v14H5zM5 10h14M8 3v5M16 3v5M9 15l2 2 4-4",
  ],
  [
    "Solo lo aprobado",
    "Cada publicación la revisa y la aprueba el responsable de la inmobiliaria.",
    "M9 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM3 20c0-3 3-5 6-5s6 2 6 5M16 5a3 3 0 0 1 0 6M18 15c2 1 3 3 3 5",
  ],
  [
    "Ubicación cuidada",
    "El punto privado de una propiedad no se muestra en las pantallas públicas.",
    "M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11ZM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Z",
  ],
  [
    "Cada uno lo suyo",
    "Una inmobiliaria no ve las propiedades ni los datos de otra.",
    "M4 3h11v18H4zM15 9h5v12h-5M8 7h3M8 11h3M8 15h3",
  ],
];

/** Las fotos de muestra de las maquetas. Autor y licencia: fotos-portada.md. */
const FOTO_CAMPO = "/portada/campo.jpg";
const FOTO_CASA = "/portada/casa.jpg";

function Creditos({ inicio = false }: { inicio?: boolean }) {
  return (
    <aside className={e.creditos} aria-label="Créditos de las fotografías">
      <b>{inicio ? "Fotos de muestra" : "Foto de muestra"} · Recorte para web</b>
      {inicio && (
        <p>
          Campo de{" "}
          <a href="https://commons.wikimedia.org/wiki/File:Caballos_en_un_campo_de_Tandil_._-_panoramio.jpg" rel="noreferrer">
            Horacio_Fernandez
          </a>{" "}
          · <a href="https://creativecommons.org/licenses/by/3.0/" rel="license noreferrer">CC BY 3.0</a>
        </p>
      )}
      <p>
        Casa de{" "}
        <a href="https://commons.wikimedia.org/wiki/File:CasadeCampo-AvdonBoscoyRuta74-Tandil-1.jpg" rel="noreferrer">
          ezarate
        </a>{" "}
        · <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="license noreferrer">CC BY-SA 4.0</a>
      </p>
    </aside>
  );
}

function Valores() {
  return (
    <div className={e.valores}>
      {VALORES.map(([titulo, detalle, dibujo]) => (
        <div key={titulo}>
          <span className={e.punto}>
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <path d={dibujo} />
            </svg>
          </span>
          <h3>{titulo}</h3>
          <p>{detalle}</p>
        </div>
      ))}
    </div>
  );
}

function Seccion({ titulo, enlace, children }: { titulo: string; enlace?: [string, string]; children: ReactNode }) {
  return (
    <section className={e.seccion}>
      <header>
        <h2>{titulo}</h2>
        {enlace && (
          <a className="btn sm" href={enlace[1]}>
            {enlace[0]} →
          </a>
        )}
      </header>
      {children}
    </section>
  );
}

function Buscador() {
  return (
    <form className={e.buscador} action="/propiedades" method="get">
      <label>
        Zona
        <input name="zona" maxLength={LARGO_DE_ZONA} placeholder="Paraje o localidad" />
      </label>
      <label>
        Tipo
        <select name="tipo">
          <option value="">Campos y lotes</option>
          <option value="campo">Campos</option>
          <option value="casa">Casas</option>
          <option value="lote">Lotes</option>
        </select>
      </label>
      <label>
        Superficie
        <select name="sup">
          <option value="">Cualquiera</option>
          {Object.entries(RANGOS).map(([valor, { texto }]) => (
            <option key={valor} value={valor}>
              {texto}
            </option>
          ))}
        </select>
      </label>
      <button type="submit" className="btn primary">
        Buscar
      </button>
    </form>
  );
}

function Propiedad({ tarjeta }: { tarjeta: Tarjeta }) {
  return (
    <a className="card" href={tarjeta.href}>
      <div className="ph">
        {/* Decorativa: el título que sigue ya nombra la propiedad. */}
        {tarjeta.portada && <img className={e.foto} src={tarjeta.portada} alt="" loading="lazy" decoding="async" />}
      </div>
      <h3>{tarjeta.titulo}</h3>
      <p>
        {tarjeta.zona} · {tarjeta.inmobiliaria}
      </p>
      <p>{tarjeta.superficie}</p>
      <p className="pr">{tarjeta.precio}</p>
    </a>
  );
}

/** `aviso`: qué mostrar en lugar de las propiedades cuando la API no responde. */
export function Portada({ tarjetas, aviso }: { tarjetas: Tarjeta[]; aviso?: ReactNode }) {
  return (
    <div data-ancho>
      <section className={e.tapa}>
        <img className={e.fondo} src={FOTO_CAMPO} alt="" />
        <div className={e.ancho}>
          <h1>Encontrá tu campo o tu lote</h1>
          <Buscador />
        </div>
      </section>
      <div className={e.ancho}>
        {aviso ?? (
          <Seccion titulo="En venta ahora" enlace={["Ver todas", "/propiedades"]}>
            {tarjetas.length === 0 ? (
              <p className={e.vacio}>Todavía no hay propiedades publicadas.</p>
            ) : (
              <div className="cards">
                {tarjetas.map((tarjeta) => (
                  <Propiedad key={tarjeta.href} tarjeta={tarjeta} />
                ))}
              </div>
            )}
          </Seccion>
        )}
        <Seccion titulo="Sobre nosotros" enlace={["Conocer más", "/nosotros"]}>
          <p className={e.parrafo}>
            {NOMBRE_DE_MARCA} es una aplicación para que las inmobiliarias publiquen campos y lotes, y respondan
            consultas con información vigente.
          </p>
          <Valores />
        </Seccion>
        <div className={e.invitacion}>
          <div>
            <span className={e.chip}>Para inmobiliarias</span>
            <h2>¿Tenés una inmobiliaria?</h2>
            <p>Publicá tus campos y lotes con fotos, y respondé cada consulta con datos al día.</p>
            <ul>
              <li>Tu equipo carga y vos aprobás</li>
              <li>Enlace y código QR por propiedad</li>
              <li>Reservas y ventas en un solo lugar</li>
            </ul>
            <div className={e.botones}>
              <a className="btn primary" href="/sumar">
                Sumar mi inmobiliaria →
              </a>
              <a className="btn" href="/ingresar">
                Ya tengo cuenta
              </a>
            </div>
          </div>
          <img src={FOTO_CASA} alt="Casa de campo entre árboles" loading="lazy" />
        </div>
        <Creditos inicio />
      </div>
    </div>
  );
}

function Interior({ children, angosto = false }: { children: ReactNode; angosto?: boolean }) {
  return (
    <div data-ancho>
      <div className={`${e.ancho} ${e.interior} ${angosto ? e.angosto : ""}`}>
        <a className={e.volver} href="/">
          ← Inicio
        </a>
        {children}
      </div>
    </div>
  );
}

export function Nosotros() {
  return (
    <Interior>
      <div className={e.intro}>
        <div>
          <h1>Sobre nosotros</h1>
          <p>
            {NOMBRE_DE_MARCA} es una aplicación para que las inmobiliarias publiquen campos y lotes, y respondan
            consultas sin volver a juntar fotos y datos.
          </p>
          <p>Desde el teléfono se encuentra una oferta vigente y se comparte un texto revisado con su enlace.</p>
        </div>
        <img src={FOTO_CASA} alt="Casa de campo entre árboles" />
      </div>
      <Seccion titulo="Cómo trabajamos">
        <Valores />
      </Seccion>
      <Seccion titulo="Para quién es">
        <div className={e.publicos}>
          <div>
            <h3>Si buscás una propiedad</h3>
            <p>Ves lo publicado, sus fotos y su ubicación, y consultás a la inmobiliaria.</p>
            <a className="btn sm" href="/propiedades">
              Ver propiedades
            </a>
          </div>
          <div>
            <h3>Si tenés una inmobiliaria</h3>
            <p>Cargás con tu equipo, aprobás lo que se publica y controlás reservas y ventas.</p>
            <a className="btn sm" href="/sumar">
              Sumar mi inmobiliaria
            </a>
          </div>
        </div>
      </Seccion>
      <Creditos />
    </Interior>
  );
}

const PASOS: [string, string][] = [
  [
    "1. Registrás tu inmobiliaria",
    "Cargás sus datos, cómo te consultan los interesados y quién la va a administrar. No elegís contraseña.",
  ],
  ["2. La revisamos", "Mientras tanto queda pendiente y no se publica nada."],
  [
    "3. Publicás con tu equipo",
    "Cuando la aprobamos, te pasamos una contraseña temporal. Ingresás, elegís la tuya y cargás campos y lotes.",
  ],
];

export function Sumar() {
  return (
    <Interior angosto>
      <h1>Sumá tu inmobiliaria</h1>
      <p className={e.tenue}>Registrate y la revisamos antes de habilitarte.</p>
      <div className={e.pasos}>
        {PASOS.map(([titulo, detalle]) => (
          <div key={titulo}>
            <h2>{titulo}</h2>
            <p>{detalle}</p>
          </div>
        ))}
      </div>
      <div className={e.botones}>
        <a className="btn primary" href="/registrar">
          Registrar mi inmobiliaria
        </a>
        <a className="btn" href="/ingresar">
          Ya tengo cuenta
        </a>
      </div>
    </Interior>
  );
}
