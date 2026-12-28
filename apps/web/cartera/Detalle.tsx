import Link from "next/link";

import { datosDe, estadoDe, type Oferta, type Revision, type Tipo } from "./ficha";
import { Icono, type NombreDeIcono } from "./Icono";
import estilos from "./panel.module.css";

const ICONO_DE: Partial<Record<string, NombreDeIcono>> = {
  Operación: "operacion",
  Tipo: "propiedades",
  Superficie: "superficie",
  "Precio por hectárea": "precio",
  "Precio total": "precio",
  Precio: "precio",
  Acceso: "camino",
  Agua: "agua",
  Mejoras: "mejoras",
};

export function Detalle({
  slug,
  oferta,
  tipo,
  revision,
}: {
  slug: string;
  oferta: Oferta;
  tipo: Tipo;
  revision: Revision | undefined;
}) {
  const contenido = revision?.contenido;
  const estado = estadoDe(oferta);
  const editable = estado.grupo !== "en_revision" && estado.grupo !== "vendida" && estado.texto !== "Retirada";
  return (
    <>
      <Link className={estilos.back} href={`/panel/${slug}`}>
        <Icono nombre="volver" /> Volver a Propiedades
      </Link>
      <div className={estilos.head}>
        <div>
          <h1>
            {contenido?.titulo ?? "Sin nombre"} <span className={`${estilos.st} ${estilos[estado.tono]}`}>{estado.texto}</span>
          </h1>
          <p className={`${estilos.muted} ${estilos.dato}`}>
            <Icono nombre="lugar" />
            {[oferta.referencia.toUpperCase(), contenido?.zona].filter(Boolean).join(" · ")}
          </p>
        </div>
        <div className={estilos.row}>
          {editable && (
            <Link className={estilos.btn} href={`/panel/${slug}/propiedad/${oferta.referencia}/editar`}>
              <Icono nombre="editar" /> Editar
            </Link>
          )}
        </div>
      </div>
      <div className={estilos.box}>
        <h2>
          <Icono nombre="datos" /> Datos
        </h2>
        <dl className={estilos.specs}>
          {datosDe(oferta, tipo, contenido).map(([nombre, valor]) => (
            <div key={nombre}>
              <dt>
                <Icono nombre={ICONO_DE[nombre] ?? "datos"} />
                {nombre}
              </dt>
              <dd>{valor}</dd>
            </div>
          ))}
        </dl>
        {contenido?.descripcion && <p className={estilos.conAire}>{contenido.descripcion}</p>}
      </div>
    </>
  );
}
