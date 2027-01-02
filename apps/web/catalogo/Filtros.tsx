"use client";

import { Icono } from "./Icono";
import { useEffect, useRef, useState, useSyncExternalStore } from "react";

import { clases } from "../comun/clases";
import e from "./catalogo.module.css";
import { type Busqueda, type Campos, direccion, hayErrores, LARGO_DE_ZONA, superficieInicial } from "./busqueda";

function Opciones({ de }: { de: Record<string, string> }) {
  return Object.entries(de).map(([valor, texto]) => (
    <option key={valor} value={valor}>
      {texto}
    </option>
  ));
}

function Error({ id, texto }: { id: string; texto: string | undefined }) {
  return (
    texto && (
      <p id={id} className={e.error}>
        {texto}
      </p>
    )
  );
}

type Props = { slug: string; busqueda: Busqueda };
const suscribir = () => () => {};

export function CambiarFiltros() {
  const interactivo = useSyncExternalStore(suscribir, () => true, () => false);
  if (!interactivo) return <a className={e.boton} href="#filtros">Cambiar filtros</a>;
  return (
    <button type="button" className={e.boton} aria-haspopup="dialog"
      onClick={() => document.querySelector<HTMLDialogElement>("#filtros")?.showModal()}>
      Cambiar filtros
    </button>
  );
}

export function Filtros({ slug, busqueda }: Props) {
  const dialogo = useRef<HTMLDialogElement>(null);
  const interactivo = useSyncExternalStore(suscribir, () => true, () => false);
  const revisar = hayErrores(busqueda.errores);
  const [sesion, reiniciar] = useState(0);
  useEffect(() => {
    if (revisar && interactivo) {
      dialogo.current?.showModal();
      dialogo.current?.querySelector<HTMLElement>('[aria-invalid="true"]')?.focus();
    }
  }, [revisar, interactivo]);
  if (!interactivo) {
    return (
      <details id="filtros" className={e.sinJs} open={revisar}>
        <summary className={clases(e.boton, e.segundo)}>Filtros</summary>
        <Formulario slug={slug} busqueda={busqueda} sinJs />
      </details>
    );
  }
  return (
    <>
      <button type="button" className={clases(e.boton, e.segundo)} aria-haspopup="dialog"
        onClick={() => dialogo.current?.showModal()}>
        <Icono de="filtro" />Filtros
      </button>
      <dialog id="filtros" className={e.dialogo} ref={dialogo} aria-labelledby="titulo-filtros" onClose={() => reiniciar(sesion + 1)}>
        <div className={e.cabecera}>
          <h2 id="titulo-filtros">Filtros</h2>
          <button type="button" className="btn" aria-label="Cerrar" onClick={() => dialogo.current?.close()}><span aria-hidden="true">×</span></button>
        </div>
        <Formulario key={sesion} slug={slug} busqueda={busqueda} />
      </dialog>
    </>
  );
}

function Formulario({ slug, busqueda, sinJs }: Props & { sinJs?: boolean }) {
  const { campos, errores, mapa } = busqueda;
  const [tipo, elegir] = useState(campos.tipo);
  const [cambio, marcar] = useState(false);
  const inicial = cambio ? superficieInicial(tipo) : campos;
  const general = !tipo && !cambio && Boolean(campos.min || campos.max || campos.hectarea);
  const sinTipo = !tipo && !general;
  const porHa = tipo === "campo" || (!cambio && Boolean(campos.hectarea));
  const estado = (campo: keyof typeof errores) =>
    errores[campo] && (!cambio || campo === "total" || campo === "zona")
      ? { className: e.mal, "aria-invalid": true as const, "aria-describedby": `error-${campo}` }
      : {};
  return (
    <form className={e.formulario} action={`/${slug}`} method="get">
      {sinJs && <input type="hidden" name="tipoAnterior" value={campos.tipo} />}
      <div>
        <label htmlFor="zona">Zona</label>
        <input id="zona" name="zona" defaultValue={campos.zona} maxLength={LARGO_DE_ZONA}
          placeholder="Localidad o paraje" {...estado("zona")} />
        <Error id="error-zona" texto={errores.zona} />
      </div>
      <div className={e.dos}>
        <label>Operación
          <select name="operacion" defaultValue={campos.operacion}>
            <Opciones de={{ "": "Venta y alquiler", venta: "Venta", alquiler: "Alquiler" }} />
          </select>
        </label>
        <label>Propiedad
          <select name="tipo" value={tipo} onChange={(ev) => { elegir(ev.target.value as Campos["tipo"]); marcar(true); }}>
            <Opciones de={{ "": "Todos los tipos", campo: "Campos", casa: "Casas", lote: "Lotes" }} />
          </select>
        </label>
      </div>
      <fieldset key={tipo} disabled={sinTipo}>
        <legend>Superficie</legend>
        {sinTipo ? <p>Elegí el tipo para usar la unidad correcta.</p> : (
          <>
            <div className={e.dos}>
              <label>Medida
                <select name="medida" defaultValue={inicial.medida}>
                  <Opciones de={{ ofrecida: "Ofrecida", cubierta: "Cubierta", terreno: "Del terreno" }} />
                </select>
              </label>
              <label>Unidad
                <select name="unidad" defaultValue={inicial.unidad}><Opciones de={{ ha: "ha", m2: "m²" }} /></select>
              </label>
              <label>Límite inferior
                <select name="contar" defaultValue={cambio ? "desde" : campos.contar}>
                  <Opciones de={{ desde: "Desde", mas: "Más de" }} />
                </select>
              </label>
              <label>Mínimo
                <input name="min" inputMode="decimal" autoComplete="off" placeholder="Sin límite"
                  defaultValue={cambio ? "" : campos.min} {...estado("min")} />
              </label>
            </div>
            {!cambio && <Error id="error-min" texto={errores.min} />}
            <label>Hasta, inclusive
              <input name="max" inputMode="decimal" autoComplete="off" placeholder="Sin límite"
                defaultValue={cambio ? "" : campos.max} {...estado("max")} />
            </label>
            {!cambio && <Error id="error-max" texto={errores.max} />}
            {cambio && <p role="status">Completá de nuevo los límites para esta unidad.</p>}
          </>
        )}
      </fieldset>
      <div className={e.dos}>
        <label>Moneda
          <select name="moneda" defaultValue={campos.moneda}><Opciones de={{ USD: "USD", ARS: "ARS" }} /></select>
        </label>
        <label>Precio total máximo
          <input name="total" inputMode="decimal" autoComplete="off" placeholder="Sin límite"
            defaultValue={campos.total} {...estado("total")} />
        </label>
      </div>
      <Error id="error-total" texto={errores.total} />
      {porHa && (
        <label>Precio máximo por hectárea
          <input name="hectarea" inputMode="decimal" autoComplete="off" placeholder="Sin límite"
            defaultValue={cambio ? "" : campos.hectarea} {...estado("hectarea")} />
        </label>
      )}
      {!cambio && <Error id="error-hectarea" texto={errores.hectarea} />}
      <p>Con un máximo de precio, se excluyen las propiedades a consultar.</p>
      {mapa && <input type="hidden" name="mapa" value="1" />}
      <div className={e.acciones}>
        {busqueda.puestos > 0 && <a href={direccion(slug, { mapa })}>Limpiar filtros</a>}
        <button type="submit" className={e.boton}>Ver resultados</button>
      </div>
    </form>
  );
}
