import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { conectar } from "../cartera/api";
import { Detalle } from "../cartera/Detalle";
import type { Oferta, Revision } from "../cartera/ficha";
import { cambiarVisibilidad } from "../disponibilidad/acciones";
import type { Ficha } from "../publico/api";
import { coordenadasDe } from "../publico/datos";
import { FichaPublica } from "../publico/Ficha";
import { Publicacion } from "../revision/Publicacion";
import type { Evento } from "../revision/datos";
import { EnRevision } from "../ubicacion/EnRevision";
import type { Lugar } from "../ubicacion/datos";
import { cambiar } from "../visibilidad/api";
import { situacionDe } from "../visibilidad/cargar";
import { avisoDe, barreraDe, opcionesDe, respuestaDe, type Situacion } from "../visibilidad/datos";
import { VentanaDeVisibilidad } from "../visibilidad/Ventanas";

vi.mock("next/navigation", () => ({ useRouter: () => ({ refresh: () => undefined, push: () => undefined }) }));
vi.mock("@clerk/nextjs/server", () => ({ auth: async () => ({ getToken: async () => null }) }));
vi.mock("next/cache", () => ({ revalidatePath: () => undefined }));

const id = (n: number) => `0f1e2d3c-0000-4000-8000-00000000000${n}`;
const SIN_PUBLICAR: Oferta = {
  id: id(1),
  inmueble_id: id(2),
  referencia: "la-014",
  operacion: "venta",
  version: 4,
  disponibilidad: "disponible",
  visibilidad: "publicada",
  version_comercial: 1,
  resumen: { tipo: "campo", estado: "aprobada", titulo: "Campo La Aurora" },
};
const OFERTA: Oferta = { ...SIN_PUBLICAR, revision_publica_id: id(3) };
const BORRADOR: Oferta = { ...SIN_PUBLICAR, visibilidad: "borrador" };
const REVISION: Revision = {
  version_oferta: 4,
  id: id(3),
  estado: "aprobada",
  contenido: { titulo: "Campo La Aurora", precio: { modo: "consultar" }, pendientes: [] },
};
const VENCIDA: Situacion = { precision: "exacta", permiso: "vencido" };
const evento = (accion: Evento["accion"], version: number, revision = id(3)): Evento => ({
  accion,
  revision_id: revision,
  actor_id: id(8),
  fecha: "2026-12-29T18:10:00Z",
  version_resultado: version,
});

const detalle = (
  perfil: "encargado" | "vendedor" | "colaborador",
  oferta: Partial<Oferta> = {},
  situacion: Situacion = {},
  base: Oferta = OFERTA,
  revision: Partial<Revision> = {},
) =>
  renderToStaticMarkup(
    <Detalle
      slug="la-aurora"
      perfil={perfil}
      oferta={{ ...base, ...oferta }}
      tipo="campo"
      revision={{ ...REVISION, ...revision }}
      comercial={{}}
      situacion={situacion}
    />,
  );

/** «Ocultar», «Retirar (no)»: lo apagado se marca. */
const menu = (oferta: Partial<Oferta>, situacion: Situacion = {}, revision = "aprobada") =>
  opcionesDe("encargado", { ...OFERTA, ...oferta }, situacion, revision).map((o) => `${o.texto}${o.apagada ? " (no)" : ""}`);

test("cada estado ofrece lo que admite, y lo que no por ahora queda apagado con su motivo", () => {
  expect(menu({})).toEqual(["Ocultar", "Proteger la ubicación", "Retirar"]);
  expect(menu({ visibilidad: "oculta" })).toEqual(["Mostrar de nuevo", "Proteger la ubicación", "Retirar"]);
  expect(menu({ visibilidad: "oculta" }, { barrera: "protegida" })).toEqual(["Mostrar de nuevo (no)", "Retirar"]);
  expect(menu({ visibilidad: "oculta" }, { barrera: "lista" })).toEqual([
    "Mostrar de nuevo",
    "Proteger la ubicación",
    "Retirar",
  ]);
  expect(menu({ visibilidad: "oculta" }, VENCIDA)[0]).toBe("Mostrar de nuevo (no)");
  expect(menu({ visibilidad: "oculta", disponibilidad: "reservada" })).toEqual([
    "Mostrar de nuevo",
    "Proteger la ubicación",
    "Retirar (no)",
  ]);
  expect(menu({ disponibilidad: "vendida" })).toEqual(["Ocultar", "Retirar"]);
  expect(menu({ disponibilidad: "vendida", visibilidad: "oculta" })).toEqual(["Retirar"]);
  expect(menu({ visibilidad: "retirada" })).toEqual([]);
  expect(opcionesDe("encargado", BORRADOR, {}, "borrador").map((o) => o.texto)).toEqual(["Descartar"]);
  expect(opcionesDe("encargado", BORRADOR, {}, "en_revision")[0]).toMatchObject({ apagada: true });
  expect(opcionesDe("encargado", BORRADOR, {}, undefined)).toEqual([]);
});

