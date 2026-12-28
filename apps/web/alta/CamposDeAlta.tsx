import type { ReactNode } from "react";

import { Campo } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import type { Errores } from "../comun/validar";

export type Contacto = { whatsapp?: string | undefined; correo?: string | undefined };

export const CAMPOS_DE_INMOBILIARIA = [
  "nombre",
  "provincia_id",
  "localidad_id",
  "matricula",
  "whatsapp",
  "correo",
] as const;
export const CAMPOS_DE_PERSONA = [
  "encargado.nombre",
  "encargado.apellido",
  "encargado.correo",
] as const;

export function CamposDeContacto({ valores = {}, errores }: { valores?: Contacto; errores: Errores }) {
  return (
    <div className={estilos.dos}>
      <Campo
        etiqueta="WhatsApp"
        name="whatsapp"
        type="tel"
        defaultValue={valores.whatsapp}
        error={errores.whatsapp}
      />
      <Campo
        etiqueta="Correo"
        name="correo"
        type="email"
        defaultValue={valores.correo}
        error={errores.correo}
      />
    </div>
  );
}

export function CamposDePersona({ errores }: { errores: Errores }) {
  return (
    <>
      <div className={estilos.dos}>
        <Campo
          etiqueta="Nombre"
          name="encargado.nombre"
          autoComplete="off"
          error={errores["encargado.nombre"]}
        />
        <Campo
          etiqueta="Apellido"
          name="encargado.apellido"
          autoComplete="off"
          error={errores["encargado.apellido"]}
        />
      </div>
      <Campo
        etiqueta="Correo para ingresar"
        name="encargado.correo"
        type="email"
        autoComplete="off"
        error={errores["encargado.correo"]}
      />
    </>
  );
}

export function CampoDeMatricula({ valor, error }: { valor?: string | undefined; error?: string | undefined }) {
  return (
    <Campo
      etiqueta="Matrícula del corredor (opcional)"
      name="matricula"
      defaultValue={valor}
      error={error}
    />
  );
}

export function CampoDeDireccion({ valor, error }: { valor?: string | undefined; error?: string | undefined }) {
  return (
    <Campo
      etiqueta="Dirección de la oficina (opcional)"
      name="direccion"
      defaultValue={valor}
      error={error}
    />
  );
}

/** Cuántos datos hay que corregir. Lo escrito no se pierde. */
export function resumenDeErrores(errores: Errores): ReactNode {
  const cantidad = Object.keys(errores).length;
  return (
    <>
      <b>{cantidad === 1 ? "Falta corregir un dato." : `Falta corregir ${cantidad} datos.`}</b> Lo demás
      quedó como lo escribiste.
    </>
  );
}
