"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";

import type { Estado, Fila } from "./ficha";
import { Icono } from "./Icono";
import { Buscador } from "../comun/pantalla/Buscador";
import estilos from "./panel.module.css";

const PESTANAS: readonly (readonly [string, Estado | undefined])[] = [
  ["Todas", undefined],
  ["Disponibles", "disponible"],
  ["Reservadas", "reservada"],
  ["Vendidas", "vendida"],
  ["Ocultas", "oculta"],
  ["En revisión", "en_revision"],
  ["Borradores", "borrador"],
];
/** Cómo se nombra cada estado cuando hay uno solo. */
const UNA: Record<Estado, string> = {
  disponible: "disponible",
  reservada: "reservada",
  vendida: "vendida",
  oculta: "oculta",
  en_revision: "en revisión",
  borrador: "borrador",
};
const FILTRO_DE_TIPO = [
  ["campo", "Campos"],
  ["lote", "Lotes"],
  ["casa", "Casas"],
  ["departamento", "Departamentos"],
  ["local", "Locales"],
] as const;

const sinAcentos = (texto: string) => texto.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();

export function filtrar(
  filas: readonly Fila[],
  { texto, tipo, estado }: { texto: string; tipo: string; estado: Estado | undefined },
): Fila[] {
  const buscado = sinAcentos(texto.trim());
  return filas.filter(
    (f) =>
      (!buscado || sinAcentos(`${f.nombre} ${f.referencia} ${f.paraje} ${f.loteo ?? ""}`).includes(buscado)) &&
      (!tipo || f.tipo === tipo) &&
      (!estado || f.estado.grupo === estado),
  );
}

export function Cartera({ slug, filas }: { slug: string; filas: readonly Fila[] }) {
  const router = useRouter();
  const [texto, setTexto] = useState("");
  const [tipo, setTipo] = useState("");
  const [estado, setEstado] = useState<Estado>();
  const nueva = (
    <Link className={estilos.btn} href={`/panel/${slug}/nueva`}>
      <Icono nombre="mas" /> Nueva propiedad
    </Link>
  );
  const visibles = filtrar(filas, { texto, tipo, estado });
  // La cantidad va acá arriba, no en los filtros, y es la del estado elegido.
  const cuantas = filtrar(filas, { texto: "", tipo: "", estado }).length;
  const nombre = PESTANAS.find(([, grupo]) => grupo === estado)?.[0].toLowerCase();
  const resumen = `${cuantas} ${estado ? (cuantas === 1 ? UNA[estado] : nombre) : "en total"}`;
  return (
    <>
      <div className={estilos.head}>
        <div>
          <h1>Propiedades</h1>
          <p className={estilos.muted}>{resumen}</p>
        </div>
        <div className={estilos.row}>{filas.length > 0 && nueva}</div>
      </div>
      {filas.length === 0 ? (
        <div className={estilos.empty}>
          <p className={estilos.grande}>
            <Icono nombre="propiedades" />
          </p>
          <h3>Todavía no cargaste propiedades</h3>
          <p className={estilos.muted}>Se guardan como borrador y nadie las ve hasta que se aprueben.</p>
          <p className={estilos.conAire}>{nueva}</p>
        </div>
      ) : (
        <>
          <Buscador texto="Buscar por nombre o referencia" valor={texto} alEscribir={setTexto}>
            <label>
              Tipo
              <select value={tipo} onChange={(e) => setTipo(e.target.value)}>
                <option value="">Todos los tipos</option>
                {FILTRO_DE_TIPO.map(([valor, nombre]) => (
                  <option key={valor} value={valor}>
                    {nombre}
                  </option>
                ))}
              </select>
            </label>
          </Buscador>
          <div className={estilos.pest} role="group" aria-label="Estado">
            {PESTANAS.map(([nombre, grupo]) => (
              <button key={nombre} type="button" aria-pressed={estado === grupo} onClick={() => setEstado(grupo)}>
                {nombre}
              </button>
            ))}
          </div>
          {/* El mismo buscador con «Filtros» de Usuarios. */}
          <table className={`${estilos.tabla} ${estilos.lista}`}>
            <thead>
              <tr>
                <th />
                <th>Propiedad</th>
                <th>Superficie</th>
                <th>Precio</th>
                <th>Estado</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {visibles.length === 0 && (
                <tr>
                  <td colSpan={6}>No hay propiedades con esos filtros.</td>
                </tr>
              )}
              {visibles.map((f) => {
                const destino = `/panel/${slug}/propiedad/${f.referencia}`;
                return (
                  <tr
                    key={f.referencia}
                    data-ir
                    onClick={(e) => {
                      if (!(e.target as Element).closest("a")) router.push(destino);
                    }}
                  >
                    <td className={estilos.foto}>
                      <div className={estilos.sinfoto} role="img" aria-label="Sin fotos">
                        <Icono nombre="propiedades" />
                      </div>
                    </td>
                    <td>
                      <Link href={destino}>
                        <b>{f.nombre}</b>
                      </Link>
                      <div className={`${estilos.muted} ${estilos.small}`}>
                        <Icono nombre="lugar" />
                        {[f.referencia.toUpperCase(), f.loteo ?? f.paraje].filter(Boolean).join(" · ")}
                      </div>
                    </td>
                    <td>
                      <span className={estilos.dato}>
                        <Icono nombre="superficie" />
                        {f.superficie}
                      </span>
                    </td>
                    <td>{f.precio}</td>
                    <td>
                      <span className={`${estilos.st} ${estilos[f.estado.tono]}`}>
                        {f.estado.texto}
                      </span>
                    </td>
                    <td>
                      <div className={estilos.filaAcc}>
                        <Link className={`${estilos.btn} ${estilos.sec} ${estilos.sm}`} href={destino}>
                          Ver detalle
                        </Link>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </>
      )}
    </>
  );
}
