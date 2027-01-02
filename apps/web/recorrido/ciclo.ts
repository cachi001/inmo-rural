/**
 * La navegación por documento puede suspender la página sin desmontar React.
 * Cada instancia termina una vez. Al restaurarla, React creará una nueva.
 */
export function alDejarLaPagina(pagina: EventTarget, salir: () => void, restaurar: () => void) {
  let terminada = false;
  function limpiar() {
    if (terminada) return;
    terminada = true;
    salir();
  }
  function mostrar() {
    if (!terminada) return;
    pagina.removeEventListener("pageshow", mostrar);
    restaurar();
  }
  pagina.addEventListener("pagehide", limpiar);
  pagina.addEventListener("pageshow", mostrar);
  return () => {
    pagina.removeEventListener("pagehide", limpiar);
    pagina.removeEventListener("pageshow", mostrar);
    limpiar();
  };
}
