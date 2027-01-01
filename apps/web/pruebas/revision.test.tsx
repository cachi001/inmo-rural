import type { ReactNode } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { conectar, revisionDe } from "../cartera/api";
import { estadoDe, type Oferta } from "../cartera/ficha";
import { decidir, darPermiso, nombres, vistaPrevia } from "../revision/api";
import { ultimo } from "../revision/cargar";
import { antesDePublicar, hoy, lineas, momentoDelDia, queCompletar, respuestaDe } from "../revision/datos";
import { pendientes, PorAprobar } from "../revision/PorAprobar";
import { type Props, Revision } from "../revision/Revision";

vi.mock("next/navigation", () => ({ useRouter: () => ({ refresh: () => undefined, push: () => undefined }) }));
vi.mock("@clerk/nextjs/server", () => ({ auth: async () => ({ getToken: async () => null }) }));
vi.mock("next/cache", () => ({ revalidatePath: () => undefined }));

const OFERTA: Oferta = {
  id: "0f1e2d3c-0000-4000-8000-000000000001",
  inmueble_id: "0f1e2d3c-0000-4000-8000-000000000002",
  referencia: "la-014",
  operacion: "venta",
  version: 4,
  disponibilidad: "disponible",
  visibilidad: "borrador",
  version_comercial: 0,
  resumen: { tipo: "campo", estado: "rechazada", titulo: "Campo La Aurora" },
};
const REVISION = "0f1e2d3c-0000-4000-8000-000000000003";
const PERMISO = { decision: "autorizada" as const, evidencia: "Folio 17", confirmada_en: "2026-12-27T03:00:00Z" };

const falsa = (...respuestas: Response[]) => {
  const pedidos: Request[] = [];
  const pedir = vi.fn<typeof fetch>(async (entrada) => {
    pedidos.push(entrada as Request);
    return respuestas[pedidos.length - 1] ?? Response.error();
  });
  return { api: conectar("https://api.test", "t", "agencia", pedir), pedidos };
};

test("arma «Antes de publicar» con lo que falta y el permiso", () => {
  expect(antesDePublicar([], PERMISO)).toEqual([
    { texto: "Superficie", tono: "ok", estado: "Lista" },
    { texto: "Precio", tono: "ok", estado: "Listo" },
    { texto: "Nombre", tono: "ok", estado: "Listo" },
    { texto: "Paraje o zona", tono: "ok", estado: "Listo" },
    { texto: "Permiso del propietario", tono: "ok", estado: "Dado" },
  ]);
  const filas = antesDePublicar(["ofrecida_m2", "precio_pendiente", "fraccion_confirmada", "raro"], undefined);
  expect(filas.map((f) => [f.texto, f.estado])).toEqual([
    ["Superficie", "Falta"],
    ["Precio", "Pendiente"],
    ["Nombre", "Listo"],
    ["Paraje o zona", "Listo"],
    ["Fracción confirmada", "Falta"],
    ["Otros datos", "Falta"],
    ["Permiso del propietario", "Falta"],
  ]);
  expect(antesDePublicar([], { ...PERMISO, decision: "bloqueada" }).at(-1)?.estado).toBe("No autoriza");
  expect(queCompletar(["ofrecida_m2", "precio_pendiente"])).toBe("la superficie y el precio");
  expect(queCompletar(["titulo"])).toBe("el nombre");
  expect(queCompletar(["zona"])).toBe("el paraje");
});

test("traduce cada respuesta de la API a lo que ve la persona", () => {
  expect(respuestaDe(200)).toEqual({ tipo: "hecho" });
  expect(respuestaDe(409)).toEqual({ tipo: "conflicto" });
  expect(respuestaDe(503)).toEqual({ tipo: "sin_servicio" });
  expect(respuestaDe(422, ["permiso_difusion"])).toMatchObject({ mensaje: expect.stringContaining("permiso") });
  expect(respuestaDe(422, ["ofrecida_m2"])).toMatchObject({ mensaje: "Faltan datos: completá la superficie." });
  expect(respuestaDe(429)).toMatchObject({ repetible: true });
  expect(respuestaDe(403)).toMatchObject({ mensaje: "Tu perfil no puede hacer esto." });
});

