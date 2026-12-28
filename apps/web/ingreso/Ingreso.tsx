"use client";

import { useSignIn } from "@clerk/nextjs";
import { type FormEvent, useState } from "react";

import estilos from "./ingreso.module.css";
import { Tarjeta } from "./Tarjeta";

type Paso = "correo" | "clave" | "verificar" | "recuperar" | "nueva";

/** Un solo mensaje: no se revela si el correo tiene cuenta. */
const NO_COINCIDE = "El correo o la contraseña no son correctos.";
const CODIGO_MAL = "El código no es correcto o venció.";

export function Ingreso({ aviso }: { aviso?: string | undefined }) {
  const { signIn, fetchStatus } = useSignIn();
  const [paso, setPaso] = useState<Paso>("correo");
  const [correo, setCorreo] = useState("");
  const [error, setError] = useState("");
  const ocupado = fetchStatus === "fetching";

  const ir = (nuevo: Paso) => {
    setError("");
    setPaso(nuevo);
  };

  const terminar = () =>
    signIn.finalize({
      navigate: ({ session, decorateUrl }) => {
        if (session?.currentTask) {
          setError("La cuenta tiene un paso pendiente. Avisá a InmoRural.");
          return;
        }
        window.location.assign(decorateUrl("/panel"));
      },
    });

  /** Según lo que pida Clerk después de la contraseña. */
  const seguir = async () => {
    if (signIn.status === "complete") return void (await terminar());
    if (signIn.status === "needs_client_trust" || signIn.status === "needs_second_factor") {
      const { error } = await signIn.mfa.sendEmailCode();
      return error ? setError("No pudimos enviarte el código. Probá de nuevo.") : ir("verificar");
    }
    setError("No pudimos completar el ingreso. Probá de nuevo.");
  };

  const enviar = (accion: (dato: string) => Promise<void>) => (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    const dato = new FormData(evento.currentTarget).get("dato");
    setError("");
    if (typeof dato === "string") void accion(dato);
  };

  const formulario = (
    accion: (dato: string) => Promise<void>,
    etiqueta: string,
    atributos: { type: string; autoComplete: string; inputMode?: "numeric"; minLength?: number; defaultValue?: string },
    boton = "Continuar",
  ) => (
    // Con «post», un envío antes de que cargue la página no deja la contraseña en la dirección.
    <form method="post" className={estilos.formulario} onSubmit={enviar(accion)} key={paso}>
      <label className={estilos.campo}>
        {etiqueta}
        <input name="dato" required autoFocus {...atributos} />
      </label>
      {error && (
        <p className={estilos.error} role="alert">
          {error}
        </p>
      )}
      <button className={estilos.boton} disabled={ocupado}>
        {ocupado ? "Un momento…" : boton}
      </button>
    </form>
  );

  const enlace = (texto: string, alTocar: () => void) => (
    <button type="button" className={estilos.enlace} onClick={alTocar}>
      {texto}
    </button>
  );

  if (paso === "correo") {
    return (
      <Tarjeta titulo="Ingresá a tu cuenta" bajada="Usá tu correo y tu contraseña" pie="Las cuentas las habilita InmoRural.">
        {aviso && (
          <p className={estilos.aviso} role="status">
            {aviso}
          </p>
        )}
        {formulario(
          async (dato) => {
            setCorreo(dato.trim());
            ir("clave");
          },
          "Correo electrónico",
          { type: "email", autoComplete: "username", defaultValue: correo },
        )}
      </Tarjeta>
    );
  }

  const bajada = (
    <>
      {correo} · {enlace("Cambiar", () => void signIn.reset().then(() => ir("correo")))}
    </>
  );

  if (paso === "clave") {
    return (
      <Tarjeta
        titulo="Escribí tu contraseña"
        bajada={bajada}
        pie={enlace("Olvidé mi contraseña", () => {
          void (async () => {
            const creado = await signIn.create({ identifier: correo });
            const enviado = creado.error ? creado : await signIn.resetPasswordEmailCode.sendCode();
            if (enviado.error) setError("No pudimos enviarte el código. Revisá el correo.");
            else ir("recuperar");
          })();
        })}
      >
        {formulario(
          async (password) => {
            const { error } = await signIn.password({ identifier: correo, password });
            if (error) setError(NO_COINCIDE);
            else await seguir();
          },
          "Contraseña",
          { type: "password", autoComplete: "current-password" },
        )}
      </Tarjeta>
    );
  }

  if (paso === "nueva") {
    return (
      <Tarjeta titulo="Elegí tu contraseña" bajada="Mínimo 15 caracteres. Podés usar una frase.">
        {formulario(
          async (password) => {
            const { error } = await signIn.resetPasswordEmailCode.submitPassword({ password });
            if (error) setError("Esa contraseña no se puede usar. Probá con otra más larga.");
            else await seguir();
          },
          "Contraseña nueva",
          { type: "password", autoComplete: "new-password", minLength: 15 },
          "Guardar y entrar",
        )}
      </Tarjeta>
    );
  }

  const comprobar = async (code: string) => {
    if (paso === "recuperar") {
      const { error } = await signIn.resetPasswordEmailCode.verifyCode({ code });
      if (error) setError(CODIGO_MAL);
      else ir("nueva");
      return;
    }
    const { error } = await signIn.mfa.verifyEmailCode({ code });
    if (error) setError(CODIGO_MAL);
    else await seguir();
  };

  return (
    <Tarjeta titulo="Revisá tu correo" bajada={bajada}>
      {formulario(comprobar, "Código de 6 dígitos", {
        type: "text",
        inputMode: "numeric",
        autoComplete: "one-time-code",
      })}
    </Tarjeta>
  );
}
