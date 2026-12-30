/** El contorno que se dibuja sobre el mapa (C-15). No reemplaza la superficie ofrecida, y solo se publica si es exacta y tiene permiso (M25). */
import type { components } from "@inmorural/cliente";

import { mostrarSuperficie } from "../cartera/lectura";
import type { Par } from "./datos";

export type Parcela = components["schemas"]["Parcela"];
type Contorno = NonNullable<Parcela["contorno"]>;

export type Trazo = {
  /** Las esquinas, sin repetir la primera al final. */
  vertices: readonly Par[];
  cerrado: boolean;
  fuente: "manual" | "arba";
  /** Guardado con varias partes, huecos o demasiadas esquinas: se muestra entero y no se corrige a mano. */
  entero?: Contorno;
  /** Lo que mide el guardado entero, según la API. */
  area?: number;
};

export const SIN_TRAZO: Trazo = { vertices: [], cerrado: false, fuente: "manual" };

/** Más esquinas que estas no se pueden mover una por una en la pantalla. */
const ESQUINAS_MOVIBLES = 200;
/** Lo mismo que exige la API (E03_03). */
const AREA_MINIMA_M2 = 1;
const AREA_MAXIMA_M2 = 10_000_000_000;

/** Siete decimales: cerca de un centímetro, la precisión con que guarda la API. */
export const afinar = ([longitud, latitud]: Par): Par => [Number(longitud.toFixed(7)), Number(latitud.toFixed(7))];

export function trazoDe(parcela: Parcela | undefined, area?: string): Trazo {
  const contorno = parcela?.contorno;
  if (!contorno) return SIN_TRAZO;
  const partes = contorno.coordinates as unknown as Par[][][];
  const fuente = parcela.fuente ?? "manual";
  const anillo = partes[0]?.[0] ?? [];
  if (partes.length === 1 && partes[0]?.length === 1 && anillo.length - 1 <= ESQUINAS_MOVIBLES) {
    return { vertices: anillo.slice(0, -1), cerrado: true, fuente };
  }
  return { vertices: [], cerrado: true, fuente, entero: contorno, ...(area && { area: Number(area) }) };
}

const hayDibujo = (t: Trazo): boolean => t.entero !== undefined || t.vertices.length > 0;
export const estaAbierto = (t: Trazo): boolean => hayDibujo(t) && !t.cerrado;

/** Lo que se manda a la API, o `undefined` si no hay un contorno cerrado. */
export function contornoDe(t: Trazo): Contorno | undefined {
  if (t.entero) return t.entero;
  const [primera] = t.vertices;
  if (!t.cerrado || !primera) return undefined;
  const anillo = [...t.vertices, primera].map(([x, y]) => [x, y]);
  return { type: "MultiPolygon", coordinates: [[anillo]] } as unknown as Contorno;
}

/** Los anillos exteriores, para encuadrar el mapa. */
export const puntosDelTrazo = (t: Trazo): readonly Par[] =>
  t.entero ? (t.entero.coordinates as unknown as Par[][][]).flatMap((parte) => parte[0] ?? []) : t.vertices;

/** Las esquinas en metros sobre un plano, con origen en la primera. Alcanza para el tamaño de un campo. */
function enMetros(vertices: readonly Par[]): [number, number][] {
  const [origen] = vertices;
  if (!origen) return [];
  const grado = Math.PI / 180;
  const latitud = (vertices.reduce((suma, v) => suma + v[1], 0) / vertices.length) * grado;
  const w = 1 - 0.00669437999014 * Math.sin(latitud) ** 2;
  const este = (grado * 6378137 * Math.cos(latitud)) / Math.sqrt(w);
  const norte = (grado * 6378137 * (1 - 0.00669437999014)) / w ** 1.5;
  return vertices.map(([x, y]) => [(x - origen[0]) * este, (y - origen[1]) * norte]);
}

