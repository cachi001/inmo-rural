import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { conectar } from "../cartera/api";
import { filtrar } from "../cartera/Cartera";
import { Editor } from "../cartera/Editor";
import { armarEdicion, CAMPOS_VACIOS, camposDe, datosDe, extrasDe, filaDe, LOTEO_NUEVO, type Oferta } from "../cartera/ficha";
import { cargar } from "../cartera/guardado";
import { antesDePublicar } from "../revision/datos";
import { type Props as PropsDeRevision, Revision } from "../revision/Revision";
import { guardar } from "../ubicacion/api";
import {
  contornoDe,
  dichoDelTrazo,
  medida,
  medir,
  mismoTrazo,
  type Parcela,
  problemaDe,
  SIN_TRAZO,
  type Trazo,
  trazoDe,
} from "../ubicacion/contorno";
import { diferencias, type Lugar, marcasDe, type Par } from "../ubicacion/datos";
import { FraccionEnRevision } from "../ubicacion/Partes";
import { type Props, Ubicacion } from "../ubicacion/Ubicacion";

vi.mock("next/navigation", () => ({ useRouter: () => ({ refresh: () => undefined, push: () => undefined }) }));
vi.mock("@clerk/nextjs/server", () => ({ auth: async () => ({ getToken: async () => null }) }));
vi.mock("next/cache", () => ({ revalidatePath: () => undefined }));

const OFERTA = "0f1e2d3c-0000-4000-8000-000000000001";
const REVISION = "0f1e2d3c-0000-4000-8000-000000000003";
const LOTEO = "0f1e2d3c-0000-4000-8000-000000000009";
const LUGAR = {
  precision: "paraje",
  punto_privado: { type: "Point", coordinates: [-59.14559, -37.39061] },
  permitir_llegada: false,
  confirmar_entrada: false,
} as Lugar;
const ESQUINAS: Par[] = [
  [-59.146, -37.391],
  [-59.145, -37.391],
  [-59.145, -37.39],
  [-59.146, -37.39],
];
const parcela = (esquinas: readonly Par[] | undefined, confirmar_fraccion = false): Parcela =>
  ({
    ...(esquinas && { contorno: { type: "MultiPolygon", coordinates: [[[...esquinas, esquinas[0]]]] }, fuente: "manual" }),
    confirmar_fraccion,
  }) as unknown as Parcela;
const cerrado = (vertices: readonly Par[]): Trazo => ({ vertices, cerrado: true, fuente: "manual" });

const falsa = (...respuestas: (Response | Error)[]) => {
  const pedidos: Request[] = [];
  const pedir = vi.fn<typeof fetch>(async (entrada) => {
    pedidos.push(entrada as Request);
    const respuesta = respuestas[pedidos.length - 1] ?? Response.error();
    if (respuesta instanceof Error) throw respuesta;
    return respuesta;
  });
  return { api: conectar("https://api.test", "t", "agencia", pedir), pedidos };
};
const respuesta = (version: number, suya?: Parcela) =>
  Response.json({ revision_id: REVISION, lugar: LUGAR, version_oferta: version, ...(suya && { parcela: suya }) });

// Contorno -------------------------------------------------------------------------------

test("lo que se lee de la API se manda igual, y abierto no se manda", () => {
  const leida = parcela(ESQUINAS);
  expect(contornoDe(trazoDe(leida))).toEqual(leida.contorno);
  expect(contornoDe({ vertices: ESQUINAS, cerrado: false, fuente: "manual" })).toBeUndefined();
  expect(trazoDe(undefined)).toBe(SIN_TRAZO);
});

test("un contorno de varias partes se conserva entero y usa la medida de la API", () => {
  const partes = {
    contorno: { type: "MultiPolygon", coordinates: [[[...ESQUINAS, ESQUINAS[0]]], [[...ESQUINAS, ESQUINAS[0]]]] },
    fuente: "arba",
    confirmar_fraccion: false,
  } as unknown as Parcela;
  const trazo = trazoDe(partes, "361000.0000");
  expect(contornoDe(trazo)).toEqual(partes.contorno);
  expect(dichoDelTrazo(trazo)).toBe("36,1 ha");
  expect(problemaDe(trazo)).toBeUndefined();
});

