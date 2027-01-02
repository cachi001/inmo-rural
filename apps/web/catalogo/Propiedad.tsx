import { FotoDeTarjeta } from "./FotoDeTarjeta";
import { clases } from "../comun/clases";
import { Icono } from "./Icono";
import type { Tarjeta } from "./datos";
import e from "./propiedad.module.css";
import { idDeOferta } from "./busqueda";

export function enlaceDeFicha(ruta: string, volver: string) {
  return `${ruta}?volver=${encodeURIComponent(volver)}`;
}

type PropiedadProps = { tarjeta: Tarjeta; volver: string; compacta?: boolean; prioritaria?: boolean };

export function Propiedad({ tarjeta, volver, compacta, prioritaria = false }: PropiedadProps) {
  const Titulo = volver === "/" ? "h3" : "h2";
  return (
    <a className={clases(e.tarjeta, compacta && e.compacta)} id={idDeOferta(tarjeta.href)} href={enlaceDeFicha(tarjeta.href, volver)}>
      <FotoDeTarjeta portada={tarjeta.portada} cantidad={tarjeta.fotos} prioritaria={prioritaria} />
      <div className={e.info}>
        <div className={e.clase}>{tarjeta.clase}<span>{tarjeta.superficie}</span></div>
        <Titulo>{tarjeta.titulo}</Titulo>
        <div className={e.zona}><Icono de="lugar" />{tarjeta.zona}</div>
        <div className={e.precio}>{tarjeta.precio}<small>{tarjeta.porHectarea}</small></div>
        <div className={e.agencia}>{tarjeta.inmobiliaria}<span>Ref. {tarjeta.referencia}</span></div>
      </div>
    </a>
  );
}
