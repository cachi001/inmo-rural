import { entradas } from "../generado/menu";
import estilos from "./encabezado.module.css";
import { Logotipo } from "./Logotipo";
import { Menu } from "./Menu";

const DIBUJOS: Record<string, string> = {
  "/propiedades": "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z",
  "/propiedades?tipo=campo": "M3 20h18M4 20c2-6 6-9 8-9s6 3 8 9M12 11V5M12 6c2-2 4-2 5-1-1 2-3 2-5 1Z",
  "/propiedades?tipo=lote": "M4 6l7-2 9 3v12l-9-2-7 2zM11 4v13M4 12l16 1",
  "/nosotros": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18ZM12 11v5M12 8v.01",
  "/sumar": "M4 3h11v18H4zM15 9h5v12h-5M8 7h3M8 11h3M8 15h3",
};

/** La barra de arriba de las páginas públicas. En el teléfono el menú se abre a pantalla completa. */
export function Encabezado({ actual }: { actual?: string | undefined }) {
  return (
    <header className={`top ${estilos.barra}`}>
      <Logotipo />
      <div className={estilos.enlaces}>
        <Menu entradas={entradas} actual={actual} />
      </div>
      <a className="ingresar" href="/ingresar">
        Ingresar
      </a>
      {/* Un `details`: abre y cierra sin JavaScript. */}
      <details className={estilos.telefono}>
        <summary aria-label="Menú">
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <path className={estilos.rayas} d="M4 7h16M4 12h16M9 17h11" />
            <path className={estilos.cruz} d="M6 6l12 12M18 6 6 18" />
          </svg>
        </summary>
        <div className={estilos.hoja}>
          <Logotipo />
          <Menu entradas={entradas} actual={actual} dibujos={DIBUJOS} />
          <a className={`ingresar ${estilos.abajo}`} href="/ingresar">
            Ingresar
          </a>
        </div>
      </details>
    </header>
  );
}
