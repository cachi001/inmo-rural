/**
 * Si la persona confirmó su correo con un código que le llegó ahí. Uno cargado por la API
 * («admin») no prueba de quién es. La API lo vuelve a comprobar.
 */
export function correoConfirmado(
  verificacion: { status: string | null; strategy: string | null } | null | undefined,
): boolean {
  return verificacion?.status === "verified" && verificacion.strategy !== "admin";
}
