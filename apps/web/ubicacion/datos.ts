/** La ubicación de una revisión, entre lo que guarda la API y lo que ve la persona. Sirve en el servidor y en el navegador. */
import type { components } from "@inmorural/cliente";

import { contornoDe, dichoDelTrazo, mismoTrazo, type Parcela, type Trazo, trazoDe } from "./contorno";

export type Lugar = components["schemas"]["Lugar"];
export type Precision = Lugar["precision"];
/** Longitud y latitud, como en la API. */
export type Par = readonly [longitud: number, latitud: number];
export type Clave = "privado" | "publico" | "entrada";

export const CLAVES = ["privado", "publico", "entrada"] as const;
/** La letra los distingue sin depender del color. */
export const PUNTOS: Record<Clave, { nombre: string; letra: string; detalle: string; marcado: string }> = {
  privado: { nombre: "Punto privado", letra: "A", detalle: "Dónde está el campo. Solo lo ve el equipo", marcado: "Marcado" },
  publico: { nombre: "Zona para el público", letra: "B", detalle: "Lo único que ve el visitante", marcado: "Marcada" },
  entrada: { nombre: "Entrada", letra: "C", detalle: "Por dónde se entra. Solo la ve el equipo", marcado: "Marcada" },
};
export const DETALLE_DEL_LOTE = "Dónde está el lote. Solo lo ve el equipo";

/** Sin «exacta»: el permiso lo registra el equipo técnico y esta pantalla todavía no la ofrece (decisión 2 de C-13). */
export const PRECISIONES = { cercania: "Cercanía", paraje: "Paraje", zona: "Zona", partido: "Partido" } as const;
const PRECISION_DICHA: Record<Precision, string> = {
  cercania: "cercanía",
  paraje: "paraje",
  zona: "zona",
  partido: "partido",
  exacta: "ubicación exacta",
};
export const dicha = (precision: Precision): string => PRECISION_DICHA[precision];

/** Lo que la persona escribe o marca, tal cual. */
export type Escrito = { latitud: string; longitud: string };
export type Marcas = {
  precision: Precision;
  escrito: Record<Clave, Escrito>;
  /** La entrada. */
  confirmada: boolean;
  trazo: Trazo;
  /** Lo que se vende de un lote. */
  fraccion: boolean;
};

const NUMERO = /^[-−]?\d{1,3}([.,]\d+)?$/;

/** «-37,32» y «-37.32» son la misma coordenada. */
export function leerCoordenada(texto: string, maximo: 90 | 180): number | null {
  const limpio = texto.trim();
  if (!NUMERO.test(limpio)) return null;
  const valor = Number(limpio.replace("−", "-").replace(",", "."));
  return Math.abs(valor) <= maximo ? valor : null;
}

const mostrar = (valor: number): string => String(valor).replace(".", ",");
const SIN_MARCAR: Escrito = { latitud: "", longitud: "" };
export const escribir = ([longitud, latitud]: Par): Escrito => ({ latitud: mostrar(latitud), longitud: mostrar(longitud) });
/** Cinco decimales: cerca de un metro. */
export const redondear = ([longitud, latitud]: Par): Par => [Number(longitud.toFixed(5)), Number(latitud.toFixed(5))];

/** El punto, `undefined` si no está marcado o `null` si lo escrito no se entiende. */
export function puntoDe({ latitud, longitud }: Escrito): Par | undefined | null {
  if (!latitud.trim() && !longitud.trim()) return undefined;
  const y = leerCoordenada(latitud, 90);
  const x = leerCoordenada(longitud, 180);
  return x === null || y === null ? null : [x, y];
}

export type Leida = { lugar: Lugar; parcela?: Parcela | undefined; area?: string | undefined };

export function marcasDe(lugar: Lugar, parcela?: Parcela, area?: string): Marcas {
  const escrito = (punto: Lugar["entrada"]): Escrito => (punto ? escribir(punto.coordinates) : SIN_MARCAR);
  return {
    precision: lugar.precision,
    escrito: {
      privado: escrito(lugar.punto_privado),
      publico: escrito(lugar.punto_publico),
      entrada: escrito(lugar.entrada),
    },
    confirmada: lugar.confirmar_entrada,
    trazo: trazoDe(parcela, area),
    fraccion: parcela?.confirmar_fraccion ?? false,
  };
}
export const marcasLeidas = ({ lugar, parcela, area }: Leida): Marcas => marcasDe(lugar, parcela, area);

