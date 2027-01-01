/** Entre los datos de la API y los campos de la pantalla. Sirve en el servidor y en el navegador. */
import type { components } from "@inmorural/cliente";

import {
  leerImporte,
  leerSuperficie,
  mostrarImporte,
  mostrarSuperficie,
  sugerencia,
  mostrarTotalPorHectarea,
} from "./lectura";

type Esquemas = components["schemas"];
export type Oferta = Esquemas["Oferta"];
/** Solo lo que usa la pantalla; la ubicación se pide aparte. */
export type Revision = Pick<Esquemas["Revision"], "id" | "estado" | "contenido" | "autorizacion" | "version_oferta">;
export type Edicion = Esquemas["Edicion"];
export type Tipo = Esquemas["Tipo"];
export type Operacion = Esquemas["Operacion"];
type PrecioBorrador = Esquemas["PrecioBorrador"];
type Moneda = Esquemas["Moneda"];

export const TIPOS: Record<Tipo, string> = {
  campo: "Campo",
  lote: "Lote",
  loteo: "Loteo",
  casa: "Casa",
  departamento: "Departamento",
  local: "Local",
};
/** El loteo no abre oferta: el formulario no lo ofrece. */
export const TIPOS_DEL_FORMULARIO = ["campo", "lote", "casa", "departamento", "local"] as const;
export const OPERACIONES: Record<Operacion, string> = { venta: "Venta", alquiler: "Alquiler" };

/** Los lotes se cargan y se muestran en metros cuadrados; lo demás, en hectáreas. */
export const unidadDe = (tipo: Tipo | undefined): "ha" | "m2" => (tipo === "lote" ? "m2" : "ha");
export const SIMBOLO = { ha: "ha", m2: "m²" } as const;
export function superficieDe(tipo: Tipo | undefined, area: string | undefined): string | undefined {
  const unidad = unidadDe(tipo);
  return area && `${mostrarSuperficie(area, unidad)} ${SIMBOLO[unidad]}`;
}

/** Qué lote es y cuánto se ofrece, para confirmar la fracción. */
export const loteDe = ({ resumen }: Oferta, contenido: Edicion | undefined) => ({
  loteo: resumen?.loteo,
  numero: resumen?.numero_lote,
  ofrecida: contenido?.ofrecida_m2,
});

const REFERENCIA = /^[a-z0-9]+(-[a-z0-9]+)*$/;
export const esReferencia = (texto: string): boolean => texto.length <= 40 && REFERENCIA.test(texto);

/** Lo que la persona escribe, tal cual. */
export type Campos = {
  referencia: string;
  tipo: Tipo;
  /** El loteo elegido en el alta: vacío si es un lote suelto o `LOTEO_NUEVO`. Después no se cambia. */
  loteo: string;
  loteo_nombre: string;
  numero_lote: string;
  operacion: Operacion;
  nombre: string;
  paraje: string;
  ofrecida: string;
  cubierta: string;
  terreno: string;
  uso_actual: string;
  acceso: string;
  agua: string;
  mejoras: string;
  descripcion: string;
  modo: "pendiente" | "consultar" | "informado";
  moneda: Moneda;
  importe: string;
  base: "total" | "ha";
  financiacion: string;
};

export const LOTEO_NUEVO = "nuevo";
export type Loteo = { id: string; nombre: string };

export const CAMPOS_VACIOS: Campos = {
  referencia: "",
  tipo: "campo",
  loteo: "",
  loteo_nombre: "",
  numero_lote: "",
  operacion: "venta",
  nombre: "",
  paraje: "",
  ofrecida: "",
  cubierta: "",
  terreno: "",
  uso_actual: "",
  acceso: "",
  agua: "",
  mejoras: "",
  descripcion: "",
  modo: "pendiente",
  moneda: "USD",
  importe: "",
  base: "total",
  financiacion: "",
};

/** Lo que la pantalla no muestra y al guardar hay que conservar. */
export type Extras = Pick<Edicion, "destacados" | "pendientes" | "ofrecida_m2" | "terreno_m2" | "cubierta_m2">;

export function extrasDe(contenido: Edicion | undefined): Extras {
  const { destacados, pendientes = [], ofrecida_m2, terreno_m2, cubierta_m2 } = contenido ?? {};
  return {
    pendientes,
    ...(destacados && { destacados }),
    ...(ofrecida_m2 && { ofrecida_m2 }),
    ...(terreno_m2 && { terreno_m2 }),
    ...(cubierta_m2 && { cubierta_m2 }),
  };
}

