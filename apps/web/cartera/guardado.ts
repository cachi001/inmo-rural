/** Los tres pedidos del alta y el guardado del borrador, con sus claves para poder repetirlos. */
import { type Api, revisionDe } from "./api";
import {
  armarEdicion,
  type Campos,
  camposDe,
  type Errores,
  extrasDe,
  type Extras,
  LOTEO_NUEVO,
  SIN_CONFIRMAR,
  type Tipo,
  TIPOS,
} from "./ficha";

export type Creado = "bien" | "oferta";

export type Resultado =
  | { tipo: "guardado"; referencia: string }
  | { tipo: "conflicto"; ofertaId: string; version: number; campos: Campos; extras: Extras }
  | { tipo: "error"; mensaje: string; creado?: Creado }
  | { tipo: "invalido"; errores: Errores };

export type Claves = { loteo: string; bien: string; oferta: string; borrador: string };

function mensaje(estado: number): string {
  if (estado === 400) return "Hay datos que no se pueden guardar. Revisalos.";
  if (estado === 401) return "Tu sesión venció. Volvé a ingresar en otra pestaña y reintentá.";
  if (estado === 403 || estado === 404) return "No tenés acceso a esta propiedad.";
  if (estado === 422) return "La propiedad no admite este cambio.";
  if (estado === 429) return "Demasiados pedidos seguidos. Probá en un momento.";
  return SIN_CONFIRMAR;
}

const repetida = (referencia: string) =>
  `Ya hay una propiedad con la referencia ${referencia.toUpperCase()}.`;

export async function guardar(
  api: Api,
  oferta: { id: string; version: number },
  tipo: Tipo,
  campos: Campos,
  extras: Extras,
  clave: string,
): Promise<Resultado> {
  const armada = armarEdicion({ ...campos, tipo }, extras);
  if ("errores" in armada) return { tipo: "invalido", errores: armada.errores };
  const path = { agenciaId: api.agenciaId, ofertaId: oferta.id };
  const { response } = await api.cliente.PUT("/agencias/{agenciaId}/ofertas/{ofertaId}/borrador", {
    ...api.opciones(),
    headers: { Authorization: api.autorizacion },
    params: { path, header: { "Idempotency-Key": clave, "X-Version-Esperada": oferta.version } },
    body: armada.edicion,
  });
  if (response.ok) return { tipo: "guardado", referencia: campos.referencia.trim().toLowerCase() };
  if (response.status !== 409) return { tipo: "error", mensaje: mensaje(response.status) };

  const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas/{ofertaId}", {
    ...api.opciones(),
    headers: { Authorization: api.autorizacion },
    params: { path },
  });
  if (!data) return { tipo: "error", mensaje: SIN_CONFIRMAR };
  const contenido = (await revisionDe(api, data))?.contenido;
  // Con la misma versión no hubo otra edición: la revisión está enviada y congelada.
  if (data.version === oferta.version) {
    return { tipo: "error", mensaje: "La propiedad está en revisión y por ahora no se puede editar." };
  }
  return {
    tipo: "conflicto",
    ofertaId: data.id,
    version: data.version,
    campos: camposDe(data, tipo, contenido),
    extras: extrasDe(contenido),
  };
}

const pedido = (api: Api) => ({ ...api.opciones(), headers: { Authorization: api.autorizacion } });

/** `null` si no hay ninguno con ese código. */
async function inmueblePorCodigo(api: Api, codigo: string) {
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/inmuebles", {
    ...pedido(api),
    params: { path: { agenciaId: api.agenciaId }, query: { codigo, limite: 1 } },
  });
  return data && (data.items[0] ?? null);
}

/** Un alta cortada deja el inmueble con la referencia y sin ninguna oferta. */
async function quedoSinOferta(api: Api, inmuebleId: string): Promise<boolean> {
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/ofertas", {
    ...pedido(api),
    params: { path: { agenciaId: api.agenciaId }, query: { inmueble_id: inmuebleId, limite: 1 } },
  });
  return data?.items.length === 0;
}

