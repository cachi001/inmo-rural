/** Si una propiedad se ve en el sitio, qué puede hacer cada perfil y qué se le dice. Sirve en el servidor y en el navegador. */
import type { components } from "@inmorural/cliente";

import type { Oferta } from "../cartera/ficha";
import type { Fallo, Respuesta } from "../disponibilidad/datos";
import type { Acceso } from "../ingreso/consultarSesion";
import { type Evento, queCompletar, respuestaDe as respuestaComun } from "../revision/datos";
import type { Precision } from "../ubicacion/datos";

export type Accion = components["schemas"]["CambioVisibilidad"]["accion"];
type Perfil = Acceso["perfil"];
type Estado = Pick<Oferta, "visibilidad" | "disponibilidad" | "revision_publica_id">;

/** Lo que `Oferta` no informa y cambia lo que ve el público. */
export type Situacion = {
  /** La precisión de lo publicado, si se marcó una zona o es exacta. */
  precision?: Precision;
  /** Solo de una exacta: si su permiso sigue vigente. `undefined` es que no se pudo comprobar. */
  permiso?: "vigente" | "vencido" | undefined;
  /** Está protegida: `lista` cuando ya se aprobó otra ubicación y falta mostrarla. */
  barrera?: "protegida" | "lista";
};

/** Se protegió y todavía no se mostró. Aprobar otra ubicación la deja lista, pero no la muestra. */
export function barreraDe(
  oferta: Estado,
  eventos: readonly Evento[],
  precision: Precision | undefined,
): Situacion["barrera"] {
  if (oferta.visibilidad !== "oculta") return undefined;
  // El historial viene de lo más nuevo a lo más viejo.
  const ultimo = eventos.find((e) => e.accion === "proteger_ubicacion" || e.accion === "mostrar");
  if (ultimo?.accion !== "proteger_ubicacion") return undefined;
  return ultimo.revision_id === oferta.revision_publica_id || precision === "exacta" ? "protegida" : "lista";
}

const cerrada = ({ disponibilidad }: Estado) => disponibilidad === "vendida" || disponibilidad === "alquilada";
const vencida = ({ precision, permiso }: Situacion) => precision === "exacta" && permiso === "vencido";
const sinComprobar = ({ precision, permiso }: Situacion) => precision === "exacta" && permiso === undefined;

/** Figura publicada, pero su enlace no abre porque venció el permiso de la exacta. */
export const noSeVe = (oferta: Estado, situacion: Situacion): boolean =>
  oferta.visibilidad === "publicada" && vencida(situacion);

/** Antes de reservar o vender hay que saber que se está ofreciendo. */
export const seOfrece = (oferta: Estado, situacion: Situacion): boolean =>
  oferta.disponibilidad !== "disponible" ||
  oferta.visibilidad !== "publicada" ||
  !(vencida(situacion) || sinComprobar(situacion));

export type Opcion = { accion: Accion; texto: string; detalle: string; peligro?: true; apagada?: true };

/** Qué se ofrece en «Acciones». La API lo vuelve a comprobar. */
export function opcionesDe(
  perfil: Perfil,
  oferta: Estado,
  situacion: Situacion,
  /** La revisión en curso o la última, si la hay. */
  revision: string | undefined,
): Opcion[] {
  const { visibilidad, disponibilidad } = oferta;
  if (perfil !== "encargado" || visibilidad === "retirada") return [];
  if (visibilidad === "borrador") {
    if (!revision) return [];
    const base = { accion: "retirar", texto: "Descartar", peligro: true } as const;
    return revision === "en_revision"
      ? [{ ...base, detalle: "Primero devolvé la revisión", apagada: true }]
      : [{ ...base, detalle: "Para siempre. Nunca se publicó" }];
  }
  const lista: Opcion[] = [];
  const terminada = cerrada(oferta);
  if (visibilidad === "publicada") {
    lista.push({
      accion: "ocultar",
      texto: "Ocultar",
      detalle: terminada
        ? `El enlace deja de decir que se ${disponibilidad === "vendida" ? "vendió" : "alquiló"}`
        : "Deja de verse en el sitio. Se puede volver a mostrar",
    });
  } else if (!terminada) {
    const mostrar = { accion: "mostrar", texto: "Mostrar de nuevo" } as const;
    const bloqueada = situacion.barrera === "protegida" || vencida(situacion);
    lista.push(
      bloqueada
        ? { ...mostrar, detalle: "Falta aprobar otra ubicación", apagada: true }
        : { ...mostrar, detalle: "Vuelve a verse en el sitio" },
    );
  }
  if (!terminada && situacion.barrera !== "protegida") {
    lista.push({
      accion: "proteger_ubicacion",
      texto: "Proteger la ubicación",
      detalle: "La oculta hasta aprobar otra ubicación",
    });
  }
  const retirar = { accion: "retirar", texto: "Retirar", peligro: true } as const;
  lista.push(
    disponibilidad === "reservada"
      ? { ...retirar, detalle: "Primero liberá la reserva", apagada: true }
      : { ...retirar, detalle: "Para siempre. No se puede deshacer" },
  );
  return lista;
}

