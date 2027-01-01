"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState, useSyncExternalStore } from "react";

import type { Estado, Fila } from "./ficha";
import { GuardadoEnSesion } from "./GuardadoEnSesion";
import { Icono } from "./Icono";
import { Buscador } from "../comun/pantalla/Buscador";
import estilos from "./panel.module.css";

type Pestana = readonly [string, Estado | undefined];
const TODAS: Pestana = ["Todas", undefined];
const BORRADORES: Pestana = ["Borradores", "borrador"];
const ESTADOS: readonly Pestana[] = [
  ["Disponibles", "disponible"],
  ["Reservadas", "reservada"],
  ["Vendidas", "vendida"],
  ["Ocultas", "oculta"],
  ["En revisión", "en_revision"],
];
const PESTANAS = [TODAS, ...ESTADOS, BORRADORES];
const PESTANAS_MOVILES = [TODAS, BORRADORES, ...ESTADOS];
const MOVIL = "(max-width: 899px)";

function alCambiarAncho(avisar: () => void) {
  const consulta = window.matchMedia(MOVIL);
  consulta.addEventListener("change", avisar);
  return () => consulta.removeEventListener("change", avisar);
}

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

export function cantidadDeResultados(visibles: number, total: number, estado: Estado | undefined) {
  const nombre = PESTANAS.find(([, grupo]) => grupo === estado)?.[0].toLowerCase();
  const unidad = estado ? (total === 1 ? UNA[estado] : nombre) : "en total";
  return visibles === total ? `${total} ${unidad}` : `${visibles} de ${total} ${unidad}`;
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
  const cuantas = filtrar(filas, { texto: "", tipo: "", estado }).length;
  const resumen = cantidadDeResultados(visibles.length, cuantas, estado);
  // El orden visual y el del teclado coinciden incluso al rotar el teléfono.
  // Hasta que el navegador aplique su orden, un toque podría perderse o cambiar de filtro.
  const movil = useSyncExternalStore<boolean | undefined>(
    alCambiarAncho, () => window.matchMedia(MOVIL).matches, () => undefined,
  );
  const preparando = movil === undefined;
  const pestanas = movil ? PESTANAS_MOVILES : PESTANAS;
  return (
    <>
      <div className={estilos.head}>
        <div>
          <h1>Propiedades</h1>
          <p className={estilos.muted} role="status">{resumen}</p>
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
          <Buscador
            texto={movil ? "Buscar" : "Buscar por nombre o referencia"}
            etiqueta={movil ? "Nombre o código" : undefined}
            deshabilitado={preparando}
            valor={texto}
            alEscribir={setTexto}
          >
            <label>
              Tipo
              <select disabled={preparando} value={tipo} onChange={(e) => setTipo(e.target.value)}>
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
            {pestanas.map(([nombre, grupo]) => (
              <button
                key={nombre}
                type="button"
                disabled={preparando}
                aria-pressed={estado === grupo}
                onClick={() => setEstado(grupo)}
              >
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
                const borrador = f.estado.grupo === "borrador";
                const codigo = f.referencia.toUpperCase();
                const titulo = borrador ? `${codigo} · ${f.nombre}` : f.nombre;
                const detalle = [borrador ? "" : codigo, f.loteo ?? f.paraje].filter(Boolean).join(" · ");
                return (
                  <tr
                    key={f.referencia}
                    data-ir
                    onClick={(e) => {
                      if (!(e.target as Element).closest("a")) router.push(destino);
                    }}
                  >
                    <td className={estilos.foto}>
                      <div className={estilos.sinfoto}>
                        {f.portada ? (
                          <img src={"/panel/" + slug + "/fotos/" + f.portada}
                            alt={"Portada de " + titulo} loading="lazy" />
                        ) : <Icono nombre="propiedades" />}
                      </div>
                    </td>
                    <td>
                      <Link href={destino}>
                        <b>{titulo}</b>
                      </Link>
                      {detalle && (
                        <div className={`${estilos.muted} ${estilos.small}`}>
                          <Icono nombre="lugar" />
                          {detalle}
                        </div>
                      )}
                      {borrador && (
                        <>
                          <div className={`${estilos.muted} ${estilos.small}`}>
                            <GuardadoEnSesion ruta={destino} />
                          </div>
                          {f.pendientesDeCarga && (
                            <div className={estilos.pendientesDeCarga}>
                              Pendiente · {f.pendientesDeCarga.join(" · ")}
                            </div>
                          )}
                        </>
                      )}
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
                    <td className={borrador ? estilos.continuar : undefined}>
                      <div className={estilos.filaAcc}>
                        {borrador ? (
                          <Link className={estilos.btn} href={destino + "/editar"}
                            aria-label={"Continuar " + codigo}>
                            Continuar <Icono nombre="seguir" />
                          </Link>
                        ) : (
                          <Link className={`${estilos.btn} ${estilos.sec} ${estilos.sm}`} href={destino}>
                            Ver detalle
                          </Link>
                        )}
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
