import { expect, test, vi } from "vitest";

import { conectar, todasLasOfertas } from "../cartera/api";
import { armarEdicion, CAMPOS_VACIOS, camposDe, diferencias, extrasDe, filaDe, type Oferta } from "../cartera/ficha";
import { cargar, guardar } from "../cartera/guardado";
import {
  leerImporte,
  leerSuperficie,
  mostrarImporte,
  mostrarSuperficie,
  sugerencia,
  totalPorHectarea,
} from "../cartera/lectura";

test("lee importes argentinos y rechaza los ambiguos", () => {
  for (const [texto, leido] of [
    ["12500", "12500.00"],
    ["12.500", "12500.00"],
    ["12.500,00", "12500.00"],
    ["1.234", "1234.00"],
    ["7,5", "7.50"],
    ["0,50", "0.50"],
    [" 95.000 ", "95000.00"],
  ] as const) {
    expect(leerImporte(texto), texto).toBe(leido);
  }
  for (const texto of ["12.5", "12.50", "12,500.00", "1.23.456", "0.500", "0", "-5", "USD 10", "1,234", ""]) {
    expect(leerImporte(texto), texto).toBeNull();
  }
});

test("pasa hectáreas a m² sin errores de coma flotante", () => {
  expect(leerSuperficie("36,1", "ha")).toBe("361000.0000");
  expect(leerSuperficie("0,0001", "ha")).toBe("1.0000");
  expect(leerSuperficie("1.234,56789", "ha")).toBe("12345678.9000");
  expect(leerSuperficie("140", "m2")).toBe("140.0000");
  expect(leerSuperficie("12.5", "ha")).toBeNull();
  expect(leerSuperficie("0", "m2")).toBeNull();
  expect(mostrarSuperficie("361000.0000", "ha")).toBe("36,1");
  expect(mostrarSuperficie("1.0000", "ha")).toBe("0,0001");
  expect(mostrarSuperficie("12500000.0000", "ha")).toBe("1.250");
  expect(mostrarSuperficie("600.0000", "m2")).toBe("600");
});

test("muestra importes, totales y cómo corregir", () => {
  expect(mostrarImporte("12500.00")).toBe("12.500");
  expect(mostrarImporte("12500.00", true)).toBe("12.500,00");
  expect(totalPorHectarea("7800.00", "361000.0000")).toBe("281580.00");
  expect(totalPorHectarea("2000.00", "500000.0000")).toBe("100000.00");
  expect(totalPorHectarea("0.01", "5000.0000")).toBe("0.01");
  expect(sugerencia("7,800.00")).toBe("7.800 o 7.800,00");
  expect(sugerencia("12.50")).toBe("12,50");
});

const campo = { ...CAMPOS_VACIOS, referencia: "LA-014", nombre: "  Campo La Aurora ", ofrecida: "36,1" };

test("arma el borrador sin campos vacíos", () => {
  expect(armarEdicion(campo, extrasDe(undefined))).toEqual({
    edicion: {
      titulo: "Campo La Aurora",
      precio: { modo: "pendiente" },
      ofrecida_m2: "361000.0000",
      pendientes: [],
    },
  });
  const mal = armarEdicion({ ...campo, modo: "informado", importe: "12.50" }, extrasDe(undefined));
  expect(mal).toHaveProperty("errores.importe");
});

test("una casa va con precio total y conserva por separado sus superficies", () => {
  const casa = { ...campo, tipo: "casa" as const, ofrecida: "", cubierta: "140", terreno: "600" };
  const armada = armarEdicion({ ...casa, modo: "informado", importe: "95.000", base: "ha" }, extrasDe(undefined));
  expect(armada).toMatchObject({
    edicion: {
      cubierta_m2: "140.0000",
      terreno_m2: "600.0000",
      precio: { modo: "informado", importe: "95000.00", moneda: "USD", base: "total" },
    },
  });
});

const oferta: Oferta = {
  id: "00000000-0000-4000-8000-000000000001",
  inmueble_id: "00000000-0000-4000-8000-000000000002",
  referencia: "la-014",
  operacion: "venta",
  version: 3,
  disponibilidad: "disponible",
  visibilidad: "borrador",
  version_comercial: 1,
  resumen: {
    tipo: "campo",
    estado: "borrador",
    ofrecida_m2: "361000.0000",
    precio: { modo: "informado", importe: "7800.00", moneda: "USD", base: "ha" },
  },
};

test("la fila de la cartera muestra el total, o el precio por ha si falta la superficie", () => {
  expect(filaDe(oferta)).toMatchObject({ superficie: "36,1 ha", precio: "USD 281.580" });
  const sinArea = { ...oferta, resumen: { tipo: "campo" as const, precio: { modo: "informado" as const, importe: "7800.00", moneda: "USD" as const, base: "ha" as const } } };
  expect(filaDe(sinArea)).toMatchObject({ superficie: "Sin superficie", precio: "USD 7.800 por ha" });
});

