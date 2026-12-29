/** Cómo se muestra una ficha pública. Sin red: se prueba sola. */
import { OPERACIONES, TIPOS } from "../cartera/ficha";
import { mostrarImporte, mostrarSuperficie } from "../cartera/lectura";
import type { Ficha } from "./api";

export type Vista = {
  precio: string;
  /** «USD 7.800 por hectárea», si el precio es por hectárea. */
  porHectarea: string | undefined;
  superficie: string;
};

/** La superficie que importa según el tipo: cubierta en una casa, ofrecida en lo demás. */
export function superficieDe(ficha: Pick<Ficha, "tipo" | "ofrecida_m2" | "cubierta_m2">): string {
  if (ficha.tipo === "casa") {
    return ficha.cubierta_m2 ? `${mostrarSuperficie(ficha.cubierta_m2, "m2")} m² cubiertos` : "No informada";
  }
  if (!ficha.ofrecida_m2) return "No informada";
  return ficha.tipo === "campo"
    ? `${mostrarSuperficie(ficha.ofrecida_m2, "ha")} ha`
    : `${mostrarSuperficie(ficha.ofrecida_m2, "m2")} m²`;
}

export function vistaDe(ficha: Ficha): Vista {
  const superficie = superficieDe(ficha);
  const { precio } = ficha;
  if (precio.modo !== "informado") return { precio: "A consultar", porHectarea: undefined, superficie };
  if (precio.base === "total") {
    return { precio: `${precio.moneda} ${mostrarImporte(precio.importe)}`, porHectarea: undefined, superficie };
  }
  return {
    // El total lo calcula la API; si no viene, se muestra solo el precio por hectárea.
    precio: ficha.total ? `${precio.moneda} ${mostrarImporte(ficha.total)}` : "A consultar",
    porHectarea: `${precio.moneda} ${mostrarImporte(precio.importe)} por hectárea`,
    superficie,
  };
}

/** «-31.95210, -63.68420»: latitud y longitud, a un metro. Con punto, que es como las leen los mapas. */
export const coordenadasDe = ([longitud, latitud]: readonly [number, number]): string =>
  `${latitud.toFixed(5)}, ${longitud.toFixed(5)}`;

/** Solo lo que se informó: lo que falta no ocupa lugar. */
export function caracteristicasDe(ficha: Ficha): [string, string][] {
  const metros = (area: string | undefined) => area && `${mostrarSuperficie(area, "m2")} m²`;
  const casa = ficha.tipo === "casa";
  const todas: [string, string | undefined][] = [
    ["Superficie", casa || !ficha.ofrecida_m2 ? undefined : superficieDe(ficha)],
    ["Superficie cubierta", metros(ficha.cubierta_m2)],
    ["Terreno", metros(ficha.terreno_m2)],
    ["Operación", OPERACIONES[ficha.operacion]],
    ["Tipo", TIPOS[ficha.tipo]],
    ["Uso actual", ficha.uso_actual],
    ["Acceso", ficha.acceso],
    ["Agua", ficha.agua],
    ["Mejoras", ficha.mejoras],
    ["Financiación", ficha.financiacion],
  ];
  return todas.filter((par): par is [string, string] => Boolean(par[1]));
}

export const AVISO_RETIRADA = "Esta propiedad ya no está publicada";
