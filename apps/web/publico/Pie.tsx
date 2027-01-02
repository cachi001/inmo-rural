import { Logotipo } from "../comun/Logotipo";
import { NOMBRE_DE_MARCA } from "../comun/marca";
import estilos from "./pie.module.css";

const COLUMNAS: [string, [string, string][]][] = [
  [
    "Explorar",
    [
      ["Todas las propiedades", "/propiedades"],
      ["Campos", "/propiedades?tipo=campo"],
      ["Casas", "/propiedades?tipo=casa"],
      ["Lotes", "/propiedades?tipo=lote"],
    ],
  ],
  [
    "Inmobiliarias",
    [
      ["Sumar la mía", "/sumar"],
      ["Ingresar", "/ingresar"],
    ],
  ],
  [NOMBRE_DE_MARCA, [["Sobre nosotros", "/nosotros"]]],
];

/** El pie de las páginas públicas. */
export function Pie() {
  return (
    <footer className={estilos.pie}>
      <div className={estilos.columnas}>
        <div>
          <Logotipo />
          <p>Campos, casas y lotes publicados por inmobiliarias, con información vigente.</p>
        </div>
        {COLUMNAS.map(([titulo, enlaces]) => (
          <nav key={titulo} aria-label={titulo}>
            <b>{titulo}</b>
            {enlaces.map(([texto, href]) => (
              <a key={href} href={href}>
                {texto}
              </a>
            ))}
          </nav>
        ))}
      </div>
      <div className={estilos.legal}>{NOMBRE_DE_MARCA}</div>
    </footer>
  );
}
