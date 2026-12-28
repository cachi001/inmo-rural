"use client";

import { useClerk, useUser } from "@clerk/nextjs";
import { type FormEvent, type ReactNode, useCallback, useEffect, useRef, useState } from "react";

import { useApi } from "../comun/api";
import { clases } from "../comun/clases";
import { Campo } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso } from "../comun/pantalla/Piezas";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import type { MotivoDeIngreso } from "../ingreso/avisos";
import { Tarjeta } from "../ingreso/Tarjeta";
import { cambiarClave, errorDeClave } from "./cambiarClave";
import { ConfirmarCorreo } from "./ConfirmarCorreo";
import { correoConfirmado } from "./correoConfirmado";

/** El cambio obligatorio del primer ingreso, conectado con la sesión de Clerk. */
export function PasoDeClave() {
  const { signOut } = useClerk();
  const { isLoaded, user } = useUser();
  const [recienConfirmado, setRecienConfirmado] = useState(false);
  const pedido = useRef(false);
  const correo = user?.primaryEmailAddress;
  const salir = () => {
    const ir = () => window.location.assign("/ingresar");
    signOut(ir).then(ir, ir);
  };
  const falta = isLoaded && !recienConfirmado && !correoConfirmado(correo?.verification);

  const enviar = useCallback(async () => {
    if (!correo) return false;
    try {
      await correo.prepareVerification({ strategy: "email_code" });
      return true;
    } catch {
      return false;
    }
  }, [correo]);

  // Un solo envío al llegar: la pantalla ya dice que el código salió.
  useEffect(() => {
    if (!falta || !correo || pedido.current) return;
    pedido.current = true;
    void enviar();
  }, [falta, correo, enviar]);

  if (!isLoaded) return null;
  if (falta) {
    return (
      <ConfirmarCorreo
        enviar={enviar}
        salir={salir}
        confirmar={async (code) => {
          try {
            const confirmado = await correo?.attemptVerification({ code });
            if (!correoConfirmado(confirmado?.verification)) return false;
          } catch {
            return false;
          }
          setRecienConfirmado(true);
          return true;
        }}
      />
    );
  }
  return (
    <ElegirClave
      salir={salir}
      alSalir={(motivo) => {
        const ir = () => window.location.assign(`/ingresar?clave=${motivo}`);
        // La API ya cerró todas las sesiones: Clerk puede rechazar este cierre o no hacer nada.
        signOut(ir).then(ir, ir);
      }}
      alMirar={() => window.location.assign("/panel")}
    />
  );
}

type Errores = { clave?: string; repetida?: string };

export function ElegirClave({
  alSalir,
  alMirar,
  salir,
}: {
  salir?: () => void;
  alSalir: (motivo: MotivoDeIngreso) => void;
  alMirar: () => void;
}) {
  const api = useApi();
  const [errores, setErrores] = useState<Errores>({});
  const [aviso, setAviso] = useState("");
  const [ocupado, setOcupado] = useState(false);
  const enCurso = useRef(false);
  const formulario = useFocoEnError(errores);

  const enviar = async (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    if (enCurso.current) return;
    const campos = evento.currentTarget;
    const datos = new FormData(campos);
    const clave = String(datos.get("clave") ?? "");
    const propios = errorDeClave(clave, String(datos.get("repetida") ?? ""));
    setAviso("");
    setErrores(propios);
    if (propios.clave ?? propios.repetida) return;

    enCurso.current = true;
    setOcupado(true);
    const cambio = await cambiarClave(api, clave);
    if (cambio.tipo === "cambiada" || cambio.tipo === "sin-confirmar") {
      // Sigue ocupado: la página se está yendo.
      campos.reset();
      return alSalir(cambio.tipo);
    }
    if (cambio.tipo === "volver-a-mirar") {
      campos.reset();
      return alMirar();
    }
    enCurso.current = false;
    setOcupado(false);
    if (cambio.tipo === "no-admitida") {
      setErrores({
        clave: "Esa contraseña no se puede usar. Probá con otra más larga y distinta de la temporal.",
      });
    } else {
      setAviso(
        cambio.espera
          ? "Hiciste muchos intentos. Esperá un momento y probá de nuevo."
          : "No pudimos cambiar la contraseña. Esperá un momento y probá de nuevo.",
      );
    }
  };

  return (
    <Tarjeta
      titulo="Elegí tu contraseña"
      bajada="Entraste con una contraseña temporal. Cambiala para seguir."
      volver={false}
      salir={salir}
    >
      {/* Con «post», un envío antes de que cargue la página no deja la contraseña en la dirección. */}
      <form
        ref={formulario}
        method="post"
        noValidate
        className={estilos.izquierda}
        onSubmit={(evento) => void enviar(evento)}
      >
        <Campo
          etiqueta="Contraseña nueva"
          name="clave"
          type="password"
          autoComplete="new-password"
          error={errores.clave}
        />
        <Campo
          etiqueta="Repetí la contraseña"
          name="repetida"
          type="password"
          autoComplete="new-password"
          ayuda="Mínimo 15 caracteres. Podés usar una frase."
          error={errores.repetida}
        />
        {aviso && (
          <div className={estilos.acciones}>
            <Aviso tipo="mal">{aviso}</Aviso>
          </div>
        )}
        <div className={estilos.acciones}>
          <button className={clases(estilos.boton, estilos.entero)} disabled={ocupado}>
            {ocupado ? "Un momento…" : "Guardar y entrar"}
          </button>
        </div>
      </form>
    </Tarjeta>
  );
}

export function ClaveVencida({ salir }: { salir: ReactNode }) {
  return (
    <Tarjeta
      titulo="Tu contraseña temporal venció"
      bajada="Pedile otra a quien te dio el acceso. Tu cuenta sigue creada."
      volver={false}
    >
      <div className={estilos.acciones}>{salir}</div>
    </Tarjeta>
  );
}
