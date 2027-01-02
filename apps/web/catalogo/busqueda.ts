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

type Tramo = Partial<Pick<Campos, "min" | "max" | "contar">> & { texto: string };

function tramos(primero: number, segundo: number, unidad: string): Record<string, Tramo> {
  const a = primero.toLocaleString("es-AR");
  const b = segundo.toLocaleString("es-AR");
  return {
    chica: { texto: `Hasta ${a} ${unidad}`, max: String(primero) },
    media: { texto: `Más de ${a} a ${b} ${unidad}`, min: String(primero), max: String(segundo), contar: "mas" },
    grande: { texto: `Más de ${b} ${unidad}`, min: String(segundo), contar: "mas" },
  };
}

export const RANGOS = {
  campo: tramos(20, 40, "ha"),
  casa: tramos(80, 150, "m²"),
  lote: tramos(500, 1000, "m²"),
};

export function superficieInicial(tipo: Campos["tipo"]): Pick<Campos, "medida" | "unidad"> {
  return { medida: tipo === "casa" ? "cubierta" : "ofrecida", unidad: tipo && tipo !== "campo" ? "m2" : "ha" };
}

const uno = (valor: string | string[] | undefined): string => (Array.isArray(valor) ? valor[0] : valor)?.trim() ?? "";

function opcion<T extends string>(valor: string, admitidas: readonly T[], otra: T): T {
  return admitidas.find((o) => o === valor) ?? otra;
}

/** De la dirección a lo que se muestra en el formulario y lo que se le pide a la API. */
export function leerBusqueda(parametros: Parametros): Busqueda {
  const texto = (nombre: string) => uno(parametros[nombre]);
  const tipo = opcion(texto("tipo"), ["campo", "casa", "lote"], VACIOS.tipo);
  // El formulario sin JavaScript no puede reiniciar los controles al cambiar el tipo.
  if (parametros.tipoAnterior !== undefined && texto("tipoAnterior") !== tipo) {
    const { zona, operacion, moneda, total, mapa } = parametros;
    return leerBusqueda({ tipo, zona, operacion, moneda, total, mapa });
  }
  const inicial = superficieInicial(tipo);
  const opciones = tipo && RANGOS[tipo];
  const sup = texto("sup");
  const rango = opciones && !texto("min") && !texto("max") && Object.hasOwn(opciones, sup) ? opciones[sup] : undefined;
  const campos: Campos = {
    tipo,
    operacion: opcion(texto("operacion"), ["venta", "alquiler"], VACIOS.operacion),
    zona: texto("zona"),
    medida: rango ? inicial.medida : opcion(texto("medida"), ["ofrecida", "cubierta", "terreno"], inicial.medida),
    contar: rango?.contar ?? opcion(texto("contar"), ["mas"], VACIOS.contar),
    min: rango?.min ?? texto("min"),
    max: rango?.max ?? texto("max"),
    unidad: rango ? inicial.unidad : opcion(texto("unidad"), ["ha", "m2"], inicial.unidad),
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

  const puestos = [campos.tipo, campos.operacion, campos.zona, campos.min || campos.max, campos.total, campos.hectarea];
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
  const iniciales = { ...VACIOS, ...superficieInicial(campos?.tipo ?? "") };
  for (const [nombre, valor] of Object.entries(campos ?? {})) {
    if (valor !== iniciales[nombre as keyof Campos]) partes.set(nombre, valor);
  }
  if (mapa) partes.set("mapa", "1");
  if (cursor) partes.set("cursor", cursor);
  const texto = partes.toString();
  return `/${slug}${texto && `?${texto}`}`;
}

export function criterios({ campos: c }: Busqueda) {
  const unidad = c.unidad === "ha" ? "ha" : "m²";
  const medida = c.medida === "cubierta" ? " cubiertos" : c.medida === "terreno" ? " de terreno" : "";
  const min = c.min && `${c.contar === "mas" ? "Más de" : "Desde"} ${c.min}`;
  const max = c.max && `${min ? "hasta" : "Hasta"} ${c.max}`;
  const superficie = (min || max) && `${[min, max].filter(Boolean).join(" ")} ${unidad}${medida}`;
  const sinLimites = { min: "", max: "", contar: VACIOS.contar };
  const lista: [string, Partial<Campos>][] = [
    [c.zona, { zona: "" }],
    [c.operacion === "venta" ? "Venta" : c.operacion && "Alquiler", { operacion: "" }],
    [c.tipo && c.tipo.charAt(0).toUpperCase() + c.tipo.slice(1), {
      tipo: "", ...sinLimites, ...superficieInicial(""), hectarea: "",
    }],
    [superficie, sinLimites],
    [c.total && `Hasta ${c.moneda} ${c.total}`, { total: "" }],
    [c.hectarea && `Hasta ${c.moneda} ${c.hectarea}/ha`, { hectarea: "" }],
  ];
  return lista.filter(([texto]) => texto).map(([texto, quitar]) => ({ texto, campos: { ...c, ...quitar } }));
}

export const idDeOferta = (ruta: string) => `oferta-${ruta}`;

/** Reconstruye una dirección de catálogo local. Nunca usa una URL de retorno arbitraria. */
export function regreso(ruta: string, volver?: string | string[]) {
  const agencia = ruta.split("/")[1];
  const directo = { href: `/${agencia}`, texto: "Ver propiedades de la inmobiliaria" };
  const ancla = `#${idDeOferta(ruta)}`;
  if (volver === "/") return { href: "/" + ancla, texto: "Volver al inicio" };
  if (typeof volver !== "string") return directo;
  const [origen, consulta] = volver.split("?");
  if (origen !== "/propiedades" && origen !== directo.href) return directo;
  const busqueda = leerBusqueda(Object.fromEntries(new URLSearchParams(consulta)));
  return { href: direccion(origen.slice(1), busqueda) + ancla, texto: "Volver a la búsqueda" };
}
