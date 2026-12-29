"use client";

import { useState } from "react";

import { Codigo } from "../ingreso/Codigo";
import estilos from "../ingreso/ingreso.module.css";
import { Tarjeta } from "../ingreso/Tarjeta";

/**
 * El paso anterior a elegir la contraseña.
 * Quien dio el alta conoce la contraseña temporal, pero no recibe este código.
 */
export function ConfirmarCorreo({
  enviar,
  confirmar,
  salir,
}: {
  enviar: () => Promise<boolean>;
  confirmar: (codigo: string) => Promise<boolean>;
  salir: () => void;
}) {
  const [aviso, setAviso] = useState("");

  const reenviar = async () => {
    setAviso("");
    if (!(await enviar())) setAviso("No pudimos enviarte el código. Esperá un momento y probá de nuevo.");
  };

  return (
    <Tarjeta
      titulo="Revisá tu correo"
      bajada="Te mandamos un código de 6 dígitos"
      salir={salir}
      pie={
        <button type="button" className={estilos.enlace} onClick={() => void reenviar()}>
          Reenviar el código
        </button>
      }
    >
      <Codigo
        aviso={aviso}
        confirmar={async (codigo) => (await confirmar(codigo)) || "El código no es correcto o venció."}
      />
    </Tarjeta>
  );
}
