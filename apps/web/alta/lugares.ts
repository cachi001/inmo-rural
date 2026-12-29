// Solo para el servidor: la lista completa no tiene que llegar al navegador.
import { localidadesDe, PROVINCIAS } from "@inmorural/georef";

import type { Lugar } from "./pedirLocalidades";

export function provincias(): Lugar[] {
  return PROVINCIAS.map(({ id, nombre }) => ({ id, nombre }));
}

export function localidades(provincia: string): Lugar[] {
  return localidadesDe(provincia).map(({ id, nombre }) => ({ id, nombre }));
}

/** «Oncativo, Córdoba», o lo que se conozca. */
export function nombreDeLugar(provincia?: string, localidad?: string): string {
  if (!provincia) return "";
  const nombres = [
    localidadesDe(provincia).find(({ id }) => id === localidad)?.nombre,
    PROVINCIAS.find(({ id }) => id === provincia)?.nombre,
  ];
  return nombres.filter(Boolean).join(", ");
}