test("el permiso se fecha al comienzo del día en Argentina, que nunca es futuro", () => {
  expect(momentoDelDia("2026-12-27")).toBe("2026-12-27T00:00:00-03:00");
  expect(momentoDelDia("27/12/2026")).toBeUndefined();
  expect(momentoDelDia("2026-13-40")).toBeUndefined();
  // Las 23:30 del 28 en Argentina ya son el 29 en UTC.
  expect(hoy(new Date("2026-12-29T02:30:00Z"))).toBe("2026-12-28");
});

test("aprobar va sin motivo, con la clave y la versión; devolver lleva el motivo", async () => {
  const { api, pedidos } = falsa(Response.json(OFERTA), Response.json(OFERTA));
  const oferta = { id: OFERTA.id, version: 4 };
  expect(await decidir(api, oferta, REVISION, "aprobar", undefined, "k1")).toEqual({ tipo: "hecho" });
  expect(await decidir(api, oferta, REVISION, "rechazar", "Falta la mensura", "k2")).toEqual({ tipo: "hecho" });
  expect(pedidos[0]?.url).toBe(`https://api.test/api/v1/agencias/agencia/ofertas/${OFERTA.id}/revision`);
  expect(pedidos[0]?.headers.get("idempotency-key")).toBe("k1");
  expect(pedidos[0]?.headers.get("x-version-esperada")).toBe("4");
  expect(await pedidos[0]?.json()).toEqual({ revision_id: REVISION, accion: "aprobar" });
  expect(await pedidos[1]?.json()).toEqual({ revision_id: REVISION, accion: "rechazar", motivo: "Falta la mensura" });
});

test("los rechazos de la API llegan con su motivo y sin datos", async () => {
  const { api } = falsa(
    Response.json({ campos: ["permiso_difusion"] }, { status: 422 }),
    Response.json({ version_actual: 5 }, { status: 409 }),
  );
  const oferta = { id: OFERTA.id, version: 4 };
  expect(await decidir(api, oferta, REVISION, "aprobar", undefined, "k")).toMatchObject({ tipo: "error" });
  expect(await darPermiso(api, oferta, REVISION, PERMISO, "k")).toEqual({ tipo: "conflicto" });
});

test("sin la regla RN08 la vista previa no inventa faltantes", async () => {
  const { api } = falsa(
    Response.json({}, { status: 503 }),
    Response.json({ revision_id: REVISION, version_oferta: 4, faltantes: ["zona"] }),
  );
  expect(await vistaPrevia(api, OFERTA.id, REVISION)).toBe("sin_servicio");
  expect(await vistaPrevia(api, OFERTA.id, REVISION)).toEqual({ faltantes: ["zona"] });
});

test("quien no ve el equipo ve el historial sin nombres", async () => {
  const { api } = falsa(Response.json({}, { status: 403 }));
  const conocidos = await nombres(api);
  expect(conocidos.size).toBe(0);
  const evento = {
    revision_id: REVISION,
    accion: "rechazar" as const,
    actor_id: "m1",
    fecha: "2026-12-28T14:20:00Z",
    motivo: "Falta la mensura",
    version_resultado: 5,
  };
  expect(lineas([evento], conocidos)).toEqual([
    { clave: "5", hecho: "Devuelta", quien: "Alguien del equipo", cuando: "28 de diciembre, 11:20", motivo: "Falta la mensura" },
  ]);
  const editorial = { eventos: [evento], lineas: [], nombres: new Map([["m1", "Lucía Ferreyra"]]) };
  expect(ultimo(editorial, "rechazar", REVISION)).toEqual({ quien: "Lucía Ferreyra", motivo: "Falta la mensura" });
  expect(ultimo(editorial, "enviar")).toBeUndefined();
});

