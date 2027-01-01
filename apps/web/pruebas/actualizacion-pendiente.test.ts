import { afterEach, expect, test, vi } from "vitest";

import { vigilarPendiente } from "../cartera/useActualizacionPendiente";
import { esperaPorFoto } from "../fotos/datos";
import { conciliarSeleccion } from "../fotos/orden";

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

test("tomar el borrador con una portada local sin guardar requiere elegir la selección", () => {
  const original = ["a", "b"];
  const editada = ["b", "a"];
  expect(conciliarSeleccion(editada, original, original, true)).toEqual({ orden: editada, conflicto: true });
  expect(conciliarSeleccion(editada, original, ["a"], true)).toEqual({ orden: editada, conflicto: true });
  expect(conciliarSeleccion(original, original, ["a"], true)).toEqual({ orden: ["a"], conflicto: false });
  expect(conciliarSeleccion(editada, original, editada, true)).toEqual({ orden: editada, conflicto: false });
});

test("una actualización de permisos de la misma revisión mantiene el orden en edición", () => {
  const local = ["b", "a"];
  const anterior = ["a", "b"];
  expect(conciliarSeleccion(local, anterior, anterior, false)).toEqual({ orden: local, conflicto: false });
  expect(conciliarSeleccion(local, anterior, ["b"], false)).toEqual({ orden: local, conflicto: true });
});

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