/** Lo que se lee en el cuadro «Publicación». */
export function enElSitio(oferta: Estado, situacion: Situacion): string {
  if (oferta.visibilidad === "retirada") return "Retirada";
  if (oferta.visibilidad === "borrador") return "Todavía no";
  if (oferta.visibilidad === "oculta" || vencida(situacion)) return "No se ve";
  if (sinComprobar(situacion)) return "Sin comprobar";
  const DICE: Partial<Record<Oferta["disponibilidad"], string>> = {
    reservada: "Dice «Reservada»",
    vendida: "Dice «Vendida»",
    alquilada: "Dice «Alquilada»",
  };
  return DICE[oferta.disponibilidad] ?? "Se ve";
}

const APROXIMADA: Record<Exclude<Precision, "exacta">, string> = {
  cercania: "cercanía",
  paraje: "paraje",
  zona: "zona",
  partido: "partido",
};

export function ubicacionDicha({ precision, permiso, barrera }: Situacion): string | undefined {
  if (barrera === "protegida") return "Protegida";
  if (!precision) return undefined;
  if (precision !== "exacta") return `Aproximada: ${APROXIMADA[precision]}`;
  return permiso === "vencido" ? "Exacta, permiso vencido" : "Exacta";
}

export type Aviso = { titulo: string; texto: string; bien?: true };

/** Lo que hay que saber antes de ofrecerla o de seguir. Nada, si se ve y se puede ofrecer. */
export function avisoDe(
  perfil: Perfil,
  oferta: Estado & Pick<Oferta, "referencia">,
  situacion: Situacion,
): Aviso | undefined {
  const encargado = perfil === "encargado";
  const reservada = oferta.disponibilidad === "reservada";
  const oculta = oferta.visibilidad === "oculta";
  if (oferta.visibilidad === "retirada") {
    if (!oferta.revision_publica_id) {
      return {
        titulo: "Se descartó",
        texto: `Nunca se publicó. La referencia ${oferta.referencia.toUpperCase()} no se puede volver a usar.`,
      };
    }
    return encargado
      ? {
          titulo: "Está retirada",
          texto: "No vuelve al sitio. Si se vende otra vez, usá «Volver a ofrecer» con otra referencia.",
        }
      : { titulo: "No la ofrezcas: está retirada", texto: "No vuelve al sitio." };
  }
  if (cerrada(oferta)) {
    if (!oculta || !encargado) return undefined;
    const vendio = oferta.disponibilidad === "vendida" ? "vendió" : "alquiló";
    return {
      titulo: "También está oculta",
      texto: `El enlace no abre. Como ya se ${vendio}, no se puede volver a mostrar.`,
    };
  }
  // Si está reservada, a los demás ya se les dice que no la ofrezcan.
  if (!encargado && reservada) return undefined;
  if (!encargado && oculta) {
    return {
      titulo: "No la ofrezcas: está oculta",
      texto: "No se ve en el sitio. Solo el encargado puede volver a mostrarla.",
    };
  }
  if (situacion.barrera === "lista") {
    return {
      titulo: "Ya la podés mostrar",
      texto: "Se aprobó con una ubicación aproximada. Sigue oculta y protegida hasta que la muestres.",
      bien: true,
    };
  }
  if (situacion.barrera === "protegida") {
    return {
      titulo: "La ubicación está protegida",
      texto:
        "No se ve en el sitio. Para volver a mostrarla: editala, poné una ubicación aproximada, aprobala y después elegí «Mostrar de nuevo».",
    };
  }
  if (vencida(situacion)) {
    return encargado
      ? {
          titulo: "Venció el permiso de la ubicación exacta",
          texto:
            "No se ve en el sitio ni se puede preparar una respuesta. Editala con una ubicación aproximada, aprobala y mostrala.",
        }
      : {
          titulo: "No la ofrezcas: no se ve en el sitio",
          texto: "Venció el permiso de la ubicación exacta. Avisale al encargado.",
        };
  }
  if (oculta && reservada) {
    return {
      titulo: "También está oculta",
      texto: "No se ve en el sitio. La reserva sigue y no la vuelve a mostrar.",
    };
  }
  if (oculta) {
    return {
      titulo: "No se ve en el sitio",
      texto: "El enlace no abre y no se puede preparar una respuesta. Todavía la podés editar.",
    };
  }
  if (oferta.visibilidad === "publicada" && !reservada && sinComprobar(situacion)) {
    return {
      titulo: "No pudimos comprobar si se ve en el sitio",
      texto: "Antes de ofrecerla, probá de nuevo en unos minutos.",
    };
  }
  return undefined;
}

