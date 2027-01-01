/** El orden de las fotos de una revisión. La primera es la portada. Sirve en el servidor y en el navegador. */

/** Hasta 30 por revisión (RN14). */
export const MAXIMO_DE_FOTOS = 30;

/** Una revisión sucesora requiere confirmar el orden local aunque copie la portada anterior. */
export function conciliarSeleccion(
  orden: readonly string[], guardado: readonly string[], recibido: readonly string[], otraRevision: boolean,
) {
  if (orden.join() === guardado.join() || orden.join() === recibido.join()) {
    return { orden: recibido, conflicto: false };
  }
  return { orden, conflicto: otraRevision || guardado.join() !== recibido.join() };
}

/** Corre una foto un lugar hacia adelante (-1) o hacia atrás (1). En el borde no cambia nada. */
export function mover(fotos: readonly string[], id: string, paso: -1 | 1): string[] {
  const desde = fotos.indexOf(id);
  const hasta = desde + paso;
  if (desde < 0 || hasta < 0 || hasta >= fotos.length) return [...fotos];
  const nuevas = [...fotos];
  [nuevas[desde], nuevas[hasta]] = [fotos[hasta] as string, id];
  return nuevas;
}

/** La pone primera y deja las demás en el orden que tenían. */
export function hacerPortada(fotos: readonly string[], id: string): string[] {
  if (!fotos.includes(id)) return [...fotos];
  return [id, ...fotos.filter((f) => f !== id)];
}

/** La suma al final, sin repetirla ni pasar del máximo. */
export function sumar(fotos: readonly string[], id: string): string[] {
  if (fotos.includes(id) || fotos.length >= MAXIMO_DE_FOTOS) return [...fotos];
  return [...fotos, id];
}

export function quitar(fotos: readonly string[], id: string): string[] {
  return fotos.filter((f) => f !== id);
}
