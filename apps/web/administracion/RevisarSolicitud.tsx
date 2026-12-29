"use client";

import { type FormEvent, useState } from "react";

import { Entrega } from "../acceso/Entrega";
import { useAcceso } from "../acceso/useAcceso";
import { useApi } from "../comun/api";
import { clases } from "../comun/clases";
import { diaYHora } from "../comun/fechas";
import { Enlace } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso, Cabecera, Estado, Pares, Volver } from "../comun/pantalla/Piezas";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import { textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { controlar, type Errores, leerFormulario } from "../comun/validar";
import { aprobar, DIRECCION_OCUPADA, direccionOcupada } from "./resolver";
import { SITUACION, type Solicitud } from "./tipos";

export function RevisarSolicitud({ solicitud, lugar }: { solicitud: Solicitud; lugar: string }) {
  const api = useApi();
  const [acceso, setAcceso] = useAcceso();
  const [errores, setErrores] = useState<Errores>({});
  const [incierta, setIncierta] = useState<string>();
  const formulario = useFocoEnError(errores);
  const envio = useEnvio((slug: string, intento) => aprobar(api, solicitud, slug, intento));
  const { ocupado } = envio;
  const { fallo } = envio;
  const { encargado } = solicitud;

  const mandar = async (slug: string) => {
    setErrores({});
    const resultado = await envio.mandar(slug);
    if (!resultado) return;
    setIncierta(!resultado.bien && resultado.fallo.estado === 503 ? slug : undefined);
    if (resultado.bien) {
      // Sin `acceso` la aprobación quedó hecha igual: se trata como ya entregada.
      return setAcceso(resultado.datos.acceso ?? { tipo: "ya_entregada" });
    }
    if (resultado.fallo.campos.includes("slug") && resultado.fallo.estado === 400) {
      return setErrores({ slug: "Usá minúsculas sin acentos, números y guiones." });
    }
    if (direccionOcupada(resultado.fallo)) setErrores({ slug: DIRECCION_OCUPADA });
  };

  const enviar = (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    const datos = leerFormulario(new FormData(evento.currentTarget));
    const propios = controlar(datos, ["slug"]);
    if (propios.slug) setErrores(propios);
    else void mandar(datos.slug ?? "");
  };

  if (acceso) {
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

  const rechazada = solicitud.estado === "rechazada";
  const { tono, nombre } = SITUACION[rechazada ? "rechazada" : "pendiente"];
  const cabecera = (
    <>
      <Volver href="/administracion">Inmobiliarias</Volver>
      <Cabecera titulo={solicitud.nombre} bajada="Solicitud de alta">
        <Estado tono={tono}>{nombre}</Estado>
      </Cabecera>
    </>
  );
  const datos = (
    <section className={estilos.caja}>
      <h2>Datos</h2>
      <Pares
        datos={[
          ["Encargado", encargado.nombre],
          ["Correo para ingresar", encargado.correo],
          ["Localidad", lugar],
          ["Matrícula", solicitud.matricula],
          ["WhatsApp", solicitud.whatsapp],
          ["Correo", solicitud.correo],
          ["Enviada", diaYHora(solicitud.creada_en)],
        ]}
      />
    </section>
  );

  // No se sabe si quedó hecha: se repite tal cual, con la misma clave.
  if (incierta !== undefined) {
    return (
      <div className={estilos.angosto}>
        {cabecera}
        <Aviso tipo="mal">
          <b>No pudimos completar el alta.</b> No quedó nada a medias. Esperá un momento y reintentá.
        </Aviso>
        {datos}
        <div className={clases(estilos.fila, estilos.acciones)}>
          <button
            type="button"
            className={clases(estilos.boton, estilos.ancho)}
            disabled={ocupado}
            onClick={() => void mandar(incierta)}
          >
            {ocupado ? "Un momento…" : "Reintentar"}
          </button>
        </div>
      </div>
    );
  }

  return (
    <div>
      {cabecera}
      {fallo && !errores.slug && !ocupado && (
        <Aviso tipo="mal">
          {textoDeFallo(fallo, {
            409: "Alguien ya resolvió esta solicitud. Volvé a Inmobiliarias para ver cómo quedó.",
            422: "El correo del encargado tiene una cuenta sin verificar. Pedile que ingrese y lo verifique antes de aprobar.",
          })}
        </Aviso>
      )}
      <div className={estilos.detalle}>
        {rechazada && (
          <section className={estilos.caja}>
            <Pares
              datos={[
                ["Motivo", solicitud.motivo],
                ["Resuelta por", solicitud.resuelta_por],
                ["Fecha", solicitud.resuelta_en && diaYHora(solicitud.resuelta_en)],
              ]}
            />
          </section>
        )}
        {!rechazada && datos}
        <section className={estilos.caja}>
          <h2>{rechazada ? "Aprobar igual" : "Aprobar"}</h2>
          <p className={estilos.tenue}>
            Se crea la inmobiliaria y el acceso de {encargado.nombre}.
            {!rechazada && " La dirección es la que propuso: revisala."}
          </p>
          <p className={clases(estilos.tenue, estilos.acciones)}>
            Nadie comprobó estos datos. Antes de pasarle la contraseña, confirmá por tu cuenta que el pedido
            es de esa persona.
          </p>
          <form ref={formulario} method="post" noValidate onSubmit={enviar}>
            <Enlace etiqueta="Dirección web" valor={solicitud.slug} error={errores.slug} />
            <div className={clases(estilos.fila, estilos.acciones)}>
              <button className={clases(estilos.boton, estilos.ancho)} disabled={ocupado}>
                {ocupado ? "Un momento…" : "Aprobar y crear acceso"}
              </button>
              {!rechazada && (
                <a
                  className={clases(estilos.boton, estilos.peligro, estilos.ancho)}
                  href={`/administracion/solicitudes/${solicitud.id}/rechazar`}
                >
                  Rechazar
                </a>
              )}
            </div>
          </form>
        </section>
      </div>
    </div>
  );
}