test("el vendedor y el colaborador no ven las acciones del encargado", () => {
  for (const perfil of ["vendedor", "colaborador"] as const) {
    for (const visibilidad of ["publicada", "oculta", "borrador", "retirada"] as const) {
      expect(opcionesDe(perfil, { ...OFERTA, visibilidad }, {}, "aprobada")).toEqual([]);
    }
    const html = detalle(perfil, { visibilidad: "oculta" });
    expect(html).toContain("No la ofrezcas: está oculta");
    expect(html).not.toMatch(/Mostrar de nuevo|Proteger|Retirar/);
    expect(detalle(perfil, { visibilidad: "retirada" })).toContain("No la ofrezcas: está retirada");
  }
});

test("la barrera sale del historial y termina al mostrar", () => {
  const oculta = { ...OFERTA, visibilidad: "oculta" as const };
  expect(barreraDe(oculta, [evento("ocultar", 5), evento("publicar", 4)], "zona")).toBeUndefined();
  expect(barreraDe(oculta, [evento("proteger_ubicacion", 5)], "zona")).toBe("protegida");
  // Aprobar otra aproximada la deja lista; una exacta, no.
  const aprobada = { ...oculta, revision_publica_id: id(4) };
  const eventos = [evento("publicar", 6, id(4)), evento("proteger_ubicacion", 5)];
  expect(barreraDe(aprobada, eventos, "paraje")).toBe("lista");
  expect(barreraDe(aprobada, eventos, undefined)).toBe("lista");
  expect(barreraDe(aprobada, eventos, "exacta")).toBe("protegida");
  // Se mostró y después se ocultó: ya no rige.
  expect(barreraDe(aprobada, [evento("ocultar", 8, id(4)), evento("mostrar", 7, id(4)), ...eventos], "zona")).toBeUndefined();
  expect(barreraDe(OFERTA, [evento("proteger_ubicacion", 5)], "zona")).toBeUndefined();
});

test("el detalle dice cuándo no se ve y cómo resolverlo", () => {
  const titulo = (oferta: Partial<Oferta>, situacion: Situacion = {}) =>
    avisoDe("encargado", { ...OFERTA, ...oferta }, situacion)?.titulo;
  const oculta = { visibilidad: "oculta" } as const;
  expect(titulo({})).toBeUndefined();
  expect(titulo(oculta)).toBe("No se ve en el sitio");
  expect(titulo(oculta, { barrera: "protegida" })).toBe("La ubicación está protegida");
  expect(titulo(oculta, { barrera: "lista" })).toBe("Ya la podés mostrar");
  expect(titulo({ ...oculta, disponibilidad: "reservada" })).toBe("También está oculta");
  expect(titulo({ ...oculta, disponibilidad: "vendida" })).toBe("También está oculta");
  expect(titulo({ visibilidad: "retirada" })).toBe("Está retirada");
  expect(avisoDe("encargado", { ...BORRADOR, visibilidad: "retirada" }, {})).toMatchObject({
    titulo: "Se descartó",
    texto: expect.stringContaining("LA-014") as string,
  });
});

test("una exacta con el permiso vencido figura como «No se ve» y no se ofrece", () => {
  const html = detalle("encargado", {}, VENCIDA);
  expect(html).toContain("Venció el permiso de la ubicación exacta");
  expect(html).toContain(">No se ve</span>");
  expect(html).toContain("Poner una ubicación aproximada");
  expect(html).not.toContain(">Reservar<");
  const vendedor = detalle("vendedor", {}, VENCIDA);
  expect(vendedor).toContain("Avisale al encargado");
  expect(vendedor).not.toContain(">Reservar<");
  // Sin poder comprobarlo, lo dice y tampoco se ofrece.
  const sin = detalle("encargado", {}, { precision: "exacta" });
  expect(sin).toContain("No pudimos comprobar si se ve en el sitio");
  expect(sin).not.toContain(">Reservar<");
  // Vigente es como cualquier otra.
  const vigente = detalle("encargado", {}, { precision: "exacta", permiso: "vigente" });
  expect(vigente).toContain(">Reservar<");
  expect(vigente).not.toContain("No pudimos comprobar");
});

test("una descartada no se puede volver a ofrecer: nunca se aprobó", () => {
  expect(detalle("encargado", { visibilidad: "retirada" }, {}, BORRADOR)).not.toContain("Volver a ofrecer");
  expect(detalle("encargado", { visibilidad: "retirada" })).toContain("Volver a ofrecer");
});

