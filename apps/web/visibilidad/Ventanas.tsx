"use client";

import { type ReactNode, useState } from "react";

import { cambiarVisibilidad } from "../disponibilidad/acciones";
import d from "../disponibilidad/disponibilidad.module.css";
import { type DeVentana, usarEnvio } from "../disponibilidad/envio";
import { Campo, Ventana } from "../disponibilidad/Ventana";
import type { Accion } from "./datos";

const COPIADO = (
  <p className={d.nota}>
    Lo que ya se envió por WhatsApp o se publicó en otros sitios no se borra. Solo deja de abrir el enlace.
  </p>
);

type Textos = {
  titulo: string;
  texto: string;
  boton: string;
  peligro?: true;
  antes?: ReactNode;
  despues?: ReactNode;
  /** Lo que hay que marcar antes de confirmar. */
  confirma?: string;
};

function textosDe(accion: Accion, { oferta, nombre }: DeVentana["contexto"]): Textos {
  const cerrada = oferta.disponibilidad === "vendida" || oferta.disponibilidad === "alquilada";
  switch (accion) {
    case "ocultar":
      return {
        titulo: `Ocultar ${nombre}`,
        texto: cerrada
          ? `El enlace deja de abrir. Como ya se ${oferta.disponibilidad === "vendida" ? "vendió" : "alquiló"}, después no se puede volver a mostrar.`
          : "El enlace deja de abrir apenas confirmes. La podés volver a mostrar cuando quieras.",
        boton: "Ocultar",
        ...(!cerrada && { despues: COPIADO }),
      };
    case "proteger_ubicacion":
      return {
        titulo: "Proteger la ubicación",
        texto: "Usalo si la ubicación publicada muestra más de lo que el propietario acepta.",
        boton: "Proteger",
        peligro: true,
        antes: (
          <ul className={d.puntos}>
            <li>El enlace deja de abrir apenas confirmes.</li>
            <li>No se puede volver a mostrar hasta aprobar una versión con ubicación aproximada.</li>
          </ul>
        ),
        despues: COPIADO,
      };
    case "mostrar":
      return {
        titulo: `Mostrar ${nombre}`,
        texto:
          "Vuelve a verse en el sitio con los mismos datos y el mismo enlace. Las respuestas preparadas antes no se recuperan.",
        boton: "Mostrar",
      };
    case "retirar":
      if (oferta.visibilidad === "borrador") {
        return {
          titulo: "Descartar el borrador",
          texto: `Nunca se publicó. No se puede deshacer y la referencia ${oferta.referencia.toUpperCase()} no se puede volver a usar.`,
          boton: "Descartar",
          peligro: true,
        };
      }
      return {
        titulo: `Retirar ${nombre}`,
        texto: "El enlace pasa a decir que ya no está publicada. No se puede deshacer.",
        boton: "Retirar",
        peligro: true,
        confirma: "Entiendo que no la voy a poder volver a mostrar.",
        // Una oculta ya está pausada.
        ...(oferta.visibilidad === "publicada" && {
          despues: <p className={d.nota}>Si solo querés pausarla, usá «Ocultar».</p>,
        }),
      };
  }
}

/** Ocultar, proteger, mostrar, retirar o descartar: siempre con motivo. */
export function VentanaDeVisibilidad({
  accion,
  contexto,
  envio,
  alCerrar,
}: DeVentana & { accion: Accion }) {
  const { slug, oferta } = contexto;
  const { ocupado, enviar, de, alCambiar, general, fallo } = usarEnvio(envio);
  const [motivo, setMotivo] = useState("");
  const [entiende, setEntiende] = useState(false);
  const { titulo, texto, boton, peligro, antes, despues, confirma } = textosDe(accion, contexto);
  return (
    <Ventana
      titulo={titulo}
      texto={texto}
      boton={fallo?.repetible ? "Probar de nuevo" : boton}
      {...(peligro && { peligro })}
      ocupado={ocupado}
      apagado={Boolean(fallo?.definitivo) || (confirma !== undefined && !entiende)}
      error={
        general && (
          <>
            {fallo?.titulo && <b>{fallo.titulo} </b>}
            {general}
          </>
        )
      }
      alConfirmar={() =>
        void enviar({ accion, motivo, version: oferta.version }, (clave) =>
          cambiarVisibilidad(slug, oferta, accion, motivo, clave),
        )
      }
      alCerrar={alCerrar}
    >
      {antes}
      <Campo id="motivo" rotulo="Motivo" ayuda="Queda en el historial y lo ve todo el equipo." error={de("motivo")}>
        {(atributos) => (
          <textarea {...atributos} value={motivo} maxLength={500} onChange={alCambiar(setMotivo)} />
        )}
      </Campo>
      {confirma && (
        <label className={d.confirma}>
          <input type="checkbox" checked={entiende} onChange={(ev) => setEntiende(ev.target.checked)} />
          <span>{confirma}</span>
        </label>
      )}
      {despues}
    </Ventana>
  );
}