test("una propiedad devuelta se corrige desde la revisión devuelta, no desde lo publicado", async () => {
  const { api, pedidos } = falsa(
    Response.json({ items: [{ revision_id: REVISION, accion: "rechazar", actor_id: "m1", fecha: "2026-12-28T14:20:00Z", version_resultado: 5 }] }),
    Response.json({ id: REVISION, estado: "rechazada", contenido: { pendientes: [] } }),
  );
  const revision = await revisionDe(api, { ...OFERTA, revision_publica_id: "otra" });
  expect(revision?.id).toBe(REVISION);
  expect(pedidos[0]?.url).toContain("/publicaciones?limite=25");
  expect(pedidos[1]?.url).toContain(`/revisiones/${REVISION}`);
  expect(estadoDe(OFERTA).texto).toBe("Devuelta");
});

const base: Props = {
  slug: "los-algarrobos",
  perfil: "encargado",
  oferta: { id: OFERTA.id, version: 4, referencia: "la-014" },
  revision: { id: REVISION, estado: "en_revision" },
  titulo: "Campo La Aurora",
  subtitulo: "Campo La Aurora · enviada por Martín Ojeda",
  faltantes: [],
  datos: null,
  historial: null,
};
const ver = (cambios: Partial<Props>, hijos?: ReactNode) =>
  renderToStaticMarkup(
    <>
      <Revision {...base} {...cambios} />
      {hijos}
    </>,
  );
const boton = (html: string, texto: string) => new RegExp(`<button[^>]*>(?:(?!</button>).)*${texto}`).exec(html)?.[0];

test("la encargada aprueba solo con el permiso dado y sin faltantes", () => {
  const sinPermiso = ver({});
  expect(boton(sinPermiso, "Aprobar y publicar")).toContain("disabled");
  expect(sinPermiso).toContain("Se envió sin permiso");
  const conPermiso = ver({ revision: { id: REVISION, estado: "en_revision", autorizacion: PERMISO } });
  expect(boton(conPermiso, "Aprobar y publicar")).not.toContain("disabled");
  expect(conPermiso).toContain("Folio 17");
  const conFaltantes = ver({ revision: { id: REVISION, estado: "en_revision", autorizacion: PERMISO }, faltantes: ["zona"] });
  expect(boton(conFaltantes, "Aprobar y publicar")).toContain("disabled");
});

test("la encargada registra la difusión y el vendedor solo envía tras la autorización", () => {
  const encargada = ver({ revision: { id: REVISION, estado: "borrador" } });
  expect(encargada).toContain("Guardar permiso");
  expect(encargada).toContain("Tomar el borrador");
  const vendedor = ver({ perfil: "vendedor", revision: { id: REVISION, estado: "borrador" } });
  expect(vendedor).not.toContain("Guardar permiso");
  expect(boton(vendedor, "Pedir permiso")).toBeDefined();
  expect(boton(vendedor, "Enviar a revisión")).toBeUndefined();
  const lista = ver({ perfil: "vendedor", revision: { id: REVISION, estado: "borrador", autorizacion: PERMISO } });
  expect(boton(lista, "Enviar a revisión")).not.toContain("disabled");
  const faltan = ver({ perfil: "vendedor", revision: { id: REVISION, estado: "borrador" }, faltantes: ["ofrecida_m2"] });
  expect(boton(faltan, "Enviar a revisión")).toBeUndefined();
  expect(faltan).toContain("Superficie ofrecida");
  expect(faltan).toContain('href="/panel/los-algarrobos/propiedad/la-014/editar?corregir=ofrecida"');
});

test("el colaborador mira sin acciones, y la devuelta muestra el motivo", () => {
  const colaborador = ver({ perfil: "colaborador", revision: { id: REVISION, estado: "borrador" } });
  expect(colaborador).not.toContain("Enviar a revisión");
  expect(colaborador).not.toContain("Guardar permiso");
  const devuelta = ver({
    perfil: "vendedor",
    revision: { id: REVISION, estado: "rechazada" },
    devolucion: { quien: "Lucía Ferreyra", motivo: "Falta la mensura" },
  });
  expect(devuelta).toContain("La devolvió Lucía Ferreyra");
  expect(devuelta).toContain("«Falta la mensura»");
  expect(devuelta).toContain("Corregir datos");
});

