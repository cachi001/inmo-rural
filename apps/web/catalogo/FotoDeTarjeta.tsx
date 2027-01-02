"use client";

import { useState } from "react";

import { Icono } from "./Icono";
import e from "./propiedad.module.css";

type FotoProps = { portada: string | undefined; cantidad: number; prioritaria: boolean };

export function FotoDeTarjeta({ portada, cantidad, prioritaria }: FotoProps) {
  const [fallida, descartar] = useState<string>();
  return (
    <div className={e.foto}>
      {portada && portada !== fallida ? (
        <>
          <img
            src={portada}
            alt=""
            loading="lazy"
            fetchPriority={prioritaria ? "high" : "auto"}
            decoding="async"
            ref={(imagen) => {
              // Una respuesta 404 puede llegar antes de que React escuche el evento de error.
              if (imagen?.complete && !imagen.naturalWidth) descartar(portada);
            }}
            onError={() => descartar(portada)}
          />
          {cantidad > 1 && <span><Icono de="foto" />{cantidad} fotos</span>}
        </>
      ) : (
        <><Icono de="foto" />{portada ? "Foto no disponible" : "Sin fotos publicadas"}</>
      )}
    </div>
  );
}
