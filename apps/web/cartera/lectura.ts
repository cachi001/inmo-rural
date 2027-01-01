/** Importes y superficies en formato argentino. Todo sobre texto y BigInt, sin coma flotante. */

// Punto solo para miles, en grupos de 3; coma para los decimales.
const NUMERO = /^([1-9]\d{0,2}(?:\.\d{3})+|\d+)(?:,(\d+))?$/;

function partes(texto: string, decimales: number): { entero: string; fraccion: string } | null {
  const [, entero, fraccion = ""] = NUMERO.exec(texto.trim()) ?? [];
  if (entero === undefined || fraccion.length > decimales) return null;
  return { entero: entero.replaceAll(".", "").replace(/^0+(?=\d)/, ""), fraccion };
}

const esCero = (entero: string, fraccion: string): boolean => /^0+$/.test(entero + fraccion);

/** De «12.500,5» a «12500.50», como lo pide la API. `null` si no se entiende. */
export function leerImporte(texto: string): string | null {
  const n = partes(texto, 2);
  if (!n || n.entero.length > 16 || esCero(n.entero, n.fraccion)) return null;
  return `${n.entero}.${n.fraccion.padEnd(2, "0")}`;
}

/** De hectáreas o metros cuadrados, como se escriben, a m² con cuatro decimales. */
export function leerSuperficie(texto: string, unidad: "ha" | "m2"): string | null {
  // Una hectárea son 10.000 m²: admite cuatro decimales más que el metro cuadrado.
  const corrimiento = unidad === "ha" ? 4 : 0;
  const n = partes(texto, 4 + corrimiento);
  if (!n) return null;
  const fraccion = n.fraccion.padEnd(4 + corrimiento, "0");
  const entero = (n.entero + fraccion.slice(0, corrimiento)).replace(/^0+(?=\d)/, "");
  const resto = fraccion.slice(corrimiento);
  if (entero.length > 14 || esCero(entero, resto)) return null;
  return `${entero}.${resto}`;
}

const conMiles = (entero: string): string => entero.replace(/\B(?=(\d{3})+$)/g, ".");

/** «12500.00» → «12.500»; con `siempre`, «12.500,00». */
export function mostrarImporte(valor: string, siempre = false): string {
  const [entero = "0", fraccion = "00"] = valor.split(".");
  return conMiles(entero) + (siempre || fraccion !== "00" ? `,${fraccion}` : "");
}

/** Área de la API (m²) escrita en la unidad pedida, sin ceros de más. */
export function mostrarSuperficie(area: string, unidad: "ha" | "m2"): string {
  let [entero = "0", fraccion = ""] = area.split(".");
  if (unidad === "ha") {
    const completo = entero.padStart(5, "0");
    entero = completo.slice(0, -4);
    fraccion = completo.slice(-4) + fraccion;
  }
  const resto = fraccion.replace(/0+$/, "");
  return conMiles(entero) + (resto ? `,${resto}` : "");
}

// Centavos por ha × diezmilésimos de m². Una ha tiene 100.000.000 de esas unidades.
function producto(importe: string, area: string): bigint {
  const centavos = BigInt(importe.replace(".", ""));
  const diezmilesimosDeM2 = BigInt(area.replace(".", ""));
  return centavos * diezmilesimosDeM2;
}

function redondearTotal(exacto: bigint): string {
  const total = String((exacto + 50_000_000n) / 100_000_000n).padStart(3, "0");
  return `${total.slice(0, -2)}.${total.slice(-2)}`;
}

/** Total matemático redondeado al centavo. */
export function totalPorHectarea(importe: string, area: string): string {
  return redondearTotal(producto(importe, area));
}

/** RN32 compara con un centavo antes del redondeo para la vista del panel. */
export function mostrarTotalPorHectarea(moneda: string, importe: string, area: string): string | null {
  const exacto = producto(importe, area);
  return exacto < 100_000_000n ? null : moneda + " " + mostrarImporte(redondearTotal(exacto));
}

/** Cómo escribir bien lo que no se entendió. */
export function sugerencia(texto: string): string {
  const limpio = texto.trim();
  const decimal = /[.,](\d{1,2})$/.exec(limpio);
  const entero = (decimal ? limpio.slice(0, decimal.index) : limpio).replace(/\D/g, "").replace(/^0+/, "");
  if (!entero) return "7.800 o 7.800,00";
  const fraccion = (decimal?.[1] ?? "").padEnd(2, "0");
  const conDecimales = `${conMiles(entero)},${fraccion}`;
  return fraccion === "00" ? `${conMiles(entero)} o ${conDecimales}` : conDecimales;
}