export function camposDe(oferta: Oferta, tipo: Tipo, contenido: Edicion | undefined): Campos {
  const precio = contenido?.precio;
  const monto = precio?.modo === "informado" ? precio : undefined;
  // Una casa con precio por hectárea (cargada por fuera) no se convierte sola en total.
  const porHaEnCasa = tipo === "casa" && monto?.base === "ha";
  const superficie = (area: string | undefined, unidad: "ha" | "m2") =>
    area ? mostrarSuperficie(area, unidad) : "";
  return {
    referencia: oferta.referencia.toUpperCase(),
    tipo,
    loteo: "",
    loteo_nombre: oferta.resumen?.loteo ?? "",
    numero_lote: oferta.resumen?.numero_lote ?? "",
    operacion: oferta.operacion,
    nombre: contenido?.titulo ?? "",
    paraje: contenido?.zona ?? "",
    ofrecida: superficie(contenido?.ofrecida_m2, unidadDe(tipo)),
    cubierta: superficie(contenido?.cubierta_m2, "m2"),
    terreno: superficie(contenido?.terreno_m2, "m2"),
    uso_actual: contenido?.uso_actual ?? "",
    acceso: contenido?.acceso ?? "",
    agua: contenido?.agua ?? "",
    mejoras: contenido?.mejoras ?? "",
    descripcion: contenido?.descripcion ?? "",
    modo: precio?.modo ?? "pendiente",
    moneda: monto?.moneda ?? "USD",
    importe: monto && !porHaEnCasa ? mostrarImporte(monto.importe) : "",
    base: tipo === "casa" ? "total" : (monto?.base ?? "total"),
    financiacion: contenido?.financiacion ?? "",
  };
}

export type Errores = Partial<
  Record<"referencia" | "loteo" | "loteo_nombre" | "numero_lote" | "importe" | "ofrecida" | "cubierta" | "terreno", string>
>;

export function armarEdicion(campos: Campos, extras: Extras): { edicion: Edicion } | { errores: Errores } {
  const errores: Errores = {};
  const casa = campos.tipo === "casa";
  if (!esReferencia(campos.referencia.trim().toLowerCase())) {
    errores.referencia = "Usá letras, números y guiones, hasta 40. Por ejemplo, LA-014.";
  }

  if (campos.tipo === "lote" && campos.loteo) {
    if (campos.loteo === LOTEO_NUEVO && !campos.loteo_nombre.trim()) errores.loteo_nombre = "Escribí el nombre del loteo.";
    if (!campos.numero_lote.trim()) errores.numero_lote = "Escribí el número de lote.";
  }

  const area = (campo: "ofrecida" | "cubierta" | "terreno", unidad: "ha" | "m2"): string | undefined => {
    const texto = campos[campo].trim();
    if (!texto) return undefined;
    const valor = leerSuperficie(texto, unidad);
    if (valor === null) errores[campo] = `No se entiende «${texto}». Escribilo como 1.250 o 36,1.`;
    return valor ?? undefined;
  };
  // Lo que no se ve en el formulario de este tipo se conserva como estaba.
  const ofrecida = casa ? extras.ofrecida_m2 : area("ofrecida", unidadDe(campos.tipo));
  const cubierta = casa ? area("cubierta", "m2") : extras.cubierta_m2;
  const terreno = casa ? area("terreno", "m2") : extras.terreno_m2;

  let precio: PrecioBorrador = { modo: campos.modo === "consultar" ? "consultar" : "pendiente" };
  if (campos.modo === "informado") {
    const texto = campos.importe.trim();
    const importe = leerImporte(texto);
    if (importe === null) {
      errores.importe = texto
        ? `No se entiende «${texto}». Escribilo como ${sugerencia(texto)}.`
        : "Escribí el importe.";
    } else {
      precio = { modo: "informado", importe, moneda: campos.moneda, base: casa ? "total" : campos.base };
    }
  }
  if (Object.keys(errores).length > 0) return { errores };

  const texto = <C extends string>(clave: C, valor: string): Partial<Record<C, string>> => {
    const limpio = valor.trim();
    return (limpio ? { [clave]: limpio } : {}) as Partial<Record<C, string>>;
  };
  return {
    edicion: {
      ...texto("titulo", campos.nombre),
      ...texto("zona", campos.paraje),
      ...texto("descripcion", campos.descripcion),
      ...texto("uso_actual", campos.uso_actual),
      ...texto("acceso", campos.acceso),
      ...texto("agua", campos.agua),
      ...texto("mejoras", campos.mejoras),
      ...texto("financiacion", campos.financiacion),
      precio,
      ...(ofrecida && { ofrecida_m2: ofrecida }),
      ...(terreno && { terreno_m2: terreno }),
      ...(cubierta && { cubierta_m2: cubierta }),
      ...(extras.destacados && { destacados: extras.destacados }),
      pendientes: extras.pendientes,
    },
  };
}

