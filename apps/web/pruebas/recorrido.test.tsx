import { type NextFetchEvent, NextRequest } from "next/server";
import { renderToStaticMarkup } from "react-dom/server";
import { afterEach, expect, test, vi } from "vitest";

import PaginaDelRecorrido, { metadata } from "../app/(visor)/[slug]/[ref]/recorrido/page";
import { proxy } from "../proxy";
import type { Ficha } from "../publico/api";
import { fichaDe } from "../publico/disponible";
import { FichaPublica } from "../publico/Ficha";
import type { Recorrido } from "../recorrido/api";
import { teselasDelVisor } from "../recorrido/teselas";
import { alDejarLaPagina } from "../recorrido/ciclo";
import { DatosDeFicha } from "../recorrido/PanelDeFicha";
import { cajaDe, ESTADOS, ladosDe, limiteDe, nombreDeVista } from "../recorrido/datos";
import { claveDeEsri, CREDITOS, fondosDe, ORIGENES_DEL_RECORRIDO, referenciaPara, RELIEVE } from "../recorrido/fuentes";

vi.mock("@clerk/nextjs/server", () => ({ clerkMiddleware: () => () => new Response(null) }));
vi.mock("next/navigation", () => ({
  notFound: () => {
    throw new Error("no encontrada");
  },
}));

afterEach(() => {
  vi.restoreAllMocks();
  vi.unstubAllEnvs();
  vi.unstubAllGlobals();
});

// Inventada: no es una clave de nadie.
const CLAVE = "clave-inventada.123";
const LOTE = {
  type: "MultiPolygon" as const,
  coordinates: [[[[-59.2, -37.3], [-59.199, -37.3], [-59.199, -37.301], [-59.2, -37.3]]]],
};
const RECORRIDO: Recorrido = {
  referencia: "lote-1",
  agencia: "Ensayo Uno",
  titulo: "Lote 1 del loteo inventado",
  zona: "Paraje inventado",
  tipo: "lote",
  precio: { modo: "informado", importe: "25000.00", moneda: "USD", base: "total" },
  total: "25000.00",
  ofrecida_m2: "1200.0000",
  precision: "exacta",
  punto: { type: "Point", coordinates: [-59.1995, -37.3005] },
  contorno: LOTE,
  lotes: [
    {
      referencia: "lote-1",
      numero: "1",
      estado: "disponible",
      precio: { modo: "informado", importe: "25000.00", moneda: "USD", base: "total" },
      total: "25000.00",
      ofrecida_m2: "1200.0000",
      contorno: LOTE,
    },
    { referencia: "lote-2", numero: "2", estado: "reservada", contorno: LOTE },
    { referencia: "lote-3", numero: "3", estado: "vendida", contorno: LOTE },
  ],
};

const api = (respuesta: Recorrido | number) => {
  const pedidos: URL[] = [];
  vi.spyOn(globalThis, "fetch").mockImplementation(async (entrada) => {
    const url = new URL(entrada instanceof Request ? entrada.url : String(entrada));
    pedidos.push(url);
    return typeof respuesta === "number" ? Response.json({}, { status: respuesta }) : Response.json(respuesta);
  });
  return pedidos;
};
const pagina = async () =>
  renderToStaticMarkup((await PaginaDelRecorrido({ params: Promise.resolve({ slug: "uno", ref: "LOTE-1" }) })) as never);

test("la página pide el recorrido de esa ficha y lista los lotes con su estado", async () => {
  const pedidos = api(RECORRIDO);
  const salida = await pagina();
  expect(pedidos.map((u) => u.pathname)).toEqual(["/api/v1/publico/uno/ofertas/lote-1/recorrido"]);
  expect(salida).toContain('href="/uno/lote-1"');
  expect(salida).toContain("Volver a la ficha");
  for (const texto of ["Lote 1", "Lote 2", "Lote 3", "Disponible", "Reservado", "Vendido"]) expect(salida).toContain(texto);
  // El precio, solo de lo disponible.
  expect(salida.match(/USD 25\.000/g)?.length).toBeGreaterThan(0);
  expect(salida).toContain("aria-pressed=\"true\"");
  expect(metadata.robots).toEqual({ index: false });
});

