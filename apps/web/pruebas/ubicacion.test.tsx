import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { conectar } from "../cartera/api";
import { Pasos } from "../cartera/Pasos";
import { antesDePublicar } from "../revision/datos";
import { guardar, ubicacionDe } from "../ubicacion/api";
import {
  demasiadoCerca,
  diferencias,
  errorDe,
  leerCoordenada,
  type Lugar,
  lugarDe,
  marcasDe,
  metros,
  puntoDe,
} from "../ubicacion/datos";
import { EnRevision } from "../ubicacion/EnRevision";
import { type Props, Ubicacion } from "../ubicacion/Ubicacion";

vi.mock("next/navigation", () => ({ useRouter: () => ({ refresh: () => undefined, push: () => undefined }) }));
vi.mock("@clerk/nextjs/server", () => ({ auth: async () => ({ getToken: async () => null }) }));
vi.mock("next/cache", () => ({ revalidatePath: () => undefined }));

const OFERTA = "0f1e2d3c-0000-4000-8000-000000000001";
const REVISION = "0f1e2d3c-0000-4000-8000-000000000003";
const punto = (x: number, y: number) => ({ type: "Point" as const, coordinates: [x, y] as [number, number] });
const LUGAR = {
  precision: "paraje",
  punto_privado: punto(-59.14559, -37.39061),
  punto_publico: punto(-59.16706, -37.37714),
  entrada: punto(-59.13972, -37.39402),
  permitir_llegada: false,
  confirmar_entrada: true,
} as Lugar;
const VACIO = { precision: "zona", permitir_llegada: false, confirmar_entrada: false } as Lugar;
const CERCA = { ...LUGAR, punto_publico: punto(-59.142, -37.388) } as Lugar;

const falsa = (...respuestas: Response[]) => {
  const pedidos: Request[] = [];
  const pedir = vi.fn<typeof fetch>(async (entrada) => {
    pedidos.push(entrada as Request);
    return respuestas[pedidos.length - 1] ?? Response.error();
  });
  return { api: conectar("https://api.test", "t", "agencia", pedir), pedidos };
};
const respuesta = (lugar: Lugar, version: number) =>
  Response.json({ revision_id: REVISION, lugar, version_oferta: version });

const PROPS: Props = {
  slug: "algarrobos",
  perfil: "encargado",
  oferta: { id: OFERTA, version: 4, referencia: "la-014" },
  revision: { id: REVISION, estado: "borrador" },
  cerrada: false,
  publicada: false,
  titulo: "Campo La Aurora",
  paraje: "Paraje La Porteña",
  lugar: LUGAR,
};
const pantalla = (cambios: Partial<Props> = {}) => renderToStaticMarkup(<Ubicacion {...PROPS} {...cambios} />);

test("lee coordenadas con coma o punto y rechaza lo que no es una", () => {
  expect(leerCoordenada("-37,32", 90)).toBe(-37.32);
  expect(leerCoordenada(" −59.13 ", 180)).toBe(-59.13);
  expect(leerCoordenada("-91", 90)).toBeNull();
  expect(leerCoordenada("37° 19' S", 90)).toBeNull();
  expect(leerCoordenada("1e2", 180)).toBeNull();
  expect(puntoDe({ latitud: "", longitud: "" })).toBeUndefined();
  expect(puntoDe({ latitud: "-37,3", longitud: "" })).toBeNull();
});

test("lo que se lee de la API se manda igual, y a medio escribir no se manda", () => {
  expect(lugarDe(marcasDe(LUGAR))).toEqual({ lugar: LUGAR });
  expect(lugarDe(marcasDe(VACIO))).toEqual({ lugar: VACIO });
  const marcas = marcasDe(VACIO);
  marcas.escrito.entrada = { latitud: "-37,3", longitud: "" };
  expect(lugarDe(marcas)).toEqual({ errores: ["entrada"] });
  // Sin entrada no hay nada que confirmar.
  expect(lugarDe({ ...marcasDe(VACIO), confirmada: true })).toMatchObject({ lugar: { confirmar_entrada: false } });
});

test("mide como la base y avisa de qué punto está cerca la zona", () => {
  // ST_Distance(geography) da 1109,84 y 886,37 m.
  expect(metros([-59.13, -37.32], [-59.13, -37.33])).toBeCloseTo(1109.84, 1);
  expect(metros([-59.13, -37.32], [-59.14, -37.32])).toBeCloseTo(886.37, 1);
  expect(demasiadoCerca(marcasDe(LUGAR))).toBeUndefined();
  expect(demasiadoCerca(marcasDe(CERCA))?.de).toBe("privado");
  expect(demasiadoCerca(marcasDe({ ...LUGAR, punto_publico: LUGAR.entrada } as Lugar))).toEqual({ de: "entrada", metros: 0 });
});

