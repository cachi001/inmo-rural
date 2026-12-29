/** Los tres pedidos del alta y el guardado del borrador, con sus claves para poder repetirlos. */
import { type Api, revisionDe } from "./api";
import { armarEdicion, type Campos, camposDe, type Errores, extrasDe, type Extras, SIN_CONFIRMAR, type Tipo, TIPOS } from "./ficha";

export type Creado = "bien" | "oferta";

export type Resultado =
  | { tipo: "guardado"; referencia: string }
  | { tipo: "conflicto"; ofertaId: string; version: number; campos: Campos; extras: Extras }
  | { tipo: "error"; mensaje: string; creado?: Creado }
  | { tipo: "invalido"; errores: Errores };

export type Claves = { bien: string; oferta: string; borrador: string };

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

/** El inmueble que dejó un alta cortada: tiene la referencia y ninguna oferta. */
async function sinOferta(api: Api, referencia: string) {
  const pedido = () => ({ ...api.opciones(), headers: { Authorization: api.autorizacion } });
  const path = { agenciaId: api.agenciaId };
  const { data } = await api.cliente.GET("/agencias/{agenciaId}/inmuebles", {
    ...pedido(),
    params: { path, query: { codigo: referencia, limite: 1 } },
  });
  const bien = data?.items[0];
  if (!bien) return undefined;
  const ofertas = await api.cliente.GET("/agencias/{agenciaId}/ofertas", {
    ...pedido(),
    params: { path, query: { inmueble_id: bien.id, limite: 1 } },
  });
  return ofertas.data && ofertas.data.items.length === 0 ? bien : undefined;
}

/** Inmueble, oferta y borrador. Con las mismas claves, lo ya hecho se devuelve sin repetirlo. */
export async function cargar(api: Api, campos: Campos, claves: Claves): Promise<Resultado> {
  // Se valida todo antes del primer pedido, para no dejar una carga a medias.
  const armada = armarEdicion(campos, extrasDe(undefined));
  if ("errores" in armada) return { tipo: "invalido", errores: armada.errores };
  const referencia = campos.referencia.trim().toLowerCase();
  const path = { agenciaId: api.agenciaId };

  const bien = await api.cliente.POST("/agencias/{agenciaId}/inmuebles", {
    ...api.opciones(),
    headers: { Authorization: api.autorizacion },
    params: { path, header: { "Idempotency-Key": claves.bien } },
    body: { codigo: referencia, tipo: campos.tipo, fuente: "Carga desde el panel" },
  });
  let inmuebleId = bien.data?.id;
  if (!inmuebleId) {
    const estado = bien.response.status;
    if (estado !== 409) return { tipo: "error", mensaje: mensaje(estado) };
    const suelto = await sinOferta(api, referencia);
    if (!suelto) return { tipo: "error", mensaje: repetida(referencia) };
    if (suelto.tipo !== campos.tipo) {
      const antes = TIPOS[suelto.tipo].toLowerCase();
      return {
        tipo: "error",
        mensaje: `La referencia ${referencia.toUpperCase()} quedó a medio cargar como ${antes}. Elegí ese tipo para terminar.`,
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
