"use client";

import { type FormEvent, useState } from "react";

import { clases } from "../comun/clases";
import type { Intento } from "../comun/intento";
import { Motivo } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso } from "../comun/pantalla/Piezas";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import { type Fallo, type Resultado, textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { errorDeMotivo } from "../comun/validar";

/** Un cambio que solo pide el motivo. */
export function FormularioDeMotivo({
  etiqueta,
  ayuda,
  boton,
  peligro = false,
  cancelar,
  enviar,
  alTerminar,
  textos,
}: {
  etiqueta?: string;
  ayuda?: string;
  boton: string;
  peligro?: boolean;
  cancelar?: string;
  enviar: (motivo: string, intento: Intento) => Promise<Resultado<unknown>>;
  alTerminar: () => void;
  textos?: Partial<Record<Fallo["estado"], string>>;
}) {
  const [errores, setErrores] = useState<{ motivo?: string }>({});
  const formulario = useFocoEnError(errores);
  const { ocupado, fallo, mandar } = useEnvio(enviar);

  const alEnviar = async (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    const motivo = String(new FormData(evento.currentTarget).get("motivo") ?? "").trim();
    const error = errorDeMotivo(motivo);
    setErrores(error ? { motivo: error } : {});
    if (error) return;
    const resultado = await mandar(motivo);
    if (resultado?.bien) alTerminar();
    else if (resultado?.fallo.campos.includes("motivo")) setErrores({ motivo: "Revisá el motivo." });
  };

  return (
    <form ref={formulario} method="post" noValidate onSubmit={(evento) => void alEnviar(evento)}>
      <Motivo {...(etiqueta && { etiqueta })} {...(ayuda && { ayuda })} error={errores.motivo} />
      {fallo && !errores.motivo && (
        <div className={estilos.acciones}>
          <Aviso tipo="mal">{textoDeFallo(fallo, textos)}</Aviso>
        </div>
      )}
      <div className={clases(estilos.fila, estilos.acciones)}>
        <button
          className={clases(estilos.boton, peligro && estilos.peligro, estilos.ancho)}
          disabled={ocupado}
        >
          {ocupado ? "Un momento…" : boton}
        </button>
        {cancelar && (
          <a className={clases(estilos.boton, estilos.secundario, estilos.ancho)} href={cancelar}>
            Cancelar
          </a>
        )}
      </div>
    </form>
  );
}
