/** Qué se muestra en el catálogo. Sin red: se prueba solo. */
import { OPERACIONES, TIPOS } from "../cartera/ficha";
import { vistaDe } from "../publico/datos";
import type { Pagina } from "./api";

export type Tarjeta = {
  referencia: string;
  href: string;
  clase: string;
  titulo: string;
  zona: string;
  superficie: string;
  precio: string;
  /** La primera foto de la ficha, si tiene. */
  portada: string | undefined;
  porHectarea: string | undefined;
  /** Longitud y latitud de la zona pública. Sin ella, está solo en la lista. */
  punto: [number, number] | undefined;
  /** Solo en la lista de todas, donde hay que decir de quién es. */
  inmobiliaria?: string;
};

/** Sin `slug`, la lista de todas: cada una dice de qué inmobiliaria es. */
export function tarjetasDe(slug: string | undefined, pagina: Pagina): Tarjeta[] {
  return pagina.items.map((ficha) => {
    const [longitud, latitud] = ficha.ubicacion?.punto?.coordinates ?? [];
    return {
      referencia: ficha.referencia,
      // La dirección pública de la ficha trae la agencia: la referencia se repite entre ellas.
      href: slug === undefined ? new URL(ficha.url).pathname : `/${slug}/${ficha.referencia}`,
      ...(slug === undefined && { inmobiliaria: ficha.agencia }),
      clase: `${TIPOS[ficha.tipo]} · ${OPERACIONES[ficha.operacion]}`,
      titulo: ficha.titulo,
      zona: ficha.zona,
      portada: ficha.imagenes[0],
      ...vistaDe(ficha),
      punto: longitud === undefined || latitud === undefined ? undefined : [longitud, latitud],
    };
  });
}

const propiedades = (n: number): string => `${n} ${n === 1 ? "propiedad" : "propiedades"}`;

/** La API no informa el total: con más de una página se cuenta solo la que se ve. */
export const cuenta = (n: number, hayOtras: boolean): string =>
  hayOtras ? `Página con ${propiedades(n)}` : propiedades(n);

export function notaDelMapa(sinZona: number): string {
  const nota = "Las zonas son aproximadas: no marcan la entrada ni el lugar exacto.";
  if (sinZona === 0) return nota;
  return `${nota} ${propiedades(sinZona)} ${
    sinZona === 1 ? "no tiene zona marcada y está solo en la lista." : "no tienen zona marcada y están solo en la lista."
  }`;
}

/** «Los Algarrobos» → «LA». */
export const iniciales = (nombre: string): string =>
  nombre
    .split(/\s+/)
    .slice(0, 2)
    .map((palabra) => [...palabra][0] ?? "")
    .join("")
    .toLocaleUpperCase("es");