test("sin la regla no se decide: se ofrece reintentar", () => {
  const html = ver({ faltantes: undefined, revision: { id: REVISION, estado: "en_revision", autorizacion: PERMISO } });
  expect(html).toContain("No pudimos comprobar los datos");
  expect(html).toContain("Reintentar");
  expect(html).not.toContain("Aprobar y publicar");
  expect(html).toContain("Sin comprobar.");
});

test("«Por aprobar» lleva a cada revisión y avisa si falta el permiso", () => {
  const html = renderToStaticMarkup(
    <PorAprobar
      slug="los-algarrobos"
      filas={[
        { referencia: "la-014", nombre: "Campo La Aurora", zona: "Paraje La Porteña", lista: true, quien: "Martín Ojeda", fecha: "2026-12-28T13:42:00Z" },
        { referencia: "la-018", nombre: "Casa del Monte", zona: undefined, lista: false, quien: undefined, fecha: undefined },
      ]}
    />,
  );
  expect(html).toContain("2 enviadas a revisión");
  expect(html).toContain('href="/panel/los-algarrobos/propiedad/la-014/revision"');
  expect(html).toContain("Lista para aprobar");
  expect(html).toContain("Falta el permiso");
  expect(html).toContain("Martín Ojeda · 28 de diciembre, 10:42");
  expect(renderToStaticMarkup(<PorAprobar slug="x" filas={[]} />)).toContain("No hay nada para aprobar");
});

test("revisión del PR: un 502 o 504 no promete que no se hizo", () => {
  expect(respuestaDe(502)).toMatchObject({ tipo: "error", repetible: true });
  expect(respuestaDe(504)).toMatchObject({ tipo: "error", repetible: true });
  expect(respuestaDe(503)).toEqual({ tipo: "sin_servicio" });
});

test("revisión del PR: sin historial no se abre otra revisión, y ocultar no tapa la devolución", async () => {
  const caida = falsa(Response.json({}, { status: 500 }));
  await expect(revisionDe(caida.api, { ...OFERTA, revision_publica_id: "otra" })).rejects.toThrow();
  const evento = (accion: string, version: number) => ({
    revision_id: REVISION,
    accion,
    actor_id: "m1",
    fecha: "2026-12-28T14:20:00Z",
    version_resultado: version,
  });
  const { api, pedidos } = falsa(
    Response.json({ items: [evento("ocultar", 6)], siguiente: "6" }),
    Response.json({ items: [evento("rechazar", 5)] }),
    Response.json({ id: REVISION, estado: "rechazada", contenido: { pendientes: [] } }),
  );
  expect((await revisionDe(api, { ...OFERTA, revision_publica_id: "otra" }))?.id).toBe(REVISION);
  expect(pedidos[1]?.url).toContain("cursor=6");
});

test("revisión del PR: con «No autoriza» no se envía y hay un solo aviso", () => {
  const bloqueada = { ...PERMISO, decision: "bloqueada" as const };
  const vendedor = ver({ perfil: "vendedor", revision: { id: REVISION, estado: "borrador", autorizacion: bloqueada } });
  expect(boton(vendedor, "Enviar a revisión")).toBeUndefined();
  expect(vendedor).toContain("El propietario no autorizó");
  expect(vendedor).not.toContain("Falta el permiso del propietario</b>");
  const encargada = ver({ revision: { id: REVISION, estado: "en_revision", autorizacion: bloqueada } });
  expect(encargada).toContain("No se puede aprobar. Devolvela con el motivo.");
  expect(encargada).not.toContain("Se envió sin permiso");
});

test("revisión del PR: la devuelta explica cómo dar el permiso y la oculta no dice «Publicada»", () => {
  expect(ver({ revision: { id: REVISION, estado: "rechazada" } })).toContain("corregí los datos y guardá el borrador");
  const oculta = ver({ oferta: { ...base.oferta, oculta: true }, revision: { id: REVISION, estado: "aprobada" } });
  expect(oculta).toContain("Aprobada, pero oculta");
});

