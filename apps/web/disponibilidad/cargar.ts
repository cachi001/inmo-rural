/** Lo que el detalle necesita de reservas y cierres, leído en el servidor según el perfil. */
import type { Api } from "../cartera/api";
import type { Oferta } from "../cartera/ficha";
import type { Acceso } from "../ingreso/consultarSesion";
import { importes, operaciones, origen } from "./api";
import type { Importes, Operaciones } from "./datos";

export type Comercial = {
  operaciones?: Operaciones;
  importes?: Importes;
  origen?: { referencia: string; disponibilidad: string };
};

export async function comercial(api: Api, oferta: Oferta, perfil: Acceso["perfil"]): Promise<Comercial> {
  const [historial, anterior] = await Promise.all([
    perfil === "colaborador" ? undefined : operaciones(api, oferta.id),
    oferta.origen_id ? origen(api, oferta.origen_id) : undefined,
  ]);
  const cierre = historial?.cierre;
  // El importe es privado: solo se pide, y solo llega a la página, si quien mira es el encargado.
  const privado = perfil === "encargado" && cierre?.tipo === "venta" ? await importes(api, cierre.id) : undefined;
  return {
    ...(historial && { operaciones: historial }),
    ...(privado && { importes: privado }),
    ...(anterior && { origen: anterior }),
  };
}
