"use client";

import { useClerk } from "@clerk/nextjs";
import { type FormEvent, type ReactNode, useRef, useState } from "react";

import { useApi } from "../comun/api";
import { clases } from "../comun/clases";
import { Campo } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso } from "../comun/pantalla/Piezas";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import type { MotivoDeIngreso } from "../ingreso/avisos";
import { Tarjeta } from "../ingreso/Tarjeta";
import { cambiarClave, errorDeClave } from "./cambiarClave";

/** El cambio obligatorio del primer ingreso, conectado con la sesión de Clerk. */
export function PasoDeClave() {
  const { signOut } = useClerk();
  return (
    <ElegirClave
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
}: {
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
