import { expect, test } from "vitest";

import { nombreDeFoto, recordarNombre } from "../fotos/nombres";

test("actualizar estado, versión y orden mantiene el nombre de cada identificador", () => {
  const inicial = recordarNombre(new Map(), "casa", "Casa y jardín.JPG");
  const nombres = recordarNombre(inicial, "campo", "potrero.jpg");
  const actualizadas = [
    { id: "campo", estado: "autorizado", version: 4 },
    { id: "casa", estado: "autorizado", version: 3 },
  ] as const;
  expect(actualizadas.map((foto) => nombreDeFoto(nombres, foto))).toEqual(["potrero.jpg", "Casa y jardín.JPG"]);
  expect(inicial.has("campo")).toBe(false);
});

test("dos archivos homónimos no se confunden y repetir la recepción conserva el original", () => {
  const nombres = recordarNombre(recordarNombre(new Map(), "1", "campo.jpg"), "2", "campo.jpg");
  expect(recordarNombre(nombres, "1", "otro.png")).toBe(nombres);
  expect(nombres.size).toBe(2);
  expect(nombres.get("1")).toBe("campo.jpg");
});

test("una imagen sin nombre local usa el código y no el nombre de otra imagen", () => {
  const nombres = recordarNombre(new Map(), "1", "parcela.png");
  expect(nombreDeFoto(nombres, { id: "123456789" })).toBe("Foto 12345678");
  expect(nombreDeFoto(new Map(), { id: "1" })).toBe("Foto 1");
  expect(recordarNombre(nombres, "2", "")).toBe(nombres);
});

test("la ficha reabierta recupera el nombre propio y respeta el del primer intento", () => {
  const archivo = { id: "a", nombre_original: "Ñandú 50% + Casa.jpg" };
  expect(nombreDeFoto(new Map(), archivo)).toBe(archivo.nombre_original);
  const local = recordarNombre(new Map(), archivo.id, "otra.jpg");
  expect(nombreDeFoto(local, archivo)).toBe(archivo.nombre_original);
});

test("una revocación retira el nombre aunque siga en la memoria del editor", () => {
  const nombres = recordarNombre(new Map(), "1", "parcela.png");
  expect(nombreDeFoto(nombres, { id: "1", estado: "revocado" })).toBe("Foto 1");
});