/** El loteo elegido, o el nuevo. Si ya había uno con ese nombre, se usa. */
async function loteoDe(api: Api, campos: Campos, clave: string): Promise<{ id: string } | Extract<Resultado, { tipo: "error" | "invalido" }>> {
  if (campos.loteo !== LOTEO_NUEVO) return { id: campos.loteo };
  const nombre = campos.loteo_nombre.trim();
  const { data, response } = await api.cliente.POST("/agencias/{agenciaId}/inmuebles", {
    ...pedido(api),
    params: { path: { agenciaId: api.agenciaId }, header: { "Idempotency-Key": clave } },
    body: { codigo: nombre, tipo: "loteo", fuente: "Carga desde el panel" },
  });
  if (data) return data;
  if (response.status !== 409) return { tipo: "error", mensaje: mensaje(response.status) };
  const existente = await inmueblePorCodigo(api, nombre);
  if (existente?.tipo === "loteo") return existente;
  return existente
    ? { tipo: "invalido", errores: { loteo_nombre: "Ya hay una propiedad con ese código. Elegí otro nombre." } }
    : { tipo: "error", mensaje: SIN_CONFIRMAR };
}

/** Inmueble, oferta y borrador. Con las mismas claves, lo ya hecho se devuelve sin repetirlo. */
export async function cargar(api: Api, campos: Campos, claves: Claves): Promise<Resultado> {
  // Se valida todo antes del primer pedido, para no dejar una carga a medias.
  const armada = armarEdicion(campos, extrasDe(undefined));
  if ("errores" in armada) return { tipo: "invalido", errores: armada.errores };
  const referencia = campos.referencia.trim().toLowerCase();
  const path = { agenciaId: api.agenciaId };

  let lote: { conjunto_id: string; numero_lote: string } | undefined;
  if (campos.tipo === "lote" && campos.loteo) {
    const loteo = await loteoDe(api, campos, claves.loteo);
    if ("tipo" in loteo && (loteo.tipo === "error" || loteo.tipo === "invalido")) return loteo;
    if ("id" in loteo) lote = { conjunto_id: loteo.id, numero_lote: campos.numero_lote.trim() };
  }

  const bien = await api.cliente.POST("/agencias/{agenciaId}/inmuebles", {
    ...api.opciones(),
    headers: { Authorization: api.autorizacion },
    params: { path, header: { "Idempotency-Key": claves.bien } },
    body: { codigo: referencia, tipo: campos.tipo, fuente: "Carga desde el panel", ...lote },
  });
  let inmuebleId = bien.data?.id;
  if (!inmuebleId) {
    const estado = bien.response.status;
    if (estado !== 409) return { tipo: "error", mensaje: mensaje(estado) };
    const suelto = await inmueblePorCodigo(api, referencia);
    // La referencia está libre: lo repetido es el número dentro del loteo.
    if (suelto === null && lote) {
      return { tipo: "invalido", errores: { numero_lote: `Ya hay un lote ${lote.numero_lote} en ese loteo. Revisá el número.` } };
    }
    if (!suelto || !(await quedoSinOferta(api, suelto.id))) return { tipo: "error", mensaje: repetida(referencia) };
    if (suelto.tipo !== campos.tipo) {
      const antes = TIPOS[suelto.tipo].toLowerCase();
      return {
        tipo: "error",
        mensaje: `La referencia ${referencia.toUpperCase()} quedó a medio cargar como ${antes}. Elegí ese tipo para terminar.`,
      };
    }
    if (suelto.conjunto_id !== lote?.conjunto_id || suelto.numero_lote !== lote?.numero_lote) {
      const antes = suelto.numero_lote ? `el lote ${suelto.numero_lote} de un loteo` : "un lote suelto";
      return {
        tipo: "error",
        mensaje: `La referencia ${referencia.toUpperCase()} quedó a medio cargar como ${antes}. Elegí lo mismo para terminar.`,
      };
    }
    inmuebleId = suelto.id;
  }

  const oferta = await api.cliente.POST("/agencias/{agenciaId}/ofertas", {
    ...api.opciones(),
    headers: { Authorization: api.autorizacion },
    params: { path, header: { "Idempotency-Key": claves.oferta } },
    body: { inmueble_id: inmuebleId, referencia, operacion: campos.operacion },
  });
  if (!oferta.data) {
    const estado = oferta.response.status;
    return { tipo: "error", mensaje: estado === 409 ? repetida(referencia) : mensaje(estado), creado: "bien" };
  }

  // Una oferta recién abierta está en la versión 1, aunque la repetición ya informe otra.
  const resultado = await guardar(
    api,
    { id: oferta.data.id, version: 1 },
    campos.tipo,
    campos,
    extrasDe(undefined),
    claves.borrador,
  );
  return resultado.tipo === "error" ? { ...resultado, creado: "oferta" } : resultado;
}
