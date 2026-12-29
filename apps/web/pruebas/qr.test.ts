import { expect, test } from "vitest";

import { dibujarQr } from "../publico/qr";

const DIRECCION = "https://inmorural.example/los-algarrobos/la-014";

test("dibuja siempre el mismo código para la misma dirección, y otro para otra", () => {
  expect(dibujarQr(DIRECCION)).toEqual(dibujarQr(DIRECCION));
  expect(dibujarQr(DIRECCION).trazo).not.toBe(dibujarQr(`${DIRECCION}5`).trazo);
});

test("deja cuatro módulos de margen blanco en los cuatro lados", () => {
  const { lado, trazo } = dibujarQr(DIRECCION);
  const puntos = [...trazo.matchAll(/M(\d+) (\d+)/g)].map(([, x, y]) => [Number(x), Number(y)] as const);
  const xs = puntos.map(([x]) => x);
  const ys = puntos.map(([, y]) => y);
  expect([Math.min(...xs), Math.min(...ys)]).toEqual([4, 4]);
  expect([Math.max(...xs), Math.max(...ys)]).toEqual([lado - 5, lado - 5]);
});

test("entra la dirección más larga: inmobiliaria y referencia de 40 caracteres", () => {
  const larga = `https://inmorural.example/${"a".repeat(40)}/${"b".repeat(40)}`;
  expect(dibujarQr(larga).lado).toBeGreaterThan(dibujarQr(DIRECCION).lado);
});
