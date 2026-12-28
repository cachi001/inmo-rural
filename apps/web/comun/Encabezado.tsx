import { entradas } from "../generado/menu";
import { Logotipo } from "./Logotipo";
import { Menu } from "./Menu";

/** La barra de arriba de las páginas públicas. */
export function Encabezado() {
  return (
    <header className="top">
      <Logotipo />
      <Menu entradas={entradas} />
      <a className="ingresar" href="/ingresar">
        Ingresar
      </a>
    </header>
  );
}