test("mide el dibujo como la base", () => {
  // ST_Area(geography) del mismo cuadrado.
  const m2 = medir(cerrado(ESQUINAS)) ?? 0;
  expect(m2 / AREA_DE_POSTGIS).toBeCloseTo(1, 4);
  expect(medida(3022.4)).toBe("3.022 m²");
  expect(medida(361_000)).toBe("36,1 ha");
});
const AREA_DE_POSTGIS = 9828.2087;

test("avisa del borde que se cruza y del que no encierra nada", () => {
  const [a, b, c, d] = ESQUINAS as [Par, Par, Par, Par];
  expect(problemaDe(cerrado(ESQUINAS))).toBeUndefined();
  expect(problemaDe(cerrado([a, c, b, d]))).toBe("cruza");
  expect(problemaDe(cerrado([a, b, [-59.1455, -37.391]]))).toBe("chico");
  // Mientras está abierto no se marca nada.
  expect(problemaDe({ vertices: [a, c, b, d], cerrado: false, fuente: "manual" })).toBeUndefined();
});

test("el mismo contorno se reconoce desde otra esquina o en el otro sentido", () => {
  const [a, b, c, d] = ESQUINAS as [Par, Par, Par, Par];
  expect(mismoTrazo(cerrado(ESQUINAS), cerrado([c, d, a, b]))).toBe(true);
  expect(mismoTrazo(cerrado(ESQUINAS), cerrado([b, a, d, c]))).toBe(true);
  expect(mismoTrazo(cerrado(ESQUINAS), cerrado([a, b, c]))).toBe(false);
  expect(mismoTrazo(SIN_TRAZO, cerrado(ESQUINAS))).toBe(false);
});

test("la comparación con otra persona nombra el contorno y la fracción sin coordenadas", () => {
  const filas = diferencias(marcasDe(LUGAR), marcasDe(LUGAR, parcela(ESQUINAS, true)));
  expect(filas).toEqual([
    { campo: "Contorno", guardado: "Sin dibujo", mio: expect.stringMatching(/^9\.8\d\d m²$/) },
    { campo: "Fracción que se vende", guardado: "Sin confirmar", mio: "Confirmada" },
  ]);
});

// Guardar --------------------------------------------------------------------------------

const oferta = { id: OFERTA, version: 4 };

test("la parcela va en otro pedido, con su clave y sobre la versión que dejaron los puntos", async () => {
  const mia = parcela(ESQUINAS, true);
  const { api, pedidos } = falsa(respuesta(5), respuesta(6, mia));
  const r = await guardar(api, oferta, REVISION, LUGAR, "k1", true, { datos: mia, clave: "k2" });
  expect(r).toEqual({ tipo: "guardada", version: 6, lugar: LUGAR, parcela: mia });
  expect(pedidos[1]?.url).toContain("/parcela");
  expect(pedidos.map((p) => p.headers.get("idempotency-key"))).toEqual(["k1", "k2"]);
  expect(pedidos.map((p) => p.headers.get("x-version-esperada"))).toEqual(["4", "5"]);
  expect(await pedidos[1]?.json()).toEqual(mia);
});

test("quien no es encargado nunca pide confirmar la fracción", async () => {
  const { api, pedidos } = falsa(respuesta(5), respuesta(6, parcela(ESQUINAS)));
  await guardar(api, oferta, REVISION, LUGAR, "k1", false, { datos: parcela(ESQUINAS, true), clave: "k2" });
  expect(await pedidos[1]?.json()).toMatchObject({ confirmar_fraccion: false });
});

test("si falla la parcela, avisa que los puntos ya se guardaron", async () => {
  const mia = { datos: parcela(ESQUINAS), clave: "k2" };
  const rechazo = falsa(respuesta(5), Response.json({ campos: ["contorno_invalido"] }, { status: 422 }));
  expect(await guardar(rechazo.api, oferta, REVISION, LUGAR, "k1", true, mia)).toMatchObject({
    tipo: "error",
    mensaje: expect.stringContaining("se cruza"),
    avance: { version: 5 },
  });
  const corte = falsa(respuesta(5), new TypeError("corte"));
  expect(await guardar(corte.api, oferta, REVISION, LUGAR, "k1", true, mia)).toMatchObject({
    repetible: true,
    avance: { version: 5 },
  });
});

