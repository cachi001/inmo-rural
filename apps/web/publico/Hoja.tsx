import { OPERACIONES } from "../cartera/ficha";
import { Logotipo } from "../comun/Logotipo";
import { FechaDeImpresion } from "./Acciones";
import type { Ficha } from "./api";
import { contactoEscrito } from "./contacto";
import { caracteristicasDe, vistaDe } from "./datos";
import { Codigo, Inmobiliaria } from "./Partes";
import e from "./publico.module.css";

/** La hoja A4. En pantalla no se ve: reemplaza a la página al imprimir. Sin mapa, menús ni botones. */
export function Hoja({ ficha }: { ficha: Ficha }) {
  const vista = vistaDe(ficha);
  return (
    <section className={e.hoja}>
      <div className={e.cabecera}>
        <Inmobiliaria nombre={ficha.agencia} sobre={`En ${OPERACIONES[ficha.operacion].toLowerCase()}`} />
        <Logotipo />
      </div>
      <h1>{ficha.titulo}</h1>
      <p className="muted">
        {ficha.zona} · ref. {ficha.referencia}
      </p>
      <b className={e.monto}>{vista.precio}</b>
      {vista.porHectarea && <p className={`muted ${e.chica}`}>{vista.porHectarea}</p>}
      <dl className={e.datos}>
        {caracteristicasDe(ficha)
          .filter(([clave]) => clave !== "Operación")
          .map(([clave, valor]) => (
            <div key={clave} className={e.renglon}>
              <dt>{clave}</dt>
              <dd>
                <div className={e.corto}>{valor}</div>
              </dd>
            </div>
          ))}
      </dl>
      {ficha.descripcion && <p className={e.relato}>{ficha.descripcion}</p>}
      <div className={e.pie}>
        <Codigo url={ficha.url} />
        <div>
          <b>Escaneá el código para ver los datos al día</b>
          <p className={`muted ${e.chica}`}>
            {ficha.agencia} · {contactoEscrito(ficha)}
          </p>
          <p className={`muted ${e.chica}`}>{ficha.url.replace("https://", "")}</p>
          <p className={`muted ${e.chica} ${e.fecha}`}>
            Impreso el <FechaDeImpresion abierta={new Date().toISOString()} />. El precio y la disponibilidad pueden cambiar.
          </p>
        </div>
      </div>
    </section>
  );
}
