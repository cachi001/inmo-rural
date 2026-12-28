"use client";

import { useClerk, useSignIn } from "@clerk/nextjs";
import { type FormEvent, useRef, useState } from "react";

import { cambiarClave, errorDeClave } from "../acceso/cambiarClave";
import { crearApi } from "../comun/resultado";
import { Codigo } from "./Codigo";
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
  const { signOut } = useClerk();
  // La recién elegida al recuperarla, solo en memoria y hasta abrir la sesión.
  const recuperada = useRef("");
  const ocupado = fetchStatus === "fetching";

  const ir = (nuevo: Paso) => {
    setError("");
    // Al empezar con otro correo, la recuperada era de la cuenta anterior.
    if (nuevo === "correo") recuperada.current = "";
    setPaso(nuevo);
  };

  const terminar = () =>
    signIn.finalize({
      navigate: async ({ session, decorateUrl }) => {
        if (session?.currentTask) {
          setError("La cuenta tiene un paso pendiente. Avisá a InmoRural.");
          return;
        }
        const clave = recuperada.current;
        recuperada.current = "";
        if (clave && session) {
          // Si le faltaba el primer ingreso, esta contraseña lo completa y no se pide de nuevo.
          const cambio = await cambiarClave(crearApi(() => session.getToken(), ""), clave);
          if (cambio.tipo === "cambiada" || cambio.tipo === "sin-confirmar") {
            const irAlIngreso = () => window.location.assign(`/ingresar?clave=${cambio.tipo}`);
            // La API cerró todas las sesiones: Clerk puede rechazar este cierre.
            await signOut(irAlIngreso).then(irAlIngreso, irAlIngreso);
            return;
          }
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
    atributos: { type: string; autoComplete: string; defaultValue?: string },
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
        {ocupado ? "Un momento…" : "Continuar"}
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
    const guardar = async (evento: FormEvent<HTMLFormElement>) => {
      evento.preventDefault();
      const datos = new FormData(evento.currentTarget);
      const password = String(datos.get("clave") ?? "");
      const propios = errorDeClave(password, String(datos.get("repetida") ?? ""));
      const falta = propios.clave ?? propios.repetida;
      setError(falta ?? "");
      if (falta) return;
      const { error } = await signIn.resetPasswordEmailCode.submitPassword({ password });
      if (error) return setError("Esa contraseña no se puede usar. Probá con otra más larga.");
      recuperada.current = password;
      await seguir();
    };
    return (
      <Tarjeta titulo="Elegí tu contraseña" bajada="Mínimo 15 caracteres. Podés usar una frase.">
        {/* Con «post», un envío antes de que cargue la página no deja la contraseña en la dirección. */}
        <form method="post" noValidate className={estilos.formulario} onSubmit={(e) => void guardar(e)}>
          <label className={estilos.campo}>
            Contraseña nueva
            <input name="clave" type="password" autoComplete="new-password" autoFocus />
          </label>
          <label className={estilos.campo}>
            Repetí la contraseña
            <input name="repetida" type="password" autoComplete="new-password" />
          </label>
          {error && (
            <p className={estilos.error} role="alert">
              {error}
            </p>
          )}
          <button className={estilos.boton} disabled={ocupado}>
            {ocupado ? "Un momento…" : "Guardar y entrar"}
          </button>
        </form>
      </Tarjeta>
    );
  }

  const comprobar = async (code: string): Promise<true | string> => {
    setError("");
    if (paso === "recuperar") {
      const { error } = await signIn.resetPasswordEmailCode.verifyCode({ code });
      if (error) return CODIGO_MAL;
      ir("nueva");
      return true;
    }
    const { error } = await signIn.mfa.verifyEmailCode({ code });
    if (error) return CODIGO_MAL;
    await seguir();
    // Si no pudo seguir, `seguir` ya dejó el motivo y el botón vuelve a servir.
    return "";
  };

  const reenviar = async () => {
    setError("");
    const { error } =
      paso === "recuperar"
        ? await signIn.resetPasswordEmailCode.sendCode()
        : await signIn.mfa.sendEmailCode();
    if (error) setError("No pudimos enviarte el código. Probá de nuevo.");
  };

  return (
    <Tarjeta titulo="Revisá tu correo" bajada={bajada} pie={enlace("Reenviar el código", () => void reenviar())}>
      <Codigo key={paso} confirmar={comprobar} aviso={error} />
    </Tarjeta>
  );
}
