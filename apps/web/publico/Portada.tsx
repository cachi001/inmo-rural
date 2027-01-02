/** La portada y las páginas informativas, como en las maquetas de C-04. */
import type { ReactNode } from "react";

import { Propiedad } from "../catalogo/Propiedad";
import { Buscador } from "./Buscador";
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

/** Solo fotos fijas de fotos-portada.md. Las de oferta siempre pasan por la API. */
function FotoDelSitio({ campo = false, diferida = false }: { campo?: boolean; diferida?: boolean }) {
  const ruta = campo ? "/portada/campo" : "/portada/casa";
  const ancho = campo ? 768 : 640;
  // Una fuente por tamaño evita que el navegador pida primero la grande al calcular el ancho.
  const chica = campo ? "(max-width: 480px)" : "(max-width: 480px), (min-width: 900px) and (max-resolution: 1dppx)";
  return (
    <picture className={e.recurso}>
      <source type="image/avif" media={chica} srcSet={`${ruta}-${ancho}.avif`} />
      <source type="image/avif" srcSet={`${ruta}-1280.avif`} />
      <source type="image/webp" media={chica} srcSet={`${ruta}-${ancho}.webp`} />
      <source type="image/webp" srcSet={`${ruta}-1280.webp`} />
      <img className={campo ? e.fondo : undefined}
        src={`${ruta}.jpg`} alt={campo ? "" : "Casa de campo entre árboles"}
        width={1280} height={campo ? 960 : 855}
        loading={diferida ? "lazy" : "eager"} fetchPriority={diferida ? "low" : "high"} />
    </picture>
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
          <a className={e.enlace} href={enlace[1]}>
            {enlace[0]} →
          </a>
        )}
      </header>
      {children}
    </section>
  );
}

/** `aviso`: qué mostrar en lugar de las propiedades cuando la API no responde. */
export function Portada({ tarjetas, aviso }: { tarjetas: Tarjeta[]; aviso?: ReactNode }) {
  return (
    <div data-ancho>
      <section className={e.tapa}>
        <FotoDelSitio campo />
        <div className={e.ancho}>
          <h1>Encontrá tu próxima<br />propiedad rural</h1>
          <p>Campos, casas y lotes en venta y alquiler.</p>
          <Buscador />
        </div>
      </section>
      <div className={e.ancho}>
        {aviso ?? (
          <Seccion titulo="En venta ahora" enlace={["Ver todas en venta", "/propiedades?operacion=venta"]}>
            {tarjetas.length === 0 ? (
              <p className={e.vacio}>Todavía no hay propiedades publicadas.</p>
            ) : (
              <>
                <div className={e.ofertas}>
                  {tarjetas.map((tarjeta) => (
                    <Propiedad key={tarjeta.href} tarjeta={tarjeta} volver="/" />
                  ))}
                </div>
                <p className={e.aviso}>Cada publicación pasa por la revisión de la inmobiliaria.</p>
              </>
            )}
          </Seccion>
        )}
        <Seccion titulo="Sobre nosotros" enlace={["Conocer más", "/nosotros"]}>
          <p className={e.parrafo}>
            {NOMBRE_DE_MARCA} es una aplicación para que las inmobiliarias publiquen campos, casas y lotes, y respondan
            consultas con información vigente.
          </p>
          <Valores />
        </Seccion>
        <div className={e.invitacion}>
          <div>
            <span className={e.chip}>Para inmobiliarias</span>
            <h2>¿Tenés una inmobiliaria?</h2>
            <p>Publicá tus campos, casas y lotes con fotos, y respondé cada consulta con datos al día.</p>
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
          <FotoDelSitio diferida />
        </div>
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
            {NOMBRE_DE_MARCA} es una aplicación para que las inmobiliarias publiquen campos, casas y lotes, y respondan
            consultas sin volver a juntar fotos y datos.
          </p>
          <p>Desde el teléfono se encuentra una oferta vigente y se comparte un texto revisado con su enlace.</p>
        </div>
        <FotoDelSitio />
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
    "Cuando la aprobamos, te pasamos una contraseña temporal. Ingresás, elegís la tuya y cargás campos, casas y lotes.",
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
