"use client";

import { type FormEvent, type ReactNode, useState } from "react";

import { clases } from "../comun/clases";
import { Campo, Enlace } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso, Paso } from "../comun/pantalla/Piezas";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import { textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { controlar, type Errores, erroresDeCampos, leerFormulario } from "../comun/validar";
import { Tarjeta } from "../ingreso/Tarjeta";
import {
  CampoDeMatricula,
  CAMPOS_DE_INMOBILIARIA,
  CAMPOS_DE_PERSONA,
  CamposDeContacto,
  CamposDePersona,
  resumenDeErrores,
} from "./CamposDeAlta";
import { armarSolicitud } from "./datos";
import { enviarSolicitud } from "./enviarSolicitud";
import { Lugar } from "./Lugar";
import type { Lugar as Opcion } from "./pedirLocalidades";

const CAMPOS = [...CAMPOS_DE_INMOBILIARIA, "slug", ...CAMPOS_DE_PERSONA];

const mandarSolicitud = (cuerpo: ReturnType<typeof armarSolicitud>) => enviarSolicitud(cuerpo);

export function Solicitud({
  provincias,
  encabezado,
}: {
  provincias: readonly Opcion[];
  encabezado: ReactNode;
}) {
  const [errores, setErrores] = useState<Errores>({});
  const [enviada, setEnviada] = useState(false);
  const { ocupado, fallo, mandar } = useEnvio(mandarSolicitud);
  const formulario = useFocoEnError(errores);

  const enviar = async (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    const datos = leerFormulario(new FormData(evento.currentTarget));
    const propios = controlar(datos, CAMPOS);
    setErrores(propios);
    if (Object.keys(propios).length > 0) return;
    const resultado = await mandar(armarSolicitud(datos));
    if (resultado?.bien) setEnviada(true);
    else if (resultado) setErrores(erroresDeCampos(resultado.fallo.campos, CAMPOS));
  };

  if (enviada) return <SolicitudEnviada />;

  const conErrores = Object.keys(errores).length > 0;
  return (
    <>
      {encabezado}
      <main className={clases(estilos.pantalla, estilos.publico)}>
        <h1>Registrá tu inmobiliaria</h1>
        <p className={estilos.tenue}>Revisamos tus datos antes de habilitarte.</p>
        {(conErrores || fallo) && (
          <Aviso tipo="mal">
            {conErrores
              ? resumenDeErrores(errores)
              : fallo &&
                textoDeFallo(fallo, {
                  429: "Recibimos muchos envíos desde tu conexión. Esperá un minuto y probá de nuevo.",
                  503: "No pudimos confirmar el envío. Esperá un momento y probá de nuevo: lo que escribiste sigue acá.",
                })}
          </Aviso>
        )}
        {/* Con «post», un envío antes de que cargue la página no deja los datos en la dirección. */}
        <form ref={formulario} method="post" noValidate onSubmit={(evento) => void enviar(evento)}>
          <Paso numero={1} titulo="Tu inmobiliaria" bajada="Cómo se llama y dónde está.">
            <Campo etiqueta="Nombre de la inmobiliaria" name="nombre" error={errores.nombre} />
            <Lugar provincias={provincias} errores={errores} />
            <CampoDeMatricula error={errores.matricula} />
          </Paso>
          <Paso
            numero={2}
            titulo="Contacto para consultas"
            bajada="Lo ven los interesados en cada propiedad."
          >
            <CamposDeContacto errores={errores} />
            <Enlace etiqueta="Tu enlace" error={errores.slug} />
          </Paso>
          <Paso
            numero={3}
            titulo="Quién la va a administrar"
            bajada="Si aprobamos la solicitud, te pasamos tu contraseña temporal."
          >
            <CamposDePersona errores={errores} />
          </Paso>
          <div className={estilos.acciones}>
            <button className={clases(estilos.boton, estilos.ancho)} disabled={ocupado}>
              {ocupado ? "Enviando…" : "Enviar solicitud"}
            </button>
          </div>
        </form>
      </main>
    </>
  );
}

export function SolicitudEnviada() {
  return (
    <Tarjeta
      titulo="Tu solicitud está pendiente"
      bajada="La estamos revisando. Si la aprobamos, te pasamos una contraseña temporal para ingresar."
      volver={false}
    >
      <div className={estilos.acciones}>
        <a className={clases(estilos.boton, estilos.entero)} href="/">
          Volver al inicio
        </a>
      </div>
    </Tarjeta>
  );
}
