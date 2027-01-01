import type { Archivo } from "./datos";

export type Nombres = ReadonlyMap<string, string>;

/** El listado puede cambiar de orden o excluir una foto. La identidad la da la API. */
export function recordarNombre(nombres: Nombres, id: string, nombre: string): Nombres {
  if (!id || !nombre || nombres.has(id)) return nombres;
  return new Map(nombres).set(id, nombre);
}

export function nombreDeFoto(
  nombres: Nombres,
  foto: Pick<Archivo, "id" | "nombre_original"> & Partial<Pick<Archivo, "estado">>,
): string {
  const codigo = "Foto " + foto.id.slice(0, 8);
  if (foto.estado === "revocado") return codigo;
  return foto.nombre_original ?? nombres.get(foto.id) ?? codigo;
}