test("una aproximada lo dice; una suelta no tiene lista", async () => {
  api({ ...RECORRIDO, precision: "zona", lotes: [] });
  const salida = await pagina();
  expect(salida).toContain("Zona aproximada");
  expect(salida).not.toContain("Lotes del loteo");
});

test("404 no encontrada, 410 retirada y una falla no se disfraza", async () => {
  api(404);
  await expect(pagina()).rejects.toThrow("no encontrada");
  vi.restoreAllMocks();
  api(410);
  expect(await pagina()).toContain("Esta propiedad ya no está publicada");
  vi.restoreAllMocks();
  api(503);
  await expect(pagina()).rejects.toThrow("La API no respondió");
});

test("la clave llega al navegador solo si está y tiene forma de clave", async () => {
  expect(claveDeEsri({})).toBeUndefined();
  expect(claveDeEsri({ ESRI_API_KEY: "  " })).toBeUndefined();
  expect(claveDeEsri({ ESRI_API_KEY: "con espacios" })).toBeUndefined();
  expect(claveDeEsri({ ESRI_API_KEY: ' "' })).toBeUndefined();
  expect(claveDeEsri({ ESRI_API_KEY: CLAVE })).toBe(CLAVE);
  // La página la lee al atender el pedido.
  api(RECORRIDO);
  vi.stubEnv("ESRI_API_KEY", CLAVE);
  expect(await pagina()).toContain("Powered by Esri");
  vi.stubEnv("ESRI_API_KEY", "");
  expect(await pagina()).not.toContain("Powered by Esri");
});

test("con clave, la imagen de Esri; sin clave, IGN sobre Sentinel-2, cada una con su crédito", () => {
  const esri = fondosDe(CLAVE);
  expect(esri.map((f) => f.id)).toEqual(["esri"]);
  expect(esri[0]?.fuente.tiles).toEqual([
    `https://ibasemaps-api.arcgis.com/arcgis/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}?token=${CLAVE}`,
  ]);
  const abiertas = fondosDe(undefined);
  expect(abiertas.map((f) => f.id)).toEqual(["sentinel", "ign"]);
  expect(abiertas[0]?.fuente.tiles[0]).toContain("s2cloudless_3857");
  expect(abiertas[1]?.fuente.tiles[0]).toContain("layers=mosaicos_vuelos");
  expect(JSON.stringify(abiertas)).not.toContain("token");
  expect(CREDITOS.esri).toContain("Powered by Esri");
  expect(CREDITOS.abiertas).toContain("EOX");
  expect(CREDITOS.abiertas).toContain("Instituto Geográfico Nacional");
  expect(CREDITOS.relieve).toContain("Terrain Tiles");
  // A Esri llega solo el nombre del sitio, para poder restringir la clave; al resto, nada.
  expect(referenciaPara(esri[0]?.fuente.tiles[0] ?? "")).toBe("strict-origin-when-cross-origin");
  expect(referenciaPara(abiertas[0]?.fuente.tiles[0] ?? "")).toBe("no-referrer");
});

test("la política de contenido abre las fuentes de imagen solo en el recorrido", async () => {
  api(200);
  const politica = async (ruta: string) => {
    const r = (await proxy(new NextRequest(`https://inmorural.localhost${ruta}`), {} as NextFetchEvent)) as Response;
    return { politica: r.headers.get("content-security-policy") ?? "", robots: r.headers.get("x-robots-tag") };
  };
  const recorrido = await politica("/uno/lote-1/recorrido");
  for (const origen of ORIGENES_DEL_RECORRIDO) {
    expect(recorrido.politica.split("; ").find((p) => p.startsWith("connect-src"))).toContain(origen);
    expect(recorrido.politica.split("; ").find((p) => p.startsWith("img-src"))).toContain(origen);
  }
  expect(recorrido.politica).toContain("worker-src 'self' blob:");
  expect(recorrido.politica).not.toContain("'unsafe-inline'");
  expect(recorrido.robots).toBe("noindex");
  for (const ruta of ["/uno/lote-1", "/uno/lote-1/qr", "/uno"]) {
    expect((await politica(ruta)).politica).not.toContain("arcgis");
  }
  expect(fichaDe("/uno/lote-1/recorrido")).toEqual({ slug: "uno", referencia: "lote-1" });
  expect(fichaDe("/uno/lote-1/otra")).toBeUndefined();
});

