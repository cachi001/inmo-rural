/** Por qué alguien vuelve al ingreso. En la dirección va solo esta marca, sin datos. */
export type MotivoDeIngreso = "cambiada" | "sin-confirmar";

const AVISOS: Record<MotivoDeIngreso, string> = {
  cambiada: "Tu contraseña quedó cambiada. Ingresá con la nueva.",
  "sin-confirmar":
    "No pudimos confirmar el cambio. Probá con la contraseña nueva y, si no funciona, con la temporal.",
};

export function avisoDeIngreso(marca: unknown): string | undefined {
  return marca === "cambiada" || marca === "sin-confirmar" ? AVISOS[marca] : undefined;
}
