import type { ReactNode } from "react";

import { Logotipo } from "../comun/Logotipo";
import estilos from "./ingreso.module.css";

/** La tarjeta de acceso de la maqueta: marca, título, contenido y pie. */
export function Tarjeta({
  titulo,
  bajada,
  pie,
  volver = true,
  salir,
  children,
}: {
  titulo: string;
  bajada?: ReactNode;
  pie?: ReactNode;
  volver?: boolean;
  /** Con la sesión abierta, la salida es cerrarla: volver al inicio no la cierra. */
  salir?: (() => void) | undefined;
  children: ReactNode;
}) {
  return (
    <main className={estilos.auth}>
      <div className={estilos.tarjeta}>
        <div className={estilos.cuerpo}>
          <Logotipo />
          <h1>{titulo}</h1>
          {bajada && <p className={estilos.nota}>{bajada}</p>}
          {children}
        </div>
        {pie && <div className={estilos.pie}>{pie}</div>}
      </div>
      {salir && (
        <button type="button" className={estilos.volver} onClick={salir}>
          Cerrar sesión
        </button>
      )}
      {volver && !salir && (
        <a className={estilos.volver} href="/">
          ← Volver al inicio
        </a>
      )}
    </main>
  );
}