test("con la API caída, el recorrido avisa con 503", async () => {
  api(503);
  const r = (await proxy(new NextRequest("https://inmorural.localhost/uno/lote-1/recorrido"), {} as NextFetchEvent)) as Response;
  expect(r.status).toBe(503);
});

test("la ficha ofrece el recorrido solo si tiene punto público", () => {
  const ficha: Ficha = {
    referencia: "lote-1",
    agencia: "Ensayo Uno",
    contacto: "Canal de ensayo",
    url: "https://inmorural.localhost/uno/lote-1",
    operacion: "venta",
    tipo: "lote",
    titulo: "Lote inventado",
    zona: "Paraje inventado",
    precio: { modo: "consultar" },
    ofrecida_m2: "1200.0000",
    imagenes: [],
    estado: "disponible",
  };
  expect(renderToStaticMarkup(<FichaPublica ficha={ficha} />)).not.toContain("Recorrido 3D");
  const conPunto: Ficha = { ...ficha, ubicacion: { precision: "zona", punto: { type: "Point", coordinates: [-59.2, -37.3] } } };
  const salida = renderToStaticMarkup(<FichaPublica ficha={conPunto} />);
  expect(salida).toContain('href="/uno/lote-1/recorrido"');
  expect(salida).toContain("Recorrido 3D");

  // La ficha al costado del recorrido muestra lo mismo que la API publica.
  const lateral = renderToStaticMarkup(<DatosDeFicha ficha={conPunto} slug="uno" />);
  expect(lateral).toContain(conPunto.titulo);
  expect(lateral).toContain("Ensayo Uno");
  expect(lateral).toContain('href="/uno/lote-1"');
});

test("el encuadre abarca los contornos y, sin ellos, el punto", () => {
  expect(cajaDe(RECORRIDO)).toEqual([[-59.2, -37.301], [-59.199, -37.3]]);
  const sinContorno: Recorrido = { ...RECORRIDO, lotes: [] };
  delete sinContorno.contorno;
  expect(cajaDe(sinContorno)).toEqual([[-59.1995, -37.3005], [-59.1995, -37.3005]]);
  expect(nombreDeVista(RECORRIDO)).toBe("El loteo");
  expect(nombreDeVista({ ...RECORRIDO, lotes: [], tipo: "campo" })).toBe("El campo");
  expect(ESTADOS.alquilada.texto).toBe("Alquilado");
});

test("cada lado del contorno lleva su medida aproximada", () => {
  const anillo = [[-59, -37], [-59, -36.999], [-58.999, -36.999], [-59, -37]];
  const lados = ladosDe({ type: "MultiPolygon", coordinates: [[anillo]] });
  expect(lados.map((l) => l.texto)).toEqual(["≈ 111 m", "≈ 89 m", "≈ 142 m"]);
  expect(ladosDe(undefined)).toEqual([]);
});

test("el mapa no se aleja de la propiedad", () => {
  const punto = { type: "Point" as const, coordinates: [-59, -37] };
  const [[oeste, sur], [este, norte]] = limiteDe({ punto, lotes: [], precision: "exacta" });
  expect([oeste, sur, este, norte].map((v) => v.toFixed(3))).toEqual(["-59.003", "-37.003", "-58.997", "-36.997"]);
});

test("al salir del recorrido se limpia una sola vez y solo se reanuda tras una suspensión", () => {
  const pagina = new EventTarget();
  const salir = vi.fn();
  const volver = vi.fn();
  const desmontar = alDejarLaPagina(pagina, salir, volver);
  const mostrar = () => pagina.dispatchEvent(new Event("pageshow"));
  mostrar();
  expect(volver).not.toHaveBeenCalled();
  pagina.dispatchEvent(new Event("pagehide"));
  pagina.dispatchEvent(new Event("pagehide"));
  expect(salir).toHaveBeenCalledOnce();
  mostrar();
  mostrar();
  expect(volver).toHaveBeenCalledOnce();
  desmontar();
  expect(salir).toHaveBeenCalledOnce();
  mostrar();
  expect(volver).toHaveBeenCalledOnce();
});

