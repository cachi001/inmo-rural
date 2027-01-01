import { afterEach, expect, test, vi } from "vitest";

import { vigilarPendiente } from "../cartera/useActualizacionPendiente";
import { esperaPorFoto } from "../fotos/datos";

afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

function pantalla() {
  vi.useFakeTimers();
  const pestaña = Object.assign(new EventTarget(), { hidden: false });
  const red = { onLine: true };
  const ventana = new EventTarget();
  vi.stubGlobal("document", pestaña);
  vi.stubGlobal("window", ventana);
  vi.stubGlobal("navigator", red);
  const leer = vi.fn();
  const cerrar = vigilarPendiente(leer);
  return { pestaña, red, ventana, leer, cerrar };
}

test("procesar y autorizar son esperas distintas", () => {
  for (const encargada of [true, false]) {
    expect(esperaPorFoto("pendiente", encargada)).toBe(true);
    expect(esperaPorFoto("listo", encargada)).toBe(!encargada);
    for (const estado of ["autorizado", "fallido", "revocado"] as const) {
      expect(esperaPorFoto(estado, encargada)).toBe(false);
    }
  }
});

test("consulta cada seis segundos y al cerrar elimina el reloj y los avisos", () => {
  const { ventana, pestaña, leer, cerrar } = pantalla();
  vi.advanceTimersByTime(5999);
  expect(leer).not.toHaveBeenCalled();
  vi.advanceTimersByTime(6001);
  expect(leer).toHaveBeenCalledTimes(2);
  cerrar();
  ventana.dispatchEvent(new Event("focus"));
  ventana.dispatchEvent(new Event("online"));
  pestaña.dispatchEvent(new Event("visibilitychange"));
  vi.advanceTimersByTime(20000);
  expect(leer).toHaveBeenCalledTimes(2);
  expect(vi.getTimerCount()).toBe(0);
});

test("al volver de una pestaña oculta agrupa visibilidad y foco en una sola lectura", () => {
  const { ventana, pestaña, leer, cerrar } = pantalla();
  pestaña.hidden = true;
  pestaña.dispatchEvent(new Event("visibilitychange"));
  vi.advanceTimersByTime(18000);
  expect(leer).not.toHaveBeenCalled();
  pestaña.hidden = false;
  pestaña.dispatchEvent(new Event("visibilitychange"));
  ventana.dispatchEvent(new Event("focus"));
  vi.advanceTimersByTime(300);
  expect(leer).toHaveBeenCalledTimes(1);
  cerrar();
});

test("sin red ignora el foco y reanuda la lectura al reconectar", () => {
  const { ventana, red, leer, cerrar } = pantalla();
  red.onLine = false;
  ventana.dispatchEvent(new Event("focus"));
  vi.advanceTimersByTime(12000);
  expect(leer).not.toHaveBeenCalled();
  red.onLine = true;
  ventana.dispatchEvent(new Event("online"));
  vi.advanceTimersByTime(300);
  expect(leer).toHaveBeenCalledTimes(1);
  cerrar();
});
