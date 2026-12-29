"use client";

import { type ClipboardEvent, type FormEvent, useRef, useState } from "react";

import estilos from "./ingreso.module.css";

const CASILLEROS = [0, 1, 2, 3, 4, 5] as const;

/** Los seis casilleros de la pantalla «codigo» de la maqueta de C-04. */
export function Codigo({
  confirmar,
  aviso,
}: {
  /** `true` si sigue de largo; si no, lo que hay que mostrar. */
  confirmar: (codigo: string) => Promise<true | string>;
  /** Lo que falló fuera de este formulario. */
  aviso?: string;
}) {
  const [error, setError] = useState("");
  const [ocupado, setOcupado] = useState(false);
  const formulario = useRef<HTMLFormElement>(null);

  const casilleros = () => Array.from(formulario.current?.querySelectorAll("input") ?? []);

  const repartir = (texto: string, desde: number) => {
    const digitos = texto.replace(/\D/g, "");
    const campos = casilleros();
    if (!digitos) {
      const campo = campos[desde];
      if (campo) campo.value = "";
      return;
    }
    let ultimo = desde;
    for (const [i, digito] of Array.from(digitos).entries()) {
      const campo = campos[desde + i];
      if (!campo) break;
      campo.value = digito;
      ultimo = desde + i;
    }
    campos[Math.min(ultimo + 1, campos.length - 1)]?.focus();
  };

  const pegar = (evento: ClipboardEvent<HTMLInputElement>) => {
    evento.preventDefault();
    repartir(evento.clipboardData.getData("text"), 0);
  };

  const continuar = async (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    const codigo = casilleros()
      .map((c) => c.value)
      .join("");
    if (codigo.length !== CASILLEROS.length) return setError("Escribí los 6 dígitos.");
    setError("");
    setOcupado(true);
    const resultado = await confirmar(codigo);
    if (resultado === true) return;
    setOcupado(false);
    setError(resultado);
  };

  const mensaje = error || aviso;
  return (
    <form
      ref={formulario}
      method="post"
      noValidate
      className={estilos.formulario}
      onSubmit={(evento) => void continuar(evento)}
    >
      <div className={estilos.casilleros}>
        {CASILLEROS.map((i) => (
          <input
            key={i}
            aria-label={`Dígito ${i + 1}`}
            inputMode="numeric"
            autoComplete={i === 0 ? "one-time-code" : "off"}
            autoFocus={i === 0}
            onPaste={pegar}
            onChange={(evento) => repartir(evento.currentTarget.value, i)}
            onKeyDown={(evento) => {
              if (evento.key === "Backspace" && !evento.currentTarget.value) casilleros()[i - 1]?.focus();
            }}
          />
        ))}
      </div>
      {mensaje && (
        <p className={estilos.error} role="alert">
          {mensaje}
        </p>
      )}
      <button className={estilos.oscuro} disabled={ocupado}>
        {ocupado ? "Un momento…" : "Continuar"}
      </button>
    </form>
  );
}
