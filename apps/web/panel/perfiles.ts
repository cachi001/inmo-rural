import type { components } from "@inmorural/cliente";

export type Perfil = components["schemas"]["Perfil"];
export type Miembro = components["schemas"]["Miembro"];

/** Nombres que ve la persona para cada perfil del contrato. */
export const PERFIL: Record<Perfil, string> = {
  encargado: "Encargado",
  vendedor: "Vendedor",
  colaborador: "Colaborador",
};

/** «Lucía Ferreyra» → «Lucía F.» */
export function nombreCorto(nombre: string): string {
  const partes = nombre.trim().split(/\s+/);
  const ultima = partes.length > 1 ? partes.at(-1) : undefined;
  return ultima ? `${partes[0]} ${ultima.charAt(0)}.` : nombre;
}

export function encargadosActivos(miembros: readonly Miembro[]): number {
  return miembros.filter((m) => m.perfil === "encargado" && m.estado === "activa").length;
}
