"use client";

import { Icono } from "../catalogo/Icono";
import { useState } from "react";

import { type Campos, LARGO_DE_ZONA, RANGOS } from "../catalogo/busqueda";
import e from "./portada.module.css";

export function Buscador() {
  const [tipo, elegir] = useState<Campos["tipo"]>("");
  return (
    <form className={e.buscador} action="/propiedades" method="get">
      <label>
        Zona
        <input name="zona" maxLength={LARGO_DE_ZONA} placeholder="Localidad o paraje" />
      </label>
      <label>
        Operación
        <select name="operacion">
          <option value="">Venta y alquiler</option>
          <option value="venta">Venta</option>
          <option value="alquiler">Alquiler</option>
        </select>
      </label>
      <label>
        Propiedad
        <select name="tipo" value={tipo} onChange={(ev) => elegir(ev.target.value as Campos["tipo"])}>
          <option value="">Todos los tipos</option>
          <option value="campo">Campos</option>
          <option value="casa">Casas</option>
          <option value="lote">Lotes</option>
        </select>
      </label>
      <label>
        {tipo === "casa" ? "Cubierta en m²" : tipo === "campo" ? "Superficie en ha" : tipo ? "Superficie en m²" : "Superficie"}
        <select key={tipo} name="sup" disabled={!tipo}>
          <option value="">{tipo ? "Cualquiera" : "Elegí un tipo"}</option>
          {tipo && Object.entries(RANGOS[tipo]).map(([valor, { texto }]) => (
            <option key={valor} value={valor}>{texto}</option>
          ))}
        </select>
      </label>
      <button type="submit" className="btn primary">
        <Icono de="buscar" />
        Buscar
      </button>
    </form>
  );
}