const NO_ADMITE = "La propiedad ya no admite este cambio. Volvé a cargar la página.";
const FALTA = "No se puede mostrar todavía.";
const OTRA_UBICACION = "Editala, poné una ubicación aproximada y volvé a aprobarla. Sigue oculta.";
const POR_CODIGO: Record<string, { titulo?: string; mensaje: string }> = {
  reserva_activa: { mensaje: "Está reservada. Para retirarla, primero liberá la reserva." },
  revision_en_decision: { mensaje: "Está enviada a revisión. Primero devolvela." },
  sin_respaldo: { mensaje: "Todavía no tiene datos guardados: no hay nada que descartar." },
  permiso_difusion: {
    titulo: FALTA,
    mensaje: "Falta el permiso del propietario para publicar. Editala, cargalo y volvé a aprobarla. Sigue oculta.",
  },
  ubicacion_protegida: { titulo: FALTA, mensaje: `La ubicación está protegida. ${OTRA_UBICACION}` },
  permiso_precision: { titulo: FALTA, mensaje: `Venció el permiso de la ubicación exacta. ${OTRA_UBICACION}` },
};

/** El mensaje para la persona según lo que respondió la API. */
export function respuestaDe(accion: Accion, estado: number, { campos }: Fallo = { campos: [] }): Respuesta {
  if (estado === 422) {
    const conocido = campos.map((c) => POR_CODIGO[c]).find(Boolean);
    if (conocido) return { tipo: "error", ...conocido, definitivo: true };
    if (accion !== "mostrar" || campos.length === 0 || campos.includes("no_se_puede_mostrar")) {
      return { tipo: "error", mensaje: NO_ADMITE, definitivo: true };
    }
    return {
      tipo: "error",
      titulo: FALTA,
      mensaje: `Falta completar ${queCompletar(campos)}. Editala y volvé a aprobarla. Sigue oculta.`,
      definitivo: true,
    };
  }
  const comun = respuestaComun(estado, campos);
  if (comun.tipo !== "sin_servicio") return comun;
  if (accion === "mostrar") {
    return {
      tipo: "error",
      titulo: "No pudimos comprobar los datos.",
      mensaje: "Sigue oculta. Probá de nuevo en unos minutos.",
      repetible: true,
    };
  }
  return { tipo: "error", mensaje: "El servicio no respondió. Reintentá: no se va a repetir.", repetible: true };
}

/** Qué no se hizo, cuando otra persona cambió la propiedad antes. */
export const NO_SE_HIZO: Record<Accion, string> = {
  ocultar: "No se ocultó.",
  mostrar: "No se mostró.",
  proteger_ubicacion: "No se protegió la ubicación.",
  retirar: "No se retiró.",
};