export type Estado = "disponible" | "reservada" | "vendida" | "oculta" | "en_revision" | "borrador";

export function estadoDe(
  oferta: Oferta,
  revision: string | undefined = oferta.resumen?.estado,
): { grupo: Estado; texto: string; tono: "ok" | "res" | "ven" | "rev" | "off" } {
  if (oferta.disponibilidad === "vendida") return { grupo: "vendida", texto: "Vendida", tono: "ven" };
  if (oferta.disponibilidad === "alquilada") return { grupo: "vendida", texto: "Alquilada", tono: "ven" };
  if (oferta.disponibilidad === "reservada") return { grupo: "reservada", texto: "Reservada", tono: "res" };
  if (revision === "en_revision") return { grupo: "en_revision", texto: "En revisión", tono: "rev" };
  if (revision === "rechazada" && oferta.visibilidad === "borrador") {
    return { grupo: "borrador", texto: "Devuelta", tono: "rev" };
  }
  if (oferta.visibilidad === "publicada") return { grupo: "disponible", texto: "Disponible", tono: "ok" };
  if (oferta.visibilidad === "oculta") return { grupo: "oculta", texto: "Oculta", tono: "off" };
  if (oferta.visibilidad === "retirada") return { grupo: "oculta", texto: "Retirada", tono: "off" };
  return { grupo: "borrador", texto: "Borrador", tono: "off" };
}

/** «USD 8.000 por ha», «A consultar» o «Sin precio». */
export function precioCorto(precio: PrecioBorrador | undefined): string {
  if (precio?.modo === "consultar") return "A consultar";
  if (precio?.modo !== "informado") return "Sin precio";
  return `${precio.moneda} ${mostrarImporte(precio.importe)}${precio.base === "ha" ? " por ha" : ""}`;
}

export type Fila = {
  referencia: string;
  nombre: string;
  paraje: string;
  pendientesDeCarga?: string[];
  portada?: string;
  /** «Loteo Los Sauces, lote 7», si es parte de uno. */
  loteo?: string;
  tipo: Tipo | undefined;
  superficie: string;
  precio: string;
  estado: ReturnType<typeof estadoDe>;
};

export const dichoDelLoteo = ({ resumen }: Oferta): string | undefined =>
  resumen?.loteo && resumen.numero_lote ? `Loteo ${resumen.loteo}, lote ${resumen.numero_lote}` : undefined;

export function filaDe(oferta: Oferta): Fila {
  const r = oferta.resumen;
  const casa = r?.tipo === "casa";
  const area = casa ? r.cubierta_m2 : r?.ofrecida_m2;
  const precio = r?.precio;
  const loteo = dichoDelLoteo(oferta);
  const estado = estadoDe(oferta);
  const pendientesDeCarga: string[] = [];
  if (estado.grupo === "borrador" && r && (r.tipo === "campo" || r.tipo === "lote" || casa)) {
    if (!r.titulo) pendientesDeCarga.push("Nombre");
    if (!r.zona) pendientesDeCarga.push("Paraje");
    if (!area) pendientesDeCarga.push(casa ? "Superficie cubierta" : "Superficie");
    if (!precio || precio.modo === "pendiente") pendientesDeCarga.push("Precio");
  }
  return {
    ...(pendientesDeCarga.length && { pendientesDeCarga }),
    ...(r?.portada_id && { portada: r.portada_id }),
    ...(loteo && { loteo }),
    referencia: oferta.referencia,
    nombre: r?.titulo ?? (r?.tipo && estado.grupo === "borrador"
      ? TIPOS[r.tipo] + " en " + oferta.operacion
      : "Sin nombre"),
    paraje: r?.zona ?? "",
    tipo: r?.tipo,
    superficie: !area
      ? "Sin superficie"
      : casa
        ? `${mostrarSuperficie(area, "m2")} m² cubiertos`
        : (superficieDe(r?.tipo, area) ?? ""),
    precio:
      precio?.modo === "informado" && precio.base === "ha" && r?.ofrecida_m2
        ? mostrarTotalPorHectarea(precio.moneda, precio.importe, r.ofrecida_m2) ?? precioCorto(precio)
        : precioCorto(precio),
    estado,
  };
}