/** Lo que se manda a E03_03. Solo se llama con el contorno cerrado o sin contorno. */
export function parcelaDe({ trazo, fraccion }: Marcas): Parcela {
  const contorno = contornoDe(trazo);
  return { ...(contorno && { contorno, fuente: trazo.fuente }), confirmar_fraccion: fraccion };
}

export const mismaParcela = (una: Marcas, otra: Marcas): boolean =>
  una.fraccion === otra.fraccion && mismoTrazo(una.trazo, otra.trazo);

/** Lo que se manda, o qué puntos no se entienden. */
export function lugarDe(marcas: Marcas): { lugar: Lugar } | { errores: Clave[] } {
  const errores = CLAVES.filter((clave) => puntoDe(marcas.escrito[clave]) === null);
  if (errores.length > 0) return { errores };
  const punto = <C extends string>(nombre: C, clave: Clave): Partial<Record<C, Lugar["entrada"]>> => {
    const par = puntoDe(marcas.escrito[clave]);
    return (par ? { [nombre]: { type: "Point", coordinates: [par[0], par[1]] } } : {}) as Partial<Record<C, Lugar["entrada"]>>;
  };
  return {
    lugar: {
      precision: marcas.precision,
      ...punto("punto_privado", "privado"),
      ...punto("punto_publico", "publico"),
      ...punto("entrada", "entrada"),
      permitir_llegada: false,
      confirmar_entrada: marcas.confirmada && Boolean(puntoDe(marcas.escrito.entrada)),
    } as Lugar,
  };
}

/** Metros entre dos puntos cercanos sobre el elipsoide, como los mide la base. */
export function metros(uno: Par, otro: Par): number {
  const grado = Math.PI / 180;
  const latitud = ((uno[1] + otro[1]) / 2) * grado;
  const w = 1 - 0.00669437999014 * Math.sin(latitud) ** 2;
  const norte = ((otro[1] - uno[1]) * grado * 6378137 * (1 - 0.00669437999014)) / w ** 1.5;
  const este = ((otro[0] - uno[0]) * grado * 6378137 * Math.cos(latitud)) / Math.sqrt(w);
  return Math.hypot(norte, este);
}

/** La misma distancia que exige la API entre la zona pública y lo privado. */
export const METROS_MINIMOS = 1000;

export type Cercania = { de: "privado" | "entrada"; metros: number };

/** De qué punto está demasiado cerca la zona, si lo está. */
export function demasiadoCerca({ precision, escrito }: Marcas): Cercania | undefined {
  const zona = puntoDe(escrito.publico);
  if (!zona || precision === "exacta") return undefined;
  const cercanos = (["privado", "entrada"] as const).flatMap((de): Cercania[] => {
    const punto = puntoDe(escrito[de]);
    return punto ? [{ de, metros: metros(punto, zona) }] : [];
  });
  return cercanos.filter((c) => c.metros < METROS_MINIMOS).sort((a, b) => a.metros - b.metros)[0];
}

const METROS = new Intl.NumberFormat("es-AR", { maximumFractionDigits: 0, roundingMode: "floor" });
const KILOMETROS = new Intl.NumberFormat("es-AR", { maximumFractionDigits: 1 });
export const distancia = (m: number): string => (m < 1000 ? `${METROS.format(m)} m` : `${KILOMETROS.format(m / 1000)} km`);