test("compara lo guardado con lo escrito", () => {
  const guardado = camposDe(oferta, "campo", {
    precio: { modo: "informado", importe: "8000.00", moneda: "USD", base: "ha" },
    pendientes: [],
    agua: "Perforación",
  });
  const mio = { ...guardado, importe: "7.800", agua: "Molino y tanque" };
  expect(diferencias(guardado, mio)).toEqual([
    { campo: "Importe", guardado: "USD 8.000 por ha", mio: "USD 7.800 por ha" },
    { campo: "Agua", guardado: "Perforación", mio: "Molino y tanque" },
  ]);
});

const falsa = (...respuestas: Response[]) => {
  const pedidos: Request[] = [];
  const pedir = vi.fn<typeof fetch>(async (entrada) => {
    pedidos.push(entrada as Request);
    return respuestas[pedidos.length - 1] ?? Response.error();
  });
  return { api: conectar("https://api.test", "t", "agencia", pedir), pedidos };
};

test("trae todas las páginas de la cartera", async () => {
  const { api, pedidos } = falsa(
    Response.json({ items: [oferta], siguiente: "la-014" }),
    Response.json({ items: [oferta] }),
  );
  expect(await todasLasOfertas(api)).toHaveLength(2);
  expect(pedidos[1]?.url).toContain("cursor=la-014");
});

test("el alta son tres pedidos, cada uno con su clave, y el borrador va sobre la versión 1", async () => {
  const { api, pedidos } = falsa(
    Response.json({ id: "bien" }, { status: 201 }),
    Response.json({ ...oferta, version: 2 }, { status: 201 }),
    Response.json({}),
  );
  const resultado = await cargar(api, campo, { loteo: "k0", bien: "k1", oferta: "k2", borrador: "k3" });
  expect(resultado).toEqual({ tipo: "guardado", referencia: "la-014" });
  expect(pedidos.map((p) => p.headers.get("idempotency-key"))).toEqual(["k1", "k2", "k3"]);
  expect(pedidos[2]?.headers.get("x-version-esperada")).toBe("1");
  expect(await pedidos[0]?.json()).toEqual({ codigo: "la-014", tipo: "campo", fuente: "Carga desde el panel" });
});

test("un 409 con otra versión es un conflicto; con la misma, la revisión está enviada", async () => {
  const mio = { id: oferta.id, version: 2 };
  const revision = { contenido: { precio: { modo: "consultar" }, pendientes: [] } };
  const conflicto = falsa(
    Response.json({ version_actual: 3 }, { status: 409 }),
    Response.json({ ...oferta, revision_trabajo_id: "r" }),
    Response.json(revision),
  );
  expect(await guardar(conflicto.api, mio, "campo", campo, extrasDe(undefined), "k")).toMatchObject({
    tipo: "conflicto",
    version: 3,
    campos: { modo: "consultar" },
  });
  const congelada = falsa(Response.json({}, { status: 409 }), Response.json({ ...oferta, version: 2 }));
  expect(await guardar(congelada.api, mio, "campo", campo, extrasDe(undefined), "k")).toMatchObject({
    tipo: "error",
  });
});

test("no marca como distintas dos formas de escribir el mismo número", () => {
  const guardado = { ...campo, modo: "informado" as const, importe: "8.000" };
  expect(diferencias(guardado, { ...guardado, ofrecida: "36,10", importe: "8000,00" })).toEqual([]);
});

test("un alta cortada se termina sobre el inmueble que quedó sin oferta", async () => {
  const bien = { id: "bien", codigo: "la-014", tipo: "campo" };
  const { api, pedidos } = falsa(
    Response.json({}, { status: 409 }),
    Response.json({ items: [bien] }),
    Response.json({ items: [] }),
    Response.json(oferta, { status: 201 }),
    Response.json({}),
  );
  const claves = { loteo: "k0", bien: "k1", oferta: "k2", borrador: "k3" };
  expect(await cargar(api, campo, claves)).toEqual({ tipo: "guardado", referencia: "la-014" });
  expect(await pedidos[3]?.json()).toMatchObject({ inmueble_id: "bien" });

  const usada = falsa(
    Response.json({}, { status: 409 }),
    Response.json({ items: [bien] }),
    Response.json({ items: [oferta] }),
  );
  expect(await cargar(usada.api, campo, claves)).toMatchObject({
    tipo: "error",
    mensaje: "Ya hay una propiedad con la referencia LA-014.",
  });
});
