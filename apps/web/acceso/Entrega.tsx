"use client";

import { useState } from "react";

import { clases } from "../comun/clases";
import { dia } from "../comun/fechas";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso, Pares } from "../comun/pantalla/Piezas";
import type { Acceso } from "./olvidar";

/** Los datos para pasarle a la persona. La contraseña se ve solo acá y una única vez. */
export function Entrega({
  persona,
  correo,
  acceso,
  listo,
  perfil,
  salida = "Listo",
}: {
  persona: string;
  correo?: string | undefined;
  acceso: Acceso;
  /** Adónde va «Listo». Carga otra página, así que la contraseña desaparece. */
  listo: string;
  perfil?: string;
  salida?: string;
}) {
  const [copiado, setCopiado] = useState<"" | "bien" | "mal">("");
  const datos = [
    ["Persona", perfil ? undefined : persona],
    ["Correo", correo],
    ["Perfil", perfil],
  ] as const;
  const salir = (
    <a className={clases(estilos.boton, estilos.ancho)} href={listo}>
      {salida}
    </a>
  );

  if (acceso.tipo !== "clave_temporal" || !acceso.clave) {
    return (
      <>
        {acceso.tipo === "cuenta_existente" ? (
          <Aviso tipo="informe">Ese correo ya tenía cuenta. Entra con la contraseña que ya usa.</Aviso>
        ) : (
          <Aviso tipo="atencion">
            La contraseña temporal ya se mostró y no se puede volver a ver. Si no la tenés, generá otra
            desde su detalle.
          </Aviso>
        )}
        <section className={estilos.caja}>
          <Pares datos={datos} />
        </section>
        <div className={clases(estilos.fila, estilos.acciones)}>{salir}</div>
      </>
    );
  }

  const { clave, vence_en } = acceso;
  const copiar = (texto: string) => {
    navigator.clipboard.writeText(texto).then(
      () => setCopiado("bien"),
      () => setCopiado("mal"),
    );
  };

  return (
    <section className={estilos.caja}>
      <Pares datos={datos} />
      <p className={estilos.rotulo}>Contraseña temporal</p>
      <div className={estilos.clave}>
        {/* Sin traducir: el traductor del navegador manda el texto afuera. */}
        <code translate="no">{clave}</code>
        <button type="button" className={estilos.boton} onClick={() => copiar(clave)}>
          Copiar
        </button>
      </div>
      <p className={estilos.tenue}>
        Se muestra una sola vez{vence_en && ` y vence el ${dia(vence_en)}`}. Al entrar, la persona tiene
        que elegir una nueva.
      </p>
      <div className={clases(estilos.fila, estilos.acciones)}>
        {correo && (
          <button
            type="button"
            className={clases(estilos.boton, estilos.secundario, estilos.ancho)}
            onClick={() => copiar(`Correo: ${correo}\nContraseña temporal: ${clave}`)}
          >
            Copiar correo y contraseña
          </button>
        )}
        {salir}
      </div>
      <p className={estilos.tenue} role="status">
        {copiado === "bien" && "Copiado."}
        {copiado === "mal" && "No pudimos copiar. Seleccioná la contraseña y copiala a mano."}
      </p>
    </section>
  );
}
