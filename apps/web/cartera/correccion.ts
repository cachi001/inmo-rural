import { useEffect } from "react";

const SELECTORES = {
  datos: "#nombre",
  nombre: "#nombre",
  paraje: "#paraje",
  cubierta: "#cubierta",
  ofrecida: "#ofrecida",
  precio: 'input[name="modo"]:checked',
  base: "#base",
  importe: "#importe",
  fraccion: "#fraccion",
  ubicacion: 'input[name="zona"]:checked',
  fotos: "#elegir-archivos",
};

/** La ruta de regreso siempre es la revisión de esta propiedad. Solo se acepta un campo conocido. */
export function useCorreccion(campo: string | undefined) {
  const selector = campo && Object.hasOwn(SELECTORES, campo)
    ? SELECTORES[campo as keyof typeof SELECTORES] : undefined;
  useEffect(() => {
    if (!selector) return;
    const destino = document.querySelector<HTMLElement>(selector);
    const entrada = destino?.querySelector<HTMLElement>("input:not(:disabled)") ?? destino;
    entrada?.focus({ preventScroll: true });
    entrada?.scrollIntoView({ block: "center" });
  }, [selector]);
  return !!selector;
}
