"use client";

import { type FormEvent, useState } from "react";

import { Entrega } from "../acceso/Entrega";
import { useAcceso } from "../acceso/useAcceso";
import {
  CampoDeDireccion,
  CampoDeMatricula,
  CAMPOS_DE_INMOBILIARIA,
  CAMPOS_DE_PERSONA,
  CamposDeContacto,
  CamposDePersona,
  resumenDeErrores,
} from "../alta/CamposDeAlta";
import { armarAlta } from "../alta/datos";
import { Lugar } from "../alta/Lugar";
import type { Lugar as Opcion } from "../alta/pedirLocalidades";
import { useApi } from "../comun/api";
import { clases } from "../comun/clases";
import { Campo, Enlace } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso, Cabecera, Paso, Volver } from "../comun/pantalla/Piezas";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import { textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { controlar, type Errores, erroresDeCampos, leerFormulario } from "../comun/validar";
import { DIRECCION_OCUPADA, direccionOcupada } from "./resolver";

const CAMPOS = [...CAMPOS_DE_INMOBILIARIA, "direccion", "slug", ...CAMPOS_DE_PERSONA];
type Alta = ReturnType<typeof armarAlta>;

export function Registrar({ provincias }: { provincias: readonly Opcion[] }) {
  const api = useApi();
  const [acceso, setAcceso] = useAcceso();
  const [errores, setErrores] = useState<Errores>({});
  const [encargado, setEncargado] = useState<Alta["encargado"]>();
  /** No se sabe si quedó hecha: se repite tal cual, con la misma clave. */
  const [incierta, setIncierta] = useState<Alta>();
  const formulario = useFocoEnError(errores);
  const { ocupado, fallo, mandar } = useEnvio((alta: Alta, { clave, id }) =>
    api((cliente, comunes) =>
      cliente.POST("/agencias", {
        ...comunes,
        params: { header: { "Idempotency-Key": clave } },
        body: { ...alta, id },
      }),
    ),
  );

  const enviar = async (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    let alta = incierta;
    if (!alta) {
      const datos = leerFormulario(new FormData(evento.currentTarget));
      const propios = controlar(datos, CAMPOS);
      setErrores(propios);
      if (Object.keys(propios).length > 0) return;
      alta = armarAlta(datos);
    }
    const resultado = await mandar(alta);
    if (!resultado) return;
    if (resultado.bien) {
      setEncargado(alta.encargado);
      return setAcceso(resultado.datos.acceso);
    }
    const { estado, campos } = resultado.fallo;
    setIncierta(estado === 503 ? alta : undefined);
    if (direccionOcupada(resultado.fallo)) setErrores({ slug: DIRECCION_OCUPADA });
    else if (estado === 422) {
      setErrores({
        "encargado.correo":
          "Ese correo tiene una cuenta sin verificar. Pedile a la persona que ingrese y lo verifique, o usá otro.",
      });
    } else setErrores(erroresDeCampos(campos, CAMPOS));
  };

  if (acceso && encargado) {
    return (
      <div className={estilos.angosto}>
        <Cabecera
          titulo="Inmobiliaria habilitada"
          bajada={
            acceso.tipo === "cuenta_existente"
              ? "No hace falta pasarle una contraseña."
              : "Pasale al encargado su acceso."
          }
        />
        <Entrega
          persona={encargado.nombre}
          correo={encargado.correo}
          acceso={acceso}
          listo="/administracion"
        />
      </div>
    );
  }

  const conErrores = Object.keys(errores).length > 0;
  return (
    <div className={estilos.angosto}>
      <Volver href="/administracion">Inmobiliarias</Volver>
      <Cabecera
        titulo="Registrar una inmobiliaria"
        bajada="Completá sus datos. Los campos opcionales pueden quedar vacíos."
      />
      {(conErrores || fallo) && (
        <Aviso tipo="mal">
          {conErrores ? (
            resumenDeErrores(errores)
          ) : fallo?.estado === 503 ? (
            <>
              <b>No pudimos completar el alta.</b> No quedó nada a medias. Esperá un momento y
              reintentá.
            </>
          ) : (
            fallo && textoDeFallo(fallo)
          )}
        </Aviso>
      )}
      <form ref={formulario} method="post" noValidate onSubmit={(evento) => void enviar(evento)}>
        <fieldset className={estilos.grupo} disabled={ocupado || incierta !== undefined}>
          <Paso numero={1} titulo="La inmobiliaria" bajada="Cómo se llama y dónde está.">
            <Campo etiqueta="Nombre de la inmobiliaria" name="nombre" error={errores.nombre} />
            <Lugar provincias={provincias} errores={errores} />
            <CampoDeDireccion error={errores.direccion} />
            <CampoDeMatricula error={errores.matricula} />
          </Paso>
          <Paso
            numero={2}
            titulo="Contacto para consultas"
            bajada="Lo ven los interesados en cada propiedad."
          >
            <CamposDeContacto errores={errores} />
          </Paso>
          <Paso
            numero={3}
            titulo="Su enlace"
            bajada="La dirección para compartir sus propiedades."
          >
            <Enlace etiqueta="Enlace" error={errores.slug} />
          </Paso>
          <Paso
            numero={4}
            titulo="Usuario para ingresar"
            bajada="La persona que va a manejar esta inmobiliaria. Al registrar vas a ver su contraseña temporal."
          >
            <CamposDePersona errores={errores} />
          </Paso>
        </fieldset>
        <div className={clases(estilos.fila, estilos.acciones)}>
          <button className={clases(estilos.boton, estilos.ancho)} disabled={ocupado}>
            {ocupado ? "Un momento…" : incierta ? "Reintentar" : "Registrar inmobiliaria"}
          </button>
          <a
            className={clases(estilos.boton, estilos.secundario, estilos.ancho)}
            href="/administracion"
          >
            Cancelar
          </a>
        </div>
      </form>
    </div>
  );
}