test("guarda con la clave y la versión", async () => {
  const { api, pedidos } = falsa(respuesta(LUGAR, 5));
  expect(await guardar(api, { id: OFERTA, version: 4 }, REVISION, LUGAR, "k1", true)).toEqual({
    tipo: "guardada",
    version: 5,
    lugar: LUGAR,
  });
  expect(pedidos[0]?.method).toBe("PUT");
  expect(pedidos[0]?.url).toBe(`https://api.test/api/v1/agencias/agencia/ofertas/${OFERTA}/revisiones/${REVISION}/lugar`);
  expect(pedidos[0]?.headers.get("idempotency-key")).toBe("k1");
  expect(pedidos[0]?.headers.get("x-version-esperada")).toBe("4");
  expect(await pedidos[0]?.json()).toEqual(LUGAR);
});

test("quien no es encargado corre la zona sin pedir la confirmación, y no la pierde", async () => {
  const { api, pedidos } = falsa(respuesta(LUGAR, 5), Response.json({ version_actual: 5 }, { status: 409 }), respuesta(LUGAR, 5));
  const oferta = { id: OFERTA, version: 4 };
  expect(await guardar(api, oferta, REVISION, LUGAR, "k1", false)).toEqual({ tipo: "guardada", version: 5, lugar: LUGAR });
  expect(await pedidos[0]?.json()).toEqual({ ...LUGAR, confirmar_entrada: false });
  // Un reintento de lo ya guardado no se muestra como un cambio de otra persona.
  expect(await guardar(api, oferta, REVISION, LUGAR, "k2", false)).toMatchObject({ tipo: "guardada", version: 5 });
});

test("si otra persona guardó primero, trae lo suyo; si era lo mismo, queda guardada", async () => {
  const choque = () => Response.json({ version_actual: 6 }, { status: 409 });
  const { api, pedidos } = falsa(choque(), respuesta(VACIO, 6), choque(), respuesta(LUGAR, 6));
  const oferta = { id: OFERTA, version: 4 };
  expect(await guardar(api, oferta, REVISION, LUGAR, "k1", true)).toEqual({ tipo: "conflicto", version: 6, lugar: VACIO });
  expect(pedidos[1]?.url).toContain("/ubicacion");
  expect(await guardar(api, oferta, REVISION, LUGAR, "k2", true)).toMatchObject({ tipo: "guardada", version: 6 });
});

test("cada rechazo dice qué hacer", async () => {
  const { api } = falsa(
    Response.json({}, { status: 403 }),
    Response.json({ campos: ["zona_cercana"] }, { status: 422 }),
    Response.json({}, { status: 503 }),
    Response.json({}, { status: 404 }),
  );
  const oferta = { id: OFERTA, version: 4 };
  const mandar = () => guardar(api, oferta, REVISION, LUGAR, "k", true);
  expect(await mandar()).toEqual({ tipo: "error", mensaje: "Tu perfil no puede guardar este cambio." });
  expect(await mandar()).toMatchObject({ mensaje: expect.stringContaining("menos de 1 km") });
  expect(await mandar()).toMatchObject({ repetible: true });
  await expect(ubicacionDe(api, OFERTA, REVISION)).rejects.toThrow();
  expect(errorDe(422, ["entrada_respaldada"])).toMatchObject({ mensaje: expect.stringContaining("no se puede mover") });
});

test("la comparación muestra distancias, no coordenadas", () => {
  const otra = { ...LUGAR, punto_publico: undefined, entrada: punto(-59.14172, -37.39402) } as unknown as Lugar;
  const filas = diferencias(marcasDe(otra), marcasDe(LUGAR));
  expect(filas).toEqual([
    { campo: "Zona para el público", guardado: "Sin marcar", mio: "Marcada" },
    { campo: "Entrada", guardado: "A 177 m de la tuya", mio: "Marcada" },
  ]);
  expect(diferencias(marcasDe(LUGAR), marcasDe(LUGAR))).toEqual([]);
});

test("el encargado marca los puntos, confirma la entrada y guarda", () => {
  const html = pantalla();
  expect(html).toContain("Guardar ubicación");
  expect(html).toContain("Tocá el mapa para mover: punto privado");
  expect(html).toContain('value="-37,39061"');
  expect(html).toContain("Verifiqué que se entra por acá");
  expect(html).toContain("aproximada, por paraje");
  expect(html).not.toContain("Exacta");
  expect(html).toContain("Instituto Geográfico Nacional · OpenStreetMap");
});

