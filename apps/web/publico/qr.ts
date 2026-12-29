/** El código QR de una dirección, listo para dibujar en un `<svg>` sin insertar HTML. */
import { encode } from "uqr";

/** El margen blanco que pide la norma, en módulos: sin él, algunos teléfonos no lo leen. */
const MARGEN = 4;

/** `trazo` es el atributo `d` de un único `<path>` negro sobre un `viewBox` de `lado` por `lado`. */
export function dibujarQr(direccion: string): { lado: number; trazo: string } {
  // Nivel M: se lee aunque se dañe cerca del 15 % del cartel.
  const { data, size } = encode(direccion, { ecc: "M", border: MARGEN });
  const trazo = data
    .flatMap((fila, y) => fila.map((negro, x) => (negro ? `M${x} ${y}h1v1h-1z` : "")))
    .join("");
  return { lado: size, trazo };
}
