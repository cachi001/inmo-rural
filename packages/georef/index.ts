import datos from "./datos.json";

export interface Lugar {
  readonly id: string;
  readonly nombre: string;
}

const localidades: ReadonlyMap<string, readonly Lugar[]> = new Map(
  datos.map((provincia) => [provincia.id, provincia.localidades]),
);

export const PROVINCIAS: readonly Lugar[] = datos.map(({ id, nombre }) => ({ id, nombre }));

/** Localidades de la provincia, por orden alfabético. Vacía si la provincia no existe. */
export function localidadesDe(provinciaId: string): readonly Lugar[] {
  return localidades.get(provinciaId) ?? [];
}