test("ante un 409 de la parcela distingue lo propio de lo ajeno", async () => {
  const choque = () => Response.json({ version_actual: 7 }, { status: 409 });
  const mia = { datos: parcela(ESQUINAS, true), clave: "k2" };
  const propio = falsa(respuesta(5), choque(), respuesta(7, parcela(ESQUINAS, true)));
  expect(await guardar(propio.api, oferta, REVISION, LUGAR, "k1", true, mia)).toMatchObject({ tipo: "guardada", version: 7 });
  const ajeno = falsa(respuesta(5), choque(), respuesta(7));
  expect(await guardar(ajeno.api, oferta, REVISION, LUGAR, "k1", true, mia)).toMatchObject({ tipo: "conflicto", version: 7 });
});

// Pantalla de Ubicación ------------------------------------------------------------------

const PROPS: Props = {
  slug: "algarrobos",
  perfil: "encargado",
  oferta: { id: OFERTA, version: 4, referencia: "la-021" },
  revision: { id: REVISION, estado: "borrador" },
  cerrada: false,
  publicada: false,
  titulo: "Lote 7",
  paraje: "Paraje La Porteña",
  lugar: LUGAR,
  parcela: parcela(ESQUINAS),
  lote: { loteo: "Los Sauces", numero: "7", ofrecida: "9800.0000" },
};
const pantalla = (cambios: Partial<Props> = {}) => renderToStaticMarkup(<Ubicacion {...PROPS} {...cambios} />);
const casilla = (html: string) => /<label class="[^"]*fraccion[^"]*">.*?<\/label>/.exec(html)?.[0] ?? "";
const boton = (html: string, texto: string) => new RegExp(`<button[^>]*>(?:(?!</button>).)*${texto}`).exec(html)?.[0] ?? "";

test("el encargado confirma la fracción con la superficie ofrecida, no con la del dibujo", () => {
  const html = pantalla();
  expect(html).toContain("7 · Loteo Los Sauces");
  expect(html).toContain("Confirmo que se vende esta fracción, de 9.800 m²");
  expect(html).toContain("Se publica esa medida, no la del dibujo.");
  expect(html).toContain("El contorno no se publica.");
  expect(casilla(html)).not.toContain("disabled");
  expect(boton(html, "Borrar contorno")).not.toBe("");
  expect(pantalla({ conPermiso: true })).toContain("hay que pedírselo de nuevo");
});

test("se confirma sin dibujo, pero no sin superficie ni con el borde cruzado", () => {
  const sinDibujo = pantalla({ parcela: undefined });
  expect(casilla(sinDibujo)).toContain("Se puede confirmar sin dibujar");
  expect(casilla(sinDibujo)).not.toContain("disabled");
  expect(casilla(pantalla({ lote: { ofrecida: undefined } }))).toMatch(/disabled.*Primero cargá la superficie/);
  const [a, b, c, d] = ESQUINAS as [Par, Par, Par, Par];
  const cruzado = pantalla({ parcela: parcela([a, c, b, d]) });
  expect(cruzado).toContain("El borde se cruza consigo mismo");
  expect(casilla(cruzado)).toContain("disabled");
  expect(boton(cruzado, "Guardar ubicación")).toContain('disabled=""');
});

test("los demás dibujan y no confirman", () => {
  for (const perfil of ["vendedor", "colaborador"] as const) {
    const html = pantalla({ perfil });
    expect(html).toContain("La confirma el encargado. Si cambia el contorno");
    expect(casilla(html)).toBe("");
    expect(html).toContain("Guardar ubicación");
  }
});

test("un campo lleva contorno, no fracción; lo enviado no se dibuja", () => {
  const campo = { ...PROPS };
  delete campo.lote;
  const html = renderToStaticMarkup(<Ubicacion {...campo} superficie="0,98 ha" />);
  expect(html).not.toContain("Fracción que se vende");
  expect(html).toContain("Se publica la ofrecida. La del dibujo es solo para controlar.");
  expect(html).toContain("0,98 ha");
  const enviada = pantalla({ revision: { id: REVISION, estado: "en_revision" } });
  expect(enviada).not.toContain("Borrar contorno");
  expect(casilla(enviada)).toBe("");
});

test("una copia pide volver a confirmar la fracción", () => {
  expect(pantalla({ publicada: true })).toContain("Volvé a confirmar la fracción si sigue siendo la misma");
  expect(pantalla({ publicada: true, parcela: parcela(ESQUINAS, true) })).not.toContain("Copiada");
});

// Revisión -------------------------------------------------------------------------------

const REVISAR: PropsDeRevision = {
  slug: "algarrobos",
  perfil: "encargado",
  oferta: { id: OFERTA, version: 4, referencia: "la-021" },
  revision: { id: REVISION, estado: "borrador" },
  titulo: "Lote 7",
  subtitulo: "Lote 7 · borrador",
  faltantes: ["fraccion_confirmada"],
  lote: true,
  datos: null,
  historial: null,
};
const revisar = (cambios: Partial<PropsDeRevision> = {}) => renderToStaticMarkup(<Revision {...REVISAR} {...cambios} />);

test("primero la fracción y después el permiso", () => {
  const falta = revisar();
  expect(falta).toContain("Falta confirmar la fracción");
  expect(falta).toContain('href="/panel/algarrobos/propiedad/la-021/ubicacion?corregir=fraccion"');
  expect(falta).toContain("Se da después de confirmar la fracción");
  expect(falta).not.toContain("Guardar permiso");
  expect(falta).not.toContain("Completar datos");
  const lista = revisar({ faltantes: [] });
  expect(lista).toContain("Guardar permiso");
  expect(lista).not.toContain("Falta confirmar");
});

test("el vendedor sabe quién la confirma, y lo que falta en Datos se pide aparte", () => {
  const html = revisar({ perfil: "vendedor", faltantes: ["precio_pendiente", "fraccion_confirmada"] });
  expect(html).toContain("La confirma el encargado en Ubicación");
  expect(html).toContain("editar?corregir=precio");
  expect(html).not.toContain("Ir a Ubicación");
});

test("«Antes de publicar» muestra la fracción siempre que sea un lote", () => {
  const textos = (lote: boolean) => antesDePublicar([], undefined, undefined, lote).map((f) => f.texto);
  expect(textos(true)).toContain("Fracción confirmada");
  expect(textos(false)).not.toContain("Fracción confirmada");
});

const enRevision = (precision: "paraje" | "exacta") =>
  renderToStaticMarkup(
    <FraccionEnRevision
      lote={{ ofrecida: "9800.0000" }}
      dibujo={dichoDelTrazo(cerrado(ESQUINAS))}
      confirmada
      enlace="/u"
      precision={precision}
    />,
  );

test("en la revisión el contorno es solo una medida", () => {
  const html = enRevision("paraje");
  expect(html).toContain("Confirmada");
  expect(html).toContain("El contorno no se publica.");
  expect(html).not.toMatch(/59[.,]14/);
});

test("de una exacta se avisa que el contorno sale en el recorrido 3D", () => {
  const exacta = pantalla({ lugar: { ...LUGAR, precision: "exacta" } });
  for (const html of [enRevision("exacta"), exacta]) {
    expect(html).toContain("El contorno se publica en el recorrido 3D mientras el permiso del propietario esté vigente.");
    expect(html).not.toContain("El contorno no se publica.");
  }
  expect(enRevision("exacta")).not.toMatch(/59[.,]14/);
});

// Loteo ----------------------------------------------------------------------------------

const DEL_LOTEO: Oferta = {
  id: OFERTA,
  inmueble_id: "0f1e2d3c-0000-4000-8000-000000000002",
  referencia: "la-021",
  operacion: "venta",
  version: 2,
  disponibilidad: "disponible",
  visibilidad: "borrador",
  version_comercial: 0,
  resumen: { tipo: "lote", titulo: "Lote 7", zona: "La Porteña", ofrecida_m2: "3000.0000", loteo: "Los Sauces", numero_lote: "7" },
};
const LOTE = { ...CAMPOS_VACIOS, referencia: "LA-021", tipo: "lote" as const, loteo: LOTEO, numero_lote: " 7 ", ofrecida: "3.000" };
const CLAVES = { loteo: "k0", bien: "k1", oferta: "k2", borrador: "k3" };

test("un lote se carga y se muestra en metros cuadrados", () => {
  expect(armarEdicion(LOTE, extrasDe(undefined))).toMatchObject({ edicion: { ofrecida_m2: "3000.0000" } });
  expect(camposDe(DEL_LOTEO, "lote", { ofrecida_m2: "3000.0000" } as never).ofrecida).toBe("3.000");
  expect(datosDe(DEL_LOTEO, "lote", undefined)).toEqual(expect.arrayContaining([["Loteo", "Los Sauces"], ["Número de lote", "7"]]));
});

test("la cartera dice a qué loteo pertenece y lo busca", () => {
  const fila = filaDe(DEL_LOTEO);
  expect(fila).toMatchObject({ loteo: "Loteo Los Sauces, lote 7", superficie: "3.000 m²" });
  expect(filtrar([fila], { texto: "sauces", tipo: "", estado: undefined })).toHaveLength(1);
});

test("el lote se carga dentro del loteo elegido", async () => {
  const { api, pedidos } = falsa(
    Response.json({ id: "bien" }, { status: 201 }),
    Response.json(DEL_LOTEO, { status: 201 }),
    Response.json({}),
  );
  expect(await cargar(api, LOTE, CLAVES)).toMatchObject({ tipo: "guardado" });
  expect(await pedidos[0]?.json()).toMatchObject({ tipo: "lote", conjunto_id: LOTEO, numero_lote: "7" });
});

test("un loteo nuevo se carga primero; si ya existía, se usa", async () => {
  const nuevo = { ...LOTE, loteo: LOTEO_NUEVO, loteo_nombre: "Altos del Arroyo" };
  const { api, pedidos } = falsa(
    Response.json({}, { status: 409 }),
    Response.json({ items: [{ id: LOTEO, codigo: "Altos del Arroyo", tipo: "loteo" }] }),
    Response.json({ id: "bien" }, { status: 201 }),
    Response.json(DEL_LOTEO, { status: 201 }),
    Response.json({}),
  );
  expect(await cargar(api, nuevo, CLAVES)).toMatchObject({ tipo: "guardado" });
  expect(pedidos[0]?.headers.get("idempotency-key")).toBe("k0");
  expect(await pedidos[0]?.json()).toMatchObject({ codigo: "Altos del Arroyo", tipo: "loteo" });
  expect(await pedidos[2]?.json()).toMatchObject({ conjunto_id: LOTEO });
});

test("distingue el número repetido de la referencia repetida", async () => {
  const choque = () => Response.json({}, { status: 409 });
  const numero = falsa(choque(), Response.json({ items: [] }));
  expect(await cargar(numero.api, LOTE, CLAVES)).toMatchObject({
    tipo: "invalido",
    errores: { numero_lote: expect.stringContaining("Ya hay un lote 7") },
  });
  const referencia = falsa(choque(), Response.json({ items: [{ id: "b", tipo: "lote" }] }), Response.json({ items: [DEL_LOTEO] }));
  expect(await cargar(referencia.api, LOTE, CLAVES)).toMatchObject({ mensaje: expect.stringContaining("LA-021") });
  // Quedó a medias con otro número: no se termina como si fuera este.
  const otro = falsa(
    choque(),
    Response.json({ items: [{ id: "b", tipo: "lote", conjunto_id: LOTEO, numero_lote: "9" }] }),
    Response.json({ items: [] }),
  );
  expect(await cargar(otro.api, LOTE, CLAVES)).toMatchObject({ mensaje: expect.stringContaining("el lote 9 de un loteo") });
});

test("faltan el nombre o el número: no se manda nada", async () => {
  const { api, pedidos } = falsa();
  const r = await cargar(api, { ...LOTE, loteo: LOTEO_NUEVO, numero_lote: "" }, CLAVES);
  expect(r).toMatchObject({ tipo: "invalido", errores: { loteo_nombre: expect.any(String), numero_lote: expect.any(String) } });
  expect(pedidos).toHaveLength(0);
});

test("el editor ofrece los loteos en el alta y después los deja fijos", () => {
  const alta = renderToStaticMarkup(
    <Editor slug="a" inicial={LOTE} extras={extrasDe(undefined)} loteos={[{ id: LOTEO, nombre: "Los Sauces" }]} />,
  );
  expect(alta).toContain("Parte de un loteo");
  expect(alta).toContain("Los Sauces</option>");
  expect(alta).toContain("+ Cargar un loteo nuevo");
  expect(alta).not.toContain("Superficie ofrecida (m²)");
  const edicion = renderToStaticMarkup(
    <Editor
      slug="a"
      inicial={camposDe(DEL_LOTEO, "lote", { ofrecida_m2: "3000.0000" } as never)}
      extras={extrasDe(undefined)}
      fraccionConfirmada
      oferta={{ id: OFERTA, version: 2 }}
    />,
  );
  expect(edicion).toContain("Superficie ofrecida (m²)");
  expect(edicion).toContain("No se cambian después de cargarlo.");
  expect(edicion).toContain("La fracción está confirmada con 3.000 m²");
  expect(edicion).not.toContain("Lote suelto");
  expect(renderToStaticMarkup(<Editor slug="a" inicial={CAMPOS_VACIOS} extras={extrasDe(undefined)} />)).not.toContain("Lote suelto");
});