test("quien no es encargado propone la entrada y no la confirma", () => {
  for (const perfil of ["vendedor", "colaborador"] as const) {
    const html = pantalla({ perfil, lugar: { ...LUGAR, confirmar_entrada: false } as Lugar });
    expect(html).toContain("Guardar ubicación");
    expect(html).toContain("La confirma el encargado");
    expect(html).not.toContain("Verifiqué");
  }
});

test("con la zona cerca no se puede guardar", () => {
  const html = pantalla({ lugar: CERCA });
  expect(html).toMatch(/Está a \d+ m del punto privado/);
  expect(html).toMatch(/<button[^>]*disabled=""[^>]*>(?:(?!<\/button>).)*Guardar ubicación/);
});

test("lo que no es un borrador se mira y no se cambia", () => {
  const casos: [Partial<Props>, string][] = [
    [{ revision: { id: REVISION, estado: "en_revision" } }, "Está en revisión"],
    [{ revision: { id: REVISION, estado: "aprobada" } }, "Es la versión publicada"],
    [{ revision: { id: REVISION, estado: "rechazada" } }, "La devolvieron"],
    [{ cerrada: true }, "Ya no se puede cambiar"],
    [{ lugar: { ...LUGAR, precision: "exacta" } as Lugar }, "Es una ubicación exacta"],
  ];
  for (const [cambios, titulo] of casos) {
    const html = pantalla(cambios);
    expect(html).toContain(titulo);
    expect(html).not.toContain("Guardar ubicación");
    expect(html).not.toContain("Tocá el mapa");
  }
});

test.each([true, false])("una ubicación exacta explica la llegada pública habilitada=%s", (permitir_llegada) => {
  const html = pantalla({ lugar: { ...LUGAR, precision: "exacta", permitir_llegada } });
  expect(html).toContain("Ubicación que ve el visitante");
  expect(html).toContain(permitir_llegada
    ? "Con permiso vigente, el visitante también puede ver la entrada como punto de llegada."
    : "La entrada no se muestra al visitante.");
  expect(html).toContain("La entrada confirmada es obligatoria");
  expect(html).not.toContain("El punto privado y la entrada son opcionales");
  expect(html).not.toContain("Solo la ve el equipo");
  expect(html).not.toContain("El borde de lo que se vende. Solo lo ve el equipo");
  expect(html).not.toContain("Tocá el mapa");
});

test("una copia pide volver a confirmar la entrada", () => {
  const copia = { publicada: true, lugar: { ...LUGAR, confirmar_entrada: false } as Lugar };
  expect(pantalla(copia)).toContain("Copiada de la versión publicada");
  expect(pantalla({ ...copia, lugar: LUGAR })).not.toContain("Copiada");
});

test("la revisión muestra lo que ve el visitante y no manda lo privado al navegador", () => {
  const html = renderToStaticMarkup(<EnRevision lugar={LUGAR} paraje="Paraje La Porteña" enlace="/u" faltantes={[]} />);
  expect(html).toContain("aproximada, por paraje");
  expect(html).not.toMatch(/59[.,]14559|59[.,]13972/);
  const sin = renderToStaticMarkup(<EnRevision lugar={VACIO} paraje="Paraje La Porteña" enlace="/u" faltantes={[]} />);
  expect(sin).toContain("Solo el nombre");
  const filas = (faltantes: string[], zona?: boolean) =>
    antesDePublicar(faltantes, undefined, zona).map((f) => [f.texto, f.estado]);
  expect(filas([], true)).toContainEqual(["Zona en el mapa", "Lista"]);
  expect(filas([], false)).toContainEqual(["Zona en el mapa (opcional)", "Sin marcar"]);
  expect(filas(["permiso_precision"])).toContainEqual(["Ubicación", "Sin permiso vigente"]);
});

test("«Ubicación» se abre desde las secciones de una propiedad guardada", () => {
  const guardada = renderToStaticMarkup(<Pasos actual="Datos" base="/panel/a/propiedad/la-014" cambiado={false} />);
  expect(guardada).toContain('href="/panel/a/propiedad/la-014/ubicacion"');
  expect(guardada).toContain('href="/panel/a/propiedad/la-014/revision"');
  expect(renderToStaticMarkup(<Pasos actual="Datos" base={undefined} cambiado={false} />)).not.toContain("href");
});

test("al marcar se puede ver el satélite y agrandar el mapa", () => {
  const html = pantalla();
  expect(html).toContain("Ver satélite");
  expect(html).toContain("Pantalla completa");
});