/** Metros cuadrados del dibujo: una medida para controlar, nunca la que se publica. */
export function medir(t: Trazo): number | undefined {
  if (t.entero) return t.area;
  if (!t.cerrado) return undefined;
  const m = enMetros(t.vertices);
  const suma = m.reduce((total, [x, y], i) => {
    const [x2, y2] = m[(i + 1) % m.length] ?? [0, 0];
    return total + x * y2 - x2 * y;
  }, 0);
  return Math.abs(suma / 2);
}

type Plano = [number, number];
const giro = (a: Plano, b: Plano, c: Plano) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
const dentro = (a: Plano, b: Plano, c: Plano) =>
  Math.min(a[0], b[0]) <= c[0] && c[0] <= Math.max(a[0], b[0]) && Math.min(a[1], b[1]) <= c[1] && c[1] <= Math.max(a[1], b[1]);

/** Si dos lados se cruzan o se tocan. */
function seCortan(a: Plano, b: Plano, c: Plano, d: Plano): boolean {
  const [g1, g2, g3, g4] = [giro(a, b, c), giro(a, b, d), giro(c, d, a), giro(c, d, b)];
  if (((g1 > 0 && g2 < 0) || (g1 < 0 && g2 > 0)) && ((g3 > 0 && g4 < 0) || (g3 < 0 && g4 > 0))) return true;
  return (
    (g1 === 0 && dentro(a, b, c)) || (g2 === 0 && dentro(a, b, d)) || (g3 === 0 && dentro(c, d, a)) || (g4 === 0 && dentro(c, d, b))
  );
}

/** Por qué no sirve un contorno cerrado. La última palabra la tiene la API. */
export function problemaDe(t: Trazo): "cruza" | "chico" | "grande" | undefined {
  if (!t.cerrado || t.entero) return undefined;
  const m = enMetros(t.vertices);
  const lado = (i: number): [Plano, Plano] => [m[i] ?? [0, 0], m[(i + 1) % m.length] ?? [0, 0]];
  for (let i = 0; i < m.length; i++) {
    for (let j = i + 2; j < m.length; j++) {
      // El primero y el último son vecinos: comparten una esquina.
      if (i === 0 && j === m.length - 1) continue;
      if (seCortan(...lado(i), ...lado(j))) return "cruza";
    }
  }
  const area = medir(t) ?? 0;
  if (area < AREA_MINIMA_M2) return "chico";
  return area > AREA_MAXIMA_M2 ? "grande" : undefined;
}

/** El mismo contorno escrito igual: la API puede devolverlo empezando por otra esquina o en el otro sentido. */
function huella(t: Trazo): string {
  if (t.entero) return JSON.stringify(t.entero.coordinates);
  const textos = t.vertices.map((v) => afinar(v).join(" "));
  if (!t.cerrado) return `abierto ${textos.join()}`;
  const desde = (lista: string[]) => {
    const i = lista.indexOf([...lista].sort()[0] ?? "");
    return [...lista.slice(i), ...lista.slice(0, i)].join();
  };
  return [desde(textos), desde([...textos].reverse())].sort()[0] ?? "";
}
export const mismoTrazo = (uno: Trazo, otro: Trazo): boolean =>
  hayDibujo(uno) === hayDibujo(otro) && huella(uno) === huella(otro);

const ENTERO = new Intl.NumberFormat("es-AR", { maximumFractionDigits: 0 });
const UN_DECIMAL = new Intl.NumberFormat("es-AR", { maximumFractionDigits: 1 });
export const medida = (m2: number): string =>
  m2 >= 20_000 ? `${UN_DECIMAL.format(m2 / 10_000)} ha` : `${ENTERO.format(m2)} m²`;

/** La superficie ofrecida de un lote, en metros cuadrados. */
export const ofrecidaDeLote = (area: string): string => `${mostrarSuperficie(area, "m2")} m²`;

/** Lo que ve la persona sobre el dibujo, en pocas palabras. */
export function dichoDelTrazo(t: Trazo): string {
  if (!hayDibujo(t)) return "Sin dibujo";
  if (!t.cerrado) return "Sin cerrar";
  if (problemaDe(t)) return "No se puede medir";
  const m2 = medir(t);
  return m2 === undefined ? "Dibujado" : medida(m2);
}
