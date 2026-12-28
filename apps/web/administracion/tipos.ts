import type { components } from "@inmorural/cliente";

import type { Tono } from "../comun/pantalla/Piezas";

export type Solicitud = components["schemas"]["Solicitud"];
export type Agencia = components["schemas"]["AgenciaAdministrada"];

/** Los cuatro estados que ve la plataforma. */
export type Situacion = "habilitada" | "suspendida" | "pendiente" | "rechazada";

export const SITUACION: Record<Situacion, { tono: Tono; nombre: string; filtro: string }> = {
  pendiente: { tono: "atencion", nombre: "Pendiente", filtro: "Pendientes" },
  habilitada: { tono: "bien", nombre: "Habilitada", filtro: "Habilitadas" },
  suspendida: { tono: "apagado", nombre: "Suspendida", filtro: "Suspendidas" },
  rechazada: { tono: "mal", nombre: "Rechazada", filtro: "Rechazadas" },
};

export type Renglon = {
  id: string;
  nombre: string;
  lugar: string;
  encargado: string;
  situacion: Situacion;
};

const ORDEN: readonly Situacion[] = ["habilitada", "suspendida", "pendiente", "rechazada"];

/** Une inmobiliarias y solicitudes. Una aprobada ya figura como inmobiliaria. */
export function armarRenglones(
  agencias: readonly Agencia[],
  solicitudes: readonly Solicitud[],
  lugarDe: (provincia?: string, localidad?: string) => string,
): Renglon[] {
  const renglones: Renglon[] = [
    ...agencias.map((a) => ({
      id: a.id,
      nombre: a.nombre,
      lugar: lugarDe(a.provincia_id, a.localidad_id),
      encargado: a.encargado ?? "",
      situacion: a.estado === "activa" ? ("habilitada" as const) : ("suspendida" as const),
    })),
    ...solicitudes.flatMap((s) =>
      s.estado === "aprobada"
        ? []
        : [
            {
              id: s.id,
              nombre: s.nombre,
              lugar: lugarDe(s.provincia_id, s.localidad_id),
              encargado: s.encargado.nombre,
              situacion: s.estado,
            },
          ],
    ),
  ];
  return renglones.toSorted((a, b) => ORDEN.indexOf(a.situacion) - ORDEN.indexOf(b.situacion));
}