test("«Publicación» dice qué ve el público", () => {
  const cuadro = (oferta: Partial<Oferta>, situacion: Situacion = {}) =>
    renderToStaticMarkup(
      <Publicacion oferta={{ ...OFERTA, ...oferta }} revision={REVISION} enviada={undefined} situacion={situacion} />,
    );
  expect(cuadro({}, { precision: "paraje" })).toMatch(/En el sitio<\/span><b>Se ve<.*Aproximada: paraje/);
  expect(cuadro({ disponibilidad: "vendida" })).toContain("Dice «Vendida»");
  expect(cuadro({ visibilidad: "oculta" }, { barrera: "protegida", precision: "zona" })).toMatch(/No se ve.*Protegida/);
  expect(cuadro({}, VENCIDA)).toMatch(/No se ve.*Exacta, permiso vencido/);
  expect(cuadro({}, { precision: "exacta" })).toContain("Sin comprobar");
  expect(cuadro({ visibilidad: "retirada" })).toContain("Retirada");
});

const falsa = (...respuestas: Response[]) => {
  const pedidos: Request[] = [];
  const pedir = vi.fn<typeof fetch>(async (entrada) => {
    pedidos.push(entrada as Request);
    return respuestas[pedidos.length - 1] ?? Response.error();
  });
  return { api: conectar("https://api.test", "t", "agencia", pedir), pedidos };
};

test("el pedido lleva la clave, la versión, la acción y el motivo", async () => {
  const { api, pedidos } = falsa(Response.json(OFERTA));
  const r = await cambiar(api, { id: OFERTA.id, version: 4 }, "proteger_ubicacion", "Se ve la tranquera", "k-1");
  expect(r).toEqual({ tipo: "hecho" });
  expect(pedidos[0]?.url).toBe(`https://api.test/api/v1/agencias/agencia/ofertas/${OFERTA.id}/visibilidad`);
  expect(pedidos[0]?.headers.get("Idempotency-Key")).toBe("k-1");
  expect(pedidos[0]?.headers.get("X-Version-Esperada")).toBe("4");
  expect(await pedidos[0]?.json()).toEqual({ accion: "proteger_ubicacion", motivo: "Se ve la tranquera" });
});

test("la situación pide la vista previa solo si es exacta, y no se cae si falla", async () => {
  const lugar = (precision: Lugar["precision"]) =>
    Response.json({
      version_oferta: 4,
      lugar: { precision, punto_publico: { type: "Point", coordinates: [-59.2, -37.3] }, permitir_llegada: false, confirmar_entrada: false },
    });
  const zona = falsa(lugar("zona"));
  expect(await situacionDe(zona.api, OFERTA, [])).toEqual({ precision: "zona" });
  expect(zona.pedidos).toHaveLength(1);
  const previa = (faltantes: string[]) => Response.json({ revision_id: id(3), version_oferta: 4, faltantes });
  expect(await situacionDe(falsa(lugar("exacta"), previa(["permiso_precision"])).api, OFERTA, [])).toEqual(VENCIDA);
  expect(await situacionDe(falsa(lugar("exacta"), previa(["no_disponible"])).api, OFERTA, [])).toEqual({
    precision: "exacta",
    permiso: "vigente",
  });
  const caida = falsa(lugar("exacta"), Response.json({}, { status: 503 }));
  expect(await situacionDe(caida.api, OFERTA, [])).toEqual({ precision: "exacta" });
});

test("cada rechazo dice qué hacer", () => {
  const de = (accion: Parameters<typeof respuestaDe>[0], estado: number, ...campos: string[]) =>
    respuestaDe(accion, estado, { campos });
  expect(de("retirar", 422, "reserva_activa")).toMatchObject({ mensaje: expect.stringContaining("liberá la reserva") as string });
  expect(de("mostrar", 422, "permiso_difusion")).toMatchObject({
    titulo: "No se puede mostrar todavía.",
    definitivo: true,
  });
  expect(de("mostrar", 422, "ofrecida_m2")).toMatchObject({ mensaje: expect.stringContaining("la superficie") as string });
  expect(de("mostrar", 503)).toMatchObject({ titulo: "No pudimos comprobar los datos.", repetible: true });
  expect(de("ocultar", 503)).toMatchObject({ repetible: true });
  expect(de("ocultar", 422, "no_se_puede_ocultar")).toMatchObject({ mensaje: expect.stringContaining("ya no admite") as string });
  expect(de("ocultar", 409)).toEqual({ tipo: "conflicto" });
});

