"use client";

import { useState } from "react";

import { clases } from "../comun/clases";
import { contiene } from "../comun/parecido";
import { MenuDeAcciones } from "../comun/pantalla/Acciones";
import { Buscador } from "../comun/pantalla/Buscador";
import { Lista } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso, Cabecera, Estado } from "../comun/pantalla/Piezas";
import { type Renglon, SITUACION, type Situacion } from "./tipos";

const FILTROS: readonly Situacion[] = ["pendiente", "habilitada", "suspendida", "rechazada"];

export function Inmobiliarias({
  renglones,
  faltan = false,
  hayMas = false,
}: {
  renglones: readonly Renglon[];
  /** No se pudieron leer las solicitudes. */
  faltan?: boolean;
  /** Se ven solo las más nuevas de cada estado. */
  hayMas?: boolean;
}) {
  const [filtro, setFiltro] = useState<Situacion>();
  const [busqueda, setBusqueda] = useState("");
  const [provincia, setProvincia] = useState("");
  const [porNombre, setPorNombre] = useState(false);
  const pendientes = renglones.filter((r) => r.situacion === "pendiente").length;
  // El lugar es «Localidad, Provincia»: solo se ofrecen las provincias que están en la lista.
  const provinciaDe = (r: Renglon) => r.lugar.split(", ").at(-1) ?? "";
  const provincias = [...new Set(renglones.map(provinciaDe).filter(Boolean))].sort();
  const elegidos = renglones.filter(
    (r) =>
      (!filtro || r.situacion === filtro) &&
      (!provincia || provinciaDe(r) === provincia) &&
      contiene(busqueda, r.nombre, r.encargado),
  );
  const visibles = porNombre ? elegidos.toSorted((a, b) => a.nombre.localeCompare(b.nombre, "es")) : elegidos;
  const registrar = (
    <a className={clases(estilos.boton, renglones.length > 0 && estilos.ancho)} href="/administracion/registrar">
      + Registrar una inmobiliaria
    </a>
  );
  const bajada = faltan
    ? ""
    : pendientes === 0
      ? "No hay solicitudes por responder"
      : pendientes === 1
        ? "1 solicitud espera tu aprobación"
        : `${pendientes}${hayMas && pendientes >= 100 ? " o más" : ""} solicitudes esperan tu aprobación`;

  const avisos = (
    <>
      {faltan && (
        <Aviso tipo="mal">No pudimos cargar todas las solicitudes. Volvé a cargar la página en un momento.</Aviso>
      )}
      {hayMas && (
        <Aviso tipo="atencion">Hay más solicitudes: se ven las 100 más nuevas de cada estado.</Aviso>
      )}
    </>
  );

  if (renglones.length === 0) {
    return (
      <>
        <Cabecera titulo="Inmobiliarias" bajada={bajada} />
        {avisos}
        <div className={estilos.vacio}>
          {!faltan && (
            <>
              <b>Todavía no hay inmobiliarias</b>
              <p className={estilos.tenue}>Cuando alguien envíe una solicitud, aparece acá.</p>
            </>
          )}
          {registrar}
        </div>
      </>
    );
  }

  return (
    <>
      <Cabecera titulo="Inmobiliarias" bajada={bajada}>
        {registrar}
      </Cabecera>
      {avisos}
      <Buscador texto="Buscar inmobiliaria" valor={busqueda} alEscribir={setBusqueda}>
        <Lista etiqueta="Provincia" value={provincia} onChange={(e) => setProvincia(e.target.value)}>
          <option value="">Todas las provincias</option>
          {provincias.map((nombre) => (
            <option key={nombre}>{nombre}</option>
          ))}
        </Lista>
        <Lista etiqueta="Ordenar por" value={porNombre ? "nombre" : "estado"} onChange={(e) => setPorNombre(e.target.value === "nombre")}>
          <option value="estado">Estado</option>
          <option value="nombre">Nombre</option>
        </Lista>
      </Buscador>
      <div className={estilos.filtros} role="group" aria-label="Filtrar por estado">
        <button type="button" aria-pressed={!filtro} onClick={() => setFiltro(undefined)}>
          Todas
        </button>
        {FILTROS.map((situacion) => (
          <button
            key={situacion}
            type="button"
            aria-pressed={filtro === situacion}
            onClick={() => setFiltro(situacion)}
          >
            {SITUACION[situacion].filtro}
          </button>
        ))}
      </div>
      {visibles.length === 0 ? (
        <div className={estilos.vacio}>
          <p className={estilos.tenue}>No hay ninguna con esa búsqueda o esos filtros.</p>
        </div>
      ) : (
        <table className={estilos.tabla}>
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Localidad</th>
              <th>Encargado</th>
              <th>Estado</th>
              <th aria-label="Acciones" />
            </tr>
          </thead>
          <tbody>
            {visibles.map((renglon) => (
              <tr key={renglon.id}>
                <td>
                  <b>{renglon.nombre}</b>
                </td>
                <td>{renglon.lugar}</td>
                <td>{renglon.encargado}</td>
                <td>
                  <Estado tono={SITUACION[renglon.situacion].tono}>
                    {SITUACION[renglon.situacion].nombre}
                  </Estado>
                </td>
                <td>
                  <Acciones renglon={renglon} />
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </>
  );
}

function Acciones({ renglon: { id, nombre, situacion } }: { renglon: Renglon }) {
  const suave = clases(estilos.boton, estilos.suave);
  const peligro = clases(estilos.boton, estilos.peligro);
  const solicitud = situacion === "pendiente" || situacion === "rechazada";
  const detalle = `/administracion/${solicitud ? "solicitudes" : "inmobiliarias"}/${id}`;
  return (
    <MenuDeAcciones de={nombre}>
      <a className={clases(estilos.boton, estilos.secundario)} href={detalle}>
        Ver detalle
      </a>
      {situacion === "habilitada" && (
        <a className={peligro} href={`${detalle}/suspender`}>
          Suspender
        </a>
      )}
      {situacion === "suspendida" && (
        <a className={suave} href={detalle}>
          Reactivar
        </a>
      )}
      {solicitud && (
        <a className={suave} href={detalle}>
          {situacion === "pendiente" ? "Aprobar" : "Aprobar igual"}
        </a>
      )}
      {situacion === "pendiente" && (
        <a className={peligro} href={`${detalle}/rechazar`}>
          Rechazar
        </a>
      )}
    </MenuDeAcciones>
  );
}
