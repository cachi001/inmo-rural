/** Los filtros del catálogo, tal como viajan en la dirección. Sin red: se prueban solos. */
import { leerImporte, leerSuperficie } from "../cartera/lectura";
import type { Consulta } from "./api";

export type Parametros = Record<string, string | string[] | undefined>;

/** Lo que el visitante eligió o escribió, tal cual: se le devuelve igual si algo está mal. */
export type Campos = {
  tipo: "" | "campo" | "casa" | "lote";
  operacion: "" | "venta" | "alquiler";
  zona: string;
  medida: "ofrecida" | "cubierta" | "terreno";
  contar: "desde" | "mas";
  min: string;
  max: string;
  unidad: "ha" | "m2";
  moneda: "USD" | "ARS";
  total: string;
  hectarea: string;
};
export type Errores = Partial<Record<"zona" | "min" | "max" | "total" | "hectarea", string>>;

export type Busqueda = {
  campos: Campos;
  errores: Errores;
  consulta: Consulta;
  /** Cuántos filtros están puestos. */
  puestos: number;
  mapa: boolean;
  cursor: string | undefined;
};

const VACIOS: Campos = {
  tipo: "",
  operacion: "",
  zona: "",
  medida: "ofrecida",
  contar: "desde",
  min: "",
  max: "",
  unidad: "ha",
  moneda: "USD",
  total: "",
  hectarea: "",
};

export const LARGO_DE_ZONA = 80;

const uno = (valor: string | string[] | undefined): string => (Array.isArray(valor) ? valor[0] : valor)?.trim() ?? "";

function opcion<T extends string>(valor: string, admitidas: readonly T[], otra: T): T {
  return admitidas.find((o) => o === valor) ?? otra;
}

/** De la dirección a lo que se muestra en el formulario y lo que se le pide a la API. */
export function leerBusqueda(parametros: Parametros): Busqueda {
  const texto = (nombre: string) => uno(parametros[nombre]);
  const campos: Campos = {
    tipo: opcion(texto("tipo"), ["campo", "casa", "lote"], VACIOS.tipo),
    operacion: opcion(texto("operacion"), ["venta", "alquiler"], VACIOS.operacion),
    zona: texto("zona"),
    medida: opcion(texto("medida"), ["cubierta", "terreno"], VACIOS.medida),
    contar: opcion(texto("contar"), ["mas"], VACIOS.contar),
    min: texto("min"),
    max: texto("max"),
    unidad: opcion(texto("unidad"), ["m2"], VACIOS.unidad),
    moneda: opcion(texto("moneda"), ["ARS"], VACIOS.moneda),
    total: texto("total"),
    hectarea: texto("hectarea"),
  };
  const errores: Errores = {};
  const consulta: Consulta = {};

  if (campos.tipo) consulta.tipo = campos.tipo;
  if (campos.operacion) consulta.operacion = campos.operacion;
  if ([...campos.zona].length > LARGO_DE_ZONA) errores.zona = `Escribí hasta ${LARGO_DE_ZONA} letras.`;
  else if (campos.zona) consulta.zona = campos.zona;

  const superficie = (campo: "min" | "max"): string | undefined => {
    if (!campos[campo]) return undefined;
    const area = leerSuperficie(campos[campo], campos.unidad);
    if (area === null) errores[campo] = `No se entiende «${campos[campo]}». Escribilo como 1.250 o 36,1.`;
    return area ?? undefined;
  };
  const min = superficie("min");
  const max = superficie("max");
  if (min !== undefined && max !== undefined) {
    const [desde, hasta] = [min, max].map((area) => BigInt(area.replace(".", ""))) as [bigint, bigint];
    if (desde > hasta) errores.min = "El mínimo no puede ser mayor que el máximo.";
    else if (desde === hasta && campos.contar === "mas") errores.min = "«Más de» pide un máximo mayor que el mínimo.";
  }
  if (min !== undefined || max !== undefined) consulta.medida = campos.medida;
  if (min !== undefined) {
    consulta.min_m2 = min;
    if (campos.contar === "mas") consulta.minimo_exclusivo = true;
  }
  if (max !== undefined) consulta.max_m2 = max;

  const importe = (campo: "total" | "hectarea"): string | undefined => {
    if (!campos[campo]) return undefined;
    const valor = leerImporte(campos[campo]);
    if (valor === null) errores[campo] = `No se entiende «${campos[campo]}». Escribilo como 7.800 o 7.800,50.`;
    return valor ?? undefined;
  };
  const total = importe("total");
  const hectarea = importe("hectarea");
  // La moneda sola no filtra: el formulario siempre manda una.
  if (total !== undefined || hectarea !== undefined) consulta.moneda = campos.moneda;
  if (total !== undefined) consulta.max_total = total;
  if (hectarea !== undefined) consulta.max_ha = hectarea;

  const puestos = [campos.tipo, campos.operacion, campos.zona, campos.min || campos.max, campos.total || campos.hectarea];
  return {
    campos,
    errores,
    consulta,
    puestos: puestos.filter(Boolean).length,
    mapa: texto("mapa") === "1",
    cursor: texto("cursor") || undefined,
  };
}

export const hayErrores = (errores: Errores): boolean => Object.keys(errores).length > 0;

/** La dirección de una vista de la misma búsqueda. Lo que vale lo de siempre no se escribe. */
export function direccion(
  slug: string,
  { campos, mapa, cursor }: { campos?: Campos; mapa?: boolean; cursor?: string | undefined },
): string {
  const partes = new URLSearchParams();
  for (const [nombre, valor] of Object.entries(campos ?? {})) {
    if (valor !== VACIOS[nombre as keyof Campos]) partes.set(nombre, valor);
  }
  if (mapa) partes.set("mapa", "1");
  if (cursor) partes.set("cursor", cursor);
  const texto = partes.toString();
  return `/${slug}${texto && `?${texto}`}`;
}