test("la acción del servidor comprueba el motivo y la acción antes de pedir nada", async () => {
  const oferta = { id: OFERTA.id, version: 4 };
  expect(await cambiarVisibilidad("la-aurora", oferta, "ocultar", " ... ", id(9))).toMatchObject({ campo: "motivo" });
  expect(await cambiarVisibilidad("la-aurora", oferta, "borrar" as "ocultar", "Sí", id(9))).toMatchObject({
    mensaje: "Esa acción no existe.",
  });
});

const ventana = (accion: Parameters<typeof respuestaDe>[0], cambios: Partial<Oferta> = {}) =>
  renderToStaticMarkup(
    <VentanaDeVisibilidad
      accion={accion}
      contexto={{ slug: "la-aurora", oferta: { ...OFERTA, ...cambios }, nombre: "Campo La Aurora", encargado: true }}
      envio={{ intentos: () => ({ para: () => ({ clave: "k" }), cerrar: () => undefined }) as never, alResponder: () => undefined, alDudar: () => undefined }}
      alCerrar={() => undefined}
    />,
  );

test("todas piden motivo y solo retirar pide además una confirmación", () => {
  for (const accion of ["ocultar", "mostrar", "proteger_ubicacion"] as const) {
    const html = ventana(accion);
    expect(html).toContain("<textarea");
    expect(html).not.toContain('type="checkbox"');
  }
  const retirar = ventana("retirar");
  expect(retirar).toContain("Entiendo que no la voy a poder volver a mostrar.");
  expect(retirar).toMatch(/<button type="submit"[^>]*disabled=""/);
  const descartar = ventana("retirar", { visibilidad: "borrador" });
  expect(descartar).toContain("Descartar el borrador");
  expect(descartar).not.toContain('type="checkbox"');
  expect(ventana("ocultar", { disponibilidad: "vendida" })).toContain("después no se puede volver a mostrar");
});

const FICHA: Ficha = {
  referencia: "la-014",
  agencia: "La Aurora Propiedades",
  contacto: "Oficina",
  url: "https://inmorural.localhost/la-aurora/la-014",
  operacion: "venta",
  tipo: "campo",
  titulo: "Campo La Aurora",
  zona: "Paraje La Porteña",
  precio: { modo: "consultar" },
  imagenes: [],
  estado: "disponible",
};
const PUNTO = { type: "Point" as const, coordinates: [-63.684, -31.951] as [number, number] };
const ENTRADA = { type: "Point" as const, coordinates: [-63.6842, -31.9521] as [number, number] };

test("la ficha muestra la exacta autorizada, y la entrada solo si viene", () => {
  const html = (ubicacion?: Ficha["ubicacion"]) =>
    renderToStaticMarkup(<FichaPublica ficha={{ ...FICHA, ...(ubicacion && { ubicacion }) }} />);
  const sola = html({ precision: "exacta", punto: PUNTO });
  expect(sola).toContain("Ubicación exacta, autorizada por el propietario.");
  expect(sola).toContain("consultá a la inmobiliaria");
  expect(sola).not.toContain("Copiar coordenadas");
  const conEntrada = html({ precision: "exacta", punto: PUNTO, llegada: ENTRADA });
  expect(conEntrada).toContain("-31.95210, -63.68420");
  expect(conEntrada).toContain("Copiar coordenadas");
  expect(html({ precision: "zona", punto: PUNTO })).not.toContain("exacta");
  expect(html()).not.toContain("exacta");
  expect(coordenadasDe([-63.6842, -31.9521])).toBe("-31.95210, -63.68420");
});

test("la revisión de una exacta dice si se va a ver la entrada y no manda el punto privado", () => {
  const lugar = {
    precision: "exacta",
    punto_privado: { type: "Point", coordinates: [-63.111, -31.222] },
    punto_publico: PUNTO,
    entrada: ENTRADA,
    permitir_llegada: false,
    confirmar_entrada: true,
  } as Lugar;
  const html = (cambios: Partial<Lugar> = {}, faltantes: string[] | null = []) =>
    renderToStaticMarkup(
      <EnRevision
        lugar={{ ...lugar, ...cambios } as Lugar}
        paraje="La Porteña"
        enlace="/u"
        faltantes={faltantes ?? undefined}
      />,
    );
  expect(html()).toContain("exacta, con permiso del propietario");
  expect(html()).toContain("El punto privado y la entrada no se publican.");
  expect(html({ permitir_llegada: true })).toContain("La entrada sí.");
  expect(html({ permitir_llegada: true })).not.toContain("63.111");
  // El permiso se afirma solo si está vigente.
  const vencida = html({ permitir_llegada: true }, ["permiso_precision"]);
  expect(vencida).toContain("exacta, sin permiso vigente del propietario");
  expect(vencida).toContain("Así no se ve en el sitio.");
  expect(vencida).not.toContain("con permiso del propietario");
  expect(html({}, null)).toContain("No pudimos comprobar el permiso del propietario");
});
