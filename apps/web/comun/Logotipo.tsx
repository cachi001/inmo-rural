import { NOMBRE_DE_MARCA } from "./marca";

/** Logo y nombre, como en la maqueta. El mismo dibujo está en `design-system/assets/logo.svg`. */
export function Logotipo() {
  return (
    <a className="marca" href="/">
      <svg viewBox="0 0 34 20" width="28" height="17" fill="none" stroke="currentColor" strokeWidth="3.4" strokeLinecap="round" aria-hidden="true">
        <path d="M2 14c6-6 12-6 17-2s9 3 13-1" />
        <path d="M2 7c5-5 11-6 16-3" opacity=".5" />
      </svg>
      {NOMBRE_DE_MARCA}
    </a>
  );
}