test("corregir solo el paraje no pide el nombre ni marca como completas las secciones pendientes", () => {
  const html = ver({ perfil: "vendedor", revision: { id: REVISION, estado: "borrador" }, faltantes: ["zona"] });
  expect(html).toContain("Paraje o zona");
  expect(html).toContain("editar?corregir=paraje");
  expect(html).not.toContain("corregir=nombre");
  expect(html).not.toContain("Nombre y paraje");
  expect(html).not.toContain("Pedir permiso");
});

test("un pedido vigente queda en espera, con acción para comprobarlo y sin segundo envío", () => {
  const html = ver({ perfil: "vendedor", revision: { id: REVISION, estado: "borrador" }, solicitado: true });
  expect(html).toContain("Esperando al encargado");
  expect(html).toContain("Actualizar estado");
  expect(html).not.toContain("Pedir permiso");
  expect(html).not.toContain("Enviar a revisión");
});

test("la bandeja distingue una solicitud de una ficha enviada", () => {
  const html = renderToStaticMarkup(<PorAprobar slug="sur" filas={[
    { referencia: "ca-02", nombre: "Campo", zona: "Azul", quien: undefined, fecha: undefined, lista: false, solicitud: true },
  ]} />);
  expect(html).toContain("Registrar permiso");
  expect(html).toContain("/panel/sur/propiedad/ca-02/revision");
  expect(html).not.toContain("Lista para aprobar");
});

test("no convierte una verificación fallida o una ubicación sin permiso en una orden de envío", () => {
  for (const faltantes of [undefined, ["permiso_precision"], ["desconocido"]]) {
    const html = ver({ revision: { id: REVISION, estado: "borrador", autorizacion: PERMISO }, faltantes });
    expect(html).not.toContain("Enviar a revisión");
    expect(html).not.toContain("Pedir permiso");
    if (!faltantes) expect(html).toContain("Reintentar");
    else expect(html).toContain("encargado");
  }
});


test("una verificación desactualizada o sin conexión permite reintentar sin decidir", async () => {
  const { api } = falsa(
    Response.json({ revision_id: REVISION, version_oferta: 3, faltantes: [] }),
    Response.json({ revision_id: "otra", version_oferta: 4, faltantes: [] }),
  );
  expect(await vistaPrevia(api, OFERTA.id, REVISION, 4)).toBe("sin_servicio");
  expect(await vistaPrevia(api, OFERTA.id, REVISION, 4)).toBe("sin_servicio");
  const corte = conectar("https://api.test", "t", "a", async () => { throw new TypeError("Corte"); });
  expect(await vistaPrevia(corte, OFERTA.id, REVISION, 4)).toBe("sin_servicio");
});

test("la bandeja distingue el pedido actual y excluye borradores comunes, cerrados y retirados", async () => {
  const pedido = {
    ...OFERTA, resumen: { ...OFERTA.resumen, estado: "borrador", difusion_solicitada_en: "2026-12-30T12:00:00Z" },
  };
  const api = conectar("https://api.test", "t", "a", async (entrada) =>
    Response.json({ items: (entrada as Request).url.includes("/miembros") ? [] : [
      pedido, { ...pedido, disponibilidad: "vendida" }, { ...pedido, visibilidad: "retirada" },
      { ...pedido, resumen: { estado: "borrador" } },
    ] }),
  );
  expect(await pendientes(api)).toMatchObject([{ referencia: OFERTA.referencia, solicitud: true, lista: false }]);
});

test("solo el resultado confirmado ofrece el título como destino del foco", () => {
  const estado = (valor: "borrador" | "en_revision") =>
    ver({ perfil: "vendedor", revision: { id: REVISION, estado: valor, autorizacion: PERMISO } });
  expect(estado("en_revision")).toMatch(/<h2[^>]*tabindex="-1"[^>]*>Ficha en revisión<\/h2>/i);
  expect(estado("borrador")).not.toMatch(/<h2[^>]*tabindex="-1"/i);
});

test("el permiso recién registrado no permite enviar si se cruzaron las versiones", () => {
  const html = ver({
    perfil: "vendedor",
    revision: { id: REVISION, estado: "borrador", autorizacion: PERMISO },
    desfasada: true,
    faltantes: undefined,
  });
  expect(html).toContain("Reintentar");
  expect(html).not.toContain("Enviar a revisión");
});