/** Filas de la comparación cuando otra persona guardó primero. */
export function diferencias(guardado: Marcas, mio: Marcas): { campo: string; guardado: string; mio: string }[] {
  const filas = CLAVES.flatMap((clave) => {
    const { nombre, marcado } = PUNTOS[clave];
    const antes = puntoDe(guardado.escrito[clave]);
    const ahora = puntoDe(mio.escrito[clave]);
    const m = antes && ahora ? metros(antes, ahora) : undefined;
    if (m === 0 || (!antes && !ahora)) return [];
    const sin = clave === "privado" ? "tuyo" : "tuya";
    const otra = m === undefined ? marcado : `A ${distancia(m)} ${clave === "privado" ? "del" : "de la"} ${sin}`;
    return [{ campo: nombre, guardado: antes ? otra : "Sin marcar", mio: ahora ? marcado : "Sin marcar" }];
  });
  if (guardado.confirmada !== mio.confirmada) {
    const dicho = (si: boolean) => (si ? "Confirmada" : "Sin confirmar");
    filas.push({ campo: "Confirmación de la entrada", guardado: dicho(guardado.confirmada), mio: dicho(mio.confirmada) });
  }
  if (guardado.precision !== mio.precision) {
    const dicho = (p: Precision) => (p === "exacta" ? "Exacta" : PRECISIONES[p]);
    filas.push({ campo: "Cómo se describe la zona", guardado: dicho(guardado.precision), mio: dicho(mio.precision) });
  }
  if (!mismoTrazo(guardado.trazo, mio.trazo)) {
    const [antes, ahora] = [dichoDelTrazo(guardado.trazo), dichoDelTrazo(mio.trazo)];
    // Dos dibujos que miden lo mismo pueden estar en otro lugar.
    filas.push({ campo: "Contorno", guardado: antes === ahora ? "Otro dibujo de la misma medida" : antes, mio: ahora });
  }
  if (guardado.fraccion !== mio.fraccion) {
    const dicho = (si: boolean) => (si ? "Confirmada" : "Sin confirmar");
    filas.push({ campo: "Fracción que se vende", guardado: dicho(guardado.fraccion), mio: dicho(mio.fraccion) });
  }
  return filas;
}

/** El resultado de guardar. */
export type Resultado =
  | ({ tipo: "guardada"; version: number } & Leida)
  | ({ tipo: "conflicto"; version: number } & Leida)
  /** Con `avance`, los puntos quedaron guardados y el contorno o la confirmación no. */
  | { tipo: "error"; mensaje: string; repetible?: true; avance?: { version: number } & Leida };

export const SIN_CONFIRMAR: Resultado = {
  tipo: "error",
  mensaje: "No pudimos confirmar el guardado. Reintentá: no se va a repetir.",
  repetible: true,
};

const MOTIVOS_422: Record<string, string> = {
  zona_cercana: "La zona está a menos de 1 km del punto privado o de la entrada. Marcala más lejos.",
  entrada_respaldada: "El propietario ya dio permiso para esa entrada: no se puede mover en este borrador.",
  permiso_precision: "Falta el permiso del propietario para la ubicación exacta.",
  revision_no_editable: "Esta versión ya se envió o se cerró. Volvé a cargar la página.",
  contorno_invalido: "El contorno se cruza o es demasiado chico. Corregilo o borralo.",
  contorno_extenso: "El contorno es demasiado grande. Revisalo.",
  fraccion_solo_lote: "Solo se confirma la fracción de un lote.",
  lugar_previo: "Primero guardá la ubicación.",
  oferta_cerrada: "La propiedad está vendida, alquilada o retirada: ya no se cambia.",
};

/** Lo que se le dice a la persona cuando la API no guardó. Nunca repite coordenadas. */
export function errorDe(estado: number, campos: readonly string[] = []): Resultado {
  const mensaje = (texto: string): Resultado => ({ tipo: "error", mensaje: texto });
  if (estado === 400) return mensaje("Hay una coordenada que no es válida. Revisala.");
  if (estado === 401) {
    return { tipo: "error", mensaje: "Tu sesión venció. Volvé a ingresar en otra pestaña y reintentá.", repetible: true };
  }
  if (estado === 403) return mensaje("Tu perfil no puede guardar este cambio.");
  if (estado === 404) return mensaje("No tenés acceso a esta propiedad.");
  if (estado === 422) {
    return mensaje(campos.map((c) => MOTIVOS_422[c]).find(Boolean) ?? "La propiedad no admite este cambio.");
  }
  if (estado === 429) {
    return { tipo: "error", mensaje: "Demasiados pedidos seguidos. Probá en un momento.", repetible: true };
  }
  return SIN_CONFIRMAR;
}
