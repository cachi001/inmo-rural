import { type InputHTMLAttributes, type ReactNode, type SelectHTMLAttributes, useId } from "react";

import { DIRECCION_PUBLICA } from "../marca";
import estilos from "./pantalla.module.css";

type Comunes = { etiqueta: string; error?: string | undefined; ayuda?: string };

function Marco({
  etiqueta,
  error,
  ayuda,
  children,
}: Comunes & {
  children: (atributos: {
    id: string;
    "aria-invalid": true | undefined;
    "aria-describedby": string | undefined;
  }) => ReactNode;
}) {
  const id = useId();
  const nota = error ?? ayuda;
  return (
    <div className={estilos.campo}>
      <label htmlFor={id}>{etiqueta}</label>
      {children({
        id,
        "aria-invalid": error ? true : undefined,
        "aria-describedby": nota ? `${id}-nota` : undefined,
      })}
      {nota && (
        <small id={`${id}-nota`} className={error ? estilos.error : undefined}>
          {nota}
        </small>
      )}
    </div>
  );
}

export function Campo({
  etiqueta,
  error,
  ayuda,
  ...atributos
}: Comunes & InputHTMLAttributes<HTMLInputElement>) {
  return (
    <Marco etiqueta={etiqueta} error={error} {...(ayuda && { ayuda })}>
      {(propios) => <input type="text" {...atributos} {...propios} />}
    </Marco>
  );
}

export function Lista({
  etiqueta,
  error,
  ayuda,
  children,
  ...atributos
}: Comunes & SelectHTMLAttributes<HTMLSelectElement>) {
  return (
    <Marco etiqueta={etiqueta} error={error} {...(ayuda && { ayuda })}>
      {(propios) => (
        <select {...atributos} {...propios}>
          {children}
        </select>
      )}
    </Marco>
  );
}

export function Motivo({
  etiqueta = "Motivo",
  ayuda = "Queda guardado con tu nombre y la fecha.",
  error,
}: Partial<Comunes>) {
  return (
    <Marco etiqueta={etiqueta} error={error} ayuda={ayuda}>
      {(propios) => <textarea name="motivo" maxLength={500} {...propios} />}
    </Marco>
  );
}

/** La dirección web de una inmobiliaria, con la parte fija a la vista. */
export function Enlace({
  etiqueta,
  error,
  valor,
}: {
  etiqueta: string;
  error?: string | undefined;
  valor?: string;
}) {
  return (
    <Marco
      etiqueta={etiqueta}
      error={error}
      ayuda="Para compartir sus propiedades. No se puede cambiar después."
    >
      {(propios) => (
        <div className={estilos.prefijo}>
          <span>{DIRECCION_PUBLICA}/</span>
          <input
            type="text"
            name="slug"
            defaultValue={valor}
            placeholder="campos-del-valle"
            autoCapitalize="none"
            autoComplete="off"
            spellCheck={false}
            {...propios}
          />
        </div>
      )}
    </Marco>
  );
}
