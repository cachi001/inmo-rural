/** Cómo se muestra el recorrido. Sin red ni mapa: se prueba solo. */
import { mostrarImporte, mostrarSuperficie } from "../cartera/lectura";
import type { Lote, Recorrido } from "./api";

export const ESTADOS: Record<Lote["estado"], { texto: string; plural: string; color: string }> = {
  disponible: { texto: "Disponible", plural: "disponibles", color: "#b4ecc1" },
  reservada: { texto: "Reservado", plural: "reservados", color: "#ffdc97" },
  vendida: { texto: "Vendido", plural: "vendidos", color: "#ffbdb6" },
  alquilada: { texto: "Alquilado", plural: "alquilados", color: "#ffbdb6" },
};

export type Fila = {
  referencia: string;
  nombre: string;
  estado: Lote["estado"];
  precio: string | undefined;
  superficie: string | undefined;
};

function precioDe(precio: Recorrido["precio"] | undefined, total: string | undefined): string | undefined {
  if (!precio) return undefined;
  if (precio.modo !== "informado") return "A consultar";
  if (precio.base === "total") return `${precio.moneda} ${mostrarImporte(precio.importe)}`;
  return total ? `${precio.moneda} ${mostrarImporte(total)}` : "A consultar";
}

export const filaDe = (lote: Lote): Fila => ({
  referencia: lote.referencia,
  nombre: `Lote ${lote.numero}`,
  estado: lote.estado,
  precio: precioDe(lote.precio, lote.total),
  superficie: lote.ofrecida_m2 && `${mostrarSuperficie(lote.ofrecida_m2, "m2")} m²`,
});

export const nombreDeVista = (r: Pick<Recorrido, "lotes" | "tipo">): string =>
  r.lotes.length > 0 ? "El loteo" : r.tipo === "campo" ? "El campo" : "La propiedad";

type Esquina = [longitud: number, latitud: number];
export type Caja = [suroeste: Esquina, noreste: Esquina];

/** Lo que hay que ver: los contornos; sin ninguno, el punto público. */
export function cajaDe(r: Pick<Recorrido, "punto" | "contorno" | "lotes">): Caja {
  const contornos = [r.contorno, ...r.lotes.map((l) => l.contorno)];
  let puntos = contornos.flatMap((c) => c?.coordinates.flat(2) ?? []);
  if (puntos.length === 0) puntos = [r.punto.coordinates];
  const xs = puntos.map((p) => p[0] ?? 0);
  const ys = puntos.map((p) => p[1] ?? 0);
  return [
    [Math.min(...xs), Math.min(...ys)],
    [Math.max(...xs), Math.max(...ys)],
  ];
}

export type Lado = { medio: Esquina; texto: string };

/** El largo de cada lado del contorno, calculado sobre el dibujo: es orientativo. */
export function ladosDe(contorno: Recorrido["contorno"] | undefined): Lado[] {
  const anillos = (contorno?.coordinates ?? []).map((poligono) => poligono[0] ?? []);
  return anillos.flatMap((anillo) =>
    anillo.slice(1).flatMap((hasta, i) => {
      const [x1 = 0, y1 = 0] = anillo[i] ?? [];
      const [x2 = 0, y2 = 0] = hasta;
      // Metros por grado, suficiente para lados de pocos kilómetros.
      const ancho = (x2 - x1) * 111_320 * Math.cos((((y1 + y2) / 2) * Math.PI) / 180);
      const metros = Math.round(Math.hypot(ancho, (y2 - y1) * 110_950));
      // Un tramo mínimo es un quiebre del dibujo, no un lado.
      return metros < 5 ? [] : [{ medio: [(x1 + x2) / 2, (y1 + y2) / 2] as Esquina, texto: `≈ ${metros} m` }];
    }),
  );
}

/** Hasta dónde se puede mover el centro del mapa: lo que se muestra y un margen alrededor. */
export function limiteDe(r: Pick<Recorrido, "punto" | "contorno" | "lotes" | "precision">): Caja {
  const [[oeste, sur], [este, norte]] = cajaDe(r);
  // Un ancho de lo mostrado a cada lado, para llegar a lo que tapan los paneles. Unos 300 m como mínimo; aproximada, unos 2 km.
  const minimo = r.precision === "exacta" ? 0.003 : 0.02;
  const ancho = Math.max(este - oeste, minimo);
  const alto = Math.max(norte - sur, minimo);
  return [
    [oeste - ancho, sur - alto],
    [este + ancho, norte + alto],
  ];
}