/** Pares de la ficha, en el orden de la maqueta. */
export function datosDe(oferta: Oferta, tipo: Tipo, contenido: Edicion | undefined): [string, string][] {
  const precio = contenido?.precio;
  const area = contenido?.ofrecida_m2;
  const metros = (valor: string | undefined) => (valor ? `${mostrarSuperficie(valor, "m2")} m²` : "No informada");
  const precios: [string, string][] = [];
  if (precio?.modo === "informado" && precio.base === "ha") {
    precios.push(["Precio por hectárea", `${precio.moneda} ${mostrarImporte(precio.importe)}`]);
    const total = area ? mostrarTotalPorHectarea(precio.moneda, precio.importe, area) : "Pendiente";
    if (total !== null) precios.push(["Precio total", total]);
  } else {
    precios.push([precio?.modo === "informado" ? "Precio total" : "Precio", precioCorto(precio)]);
  }
  return [
    ["Operación", OPERACIONES[oferta.operacion]],
    ["Tipo", TIPOS[tipo]],
    ...(oferta.resumen?.loteo && oferta.resumen.numero_lote
      ? ([
          ["Loteo", oferta.resumen.loteo],
          ["Número de lote", oferta.resumen.numero_lote],
        ] satisfies [string, string][])
      : []),
    ...(tipo === "casa"
      ? ([
          ["Superficie cubierta", metros(contenido?.cubierta_m2)],
          ["Superficie del terreno", metros(contenido?.terreno_m2)],
        ] satisfies [string, string][])
      : ([["Superficie", superficieDe(tipo, area) ?? "No informada"]] satisfies [string, string][])),
    ...precios,
    ["Financiación", contenido?.financiacion ?? "No informada"],
    ["Uso actual", contenido?.uso_actual ?? "No informado"],
    ["Acceso", contenido?.acceso ?? "No informado"],
    ["Agua", contenido?.agua ?? "No informada"],
    ["Mejoras", contenido?.mejoras ?? "No informadas"],
  ];
}

const COMPARABLES = [
  ["nombre", "Nombre"],
  ["paraje", "Paraje"],
  ["ofrecida", "Superficie ofrecida"],
  ["cubierta", "Superficie cubierta (m²)"],
  ["terreno", "Superficie del terreno (m²)"],
  ["uso_actual", "Uso actual"],
  ["acceso", "Acceso"],
  ["agua", "Agua"],
  ["mejoras", "Mejoras"],
  ["descripcion", "Descripción pública"],
  ["financiacion", "Financiación"],
] as const;

function importeDe(campos: Campos): string {
  if (campos.modo === "consultar") return "A consultar";
  if (campos.modo === "pendiente" || !campos.importe.trim()) return "Sin precio";
  const leido = leerImporte(campos.importe);
  const importe = leido ? mostrarImporte(leido) : campos.importe;
  return `${campos.moneda} ${importe}${campos.base === "ha" && campos.tipo !== "casa" ? " por ha" : ""}`;
}

/** «36,10» y «36,1» son la misma superficie: se compara el valor, no lo tipeado. */
const unidadDelCampo = (campos: Campos, clave: keyof Campos): "ha" | "m2" | undefined =>
  clave === "ofrecida" ? unidadDe(campos.tipo) : clave === "cubierta" || clave === "terreno" ? "m2" : undefined;

function valorDe(campos: Campos, clave: (typeof COMPARABLES)[number][0]): string {
  const texto = campos[clave].trim();
  const unidad = unidadDelCampo(campos, clave);
  return (unidad && leerSuperficie(texto, unidad)) || texto;
}

/** Filas de la comparación cuando otra persona guardó primero. */
export function diferencias(guardado: Campos, mio: Campos): { campo: string; guardado: string; mio: string }[] {
  const importe = { campo: "Importe", guardado: importeDe(guardado), mio: importeDe(mio) };
  const resto = COMPARABLES.filter(([clave]) => valorDe(guardado, clave) !== valorDe(mio, clave)).map(
    ([clave, campo]) => ({
      campo: clave === "ofrecida" ? `${campo} (${SIMBOLO[unidadDe(mio.tipo)]})` : campo,
      guardado: guardado[clave].trim() || "Sin dato",
      mio: mio[clave].trim() || "Sin dato",
    }),
  );
  return importe.guardado === importe.mio ? resto : [importe, ...resto];
}

export const SIN_CONFIRMAR = "No pudimos confirmar el guardado. Reintentá: no se va a duplicar.";