test("desmontar un recorrido visible libera el mapa y retira los escuchadores", () => {
  const pagina = new EventTarget();
  const salir = vi.fn();
  const volver = vi.fn();
  const desmontar = alDejarLaPagina(pagina, salir, volver);
  desmontar();
  pagina.dispatchEvent(new Event("pagehide"));
  pagina.dispatchEvent(new Event("pageshow"));
  expect(salir).toHaveBeenCalledOnce();
  expect(volver).not.toHaveBeenCalled();
});

function presente<T>(valor: T | undefined): T {
  if (valor === undefined) throw new Error("Falta un dato de prueba del visor");
  return valor;
}

function ensayarTeselas() {
  const addProtocol = vi.fn<typeof import("maplibre-gl").addProtocol>();
  const removeProtocol = vi.fn();
  const visor = teselasDelVisor({ addProtocol, removeProtocol });
  const [nombre, cargar] = presente(addProtocol.mock.calls[0]);
  const imagenes: HTMLImageElement[] = [];
  vi.stubGlobal("Image", class {
    removeAttribute = vi.fn();
    constructor() {
      imagenes.push(this as unknown as HTMLImageElement);
    }
  });
  const pedir = (url: string, solicitud = new AbortController()) => cargar(visor.transformar(url, "Tile"), solicitud);
  return { visor, nombre, pedir, imagenes, removeProtocol };
}

test("el protocolo queda acotado al visor y respeta CORS y la referencia del proveedor", async () => {
  const { visor, nombre, pedir, imagenes, removeProtocol } = ensayarTeselas();
  const url = presente(fondosDe(CLAVE)[0]?.fuente.tiles[0]);
  expect(visor.transformar(url, "Style").url).toBe(url);
  const carga = pedir(url);
  const imagen = presente(imagenes[0]);
  expect(imagen).toMatchObject({ src: url, crossOrigin: "anonymous", referrerPolicy: "strict-origin-when-cross-origin" });
  imagen.onload?.(new Event("load"));
  await expect(carga).resolves.toEqual({ data: imagen });
  visor.cerrar();
  expect(imagen.removeAttribute).not.toHaveBeenCalled();
  expect(removeProtocol).toHaveBeenCalledWith(nombre);
});

test("al cancelar una tesela o cerrar el visor no quedan imágenes pendientes", async () => {
  const { visor, pedir, imagenes } = ensayarTeselas();
  const solicitud = new AbortController();
  const url = presente(RELIEVE.tiles[0]);
  const una = pedir(url, solicitud);
  const otra = pedir(url);
  expect(presente(imagenes[0]).referrerPolicy).toBe("no-referrer");
  solicitud.abort();
  await expect(una).rejects.toMatchObject({ name: "AbortError" });
  expect(presente(imagenes[1]).removeAttribute).not.toHaveBeenCalled();
  visor.cerrar();
  await expect(otra).rejects.toMatchObject({ name: "AbortError" });
  await expect(pedir(url)).rejects.toMatchObject({ name: "AbortError" });
  expect(imagenes).toHaveLength(2);
  for (const imagen of imagenes) {
    expect(imagen.removeAttribute).toHaveBeenCalledWith("src");
    expect(imagen.onload).toBeNull();
    expect(imagen.onerror).toBeNull();
  }
});

test("las fallas del proveedor se propagan sin divulgar la dirección ni la clave", async () => {
  const { visor, pedir, imagenes } = ensayarTeselas();
  await expect(pedir("https://imagenes.ign.gob.ar.example.org/")).rejects.toThrow("Origen de imagen desconocido");
  expect(imagenes).toHaveLength(0);
  const falla = pedir(presente(fondosDe(CLAVE)[0]?.fuente.tiles[0]));
  presente(imagenes[0]).onerror?.(new Event("error"));
  await expect(falla).rejects.toThrow(/^No se pudo cargar la imagen del mapa$/);
  visor.cerrar();
});
