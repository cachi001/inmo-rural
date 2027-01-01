import { useEffect, useRef } from "react";
import ui from "./carga.module.css";
import estilos from "./panel.module.css";

export function SalidaDelEditor({ cambiado, guardando, conflicto, guardar, descartar }: {
  cambiado: boolean;
  guardando: boolean;
  conflicto: boolean;
  guardar: (ruta: string) => void;
  descartar: (ruta: string) => void;
}) {
  const dialogo = useRef<HTMLDialogElement>(null);
  const destino = useRef("");

  useEffect(() => {
    if (!cambiado && !guardando) return;
    const salir = (evento: BeforeUnloadEvent) => {
      evento.preventDefault();
      evento.returnValue = true;
    };
    // El menú general usa anclas y los pasos usan Link. Interceptar ambos antes de la navegación.
    const revisar = (evento: MouseEvent) => {
      if (evento.defaultPrevented || evento.button !== 0 || evento.metaKey || evento.ctrlKey || evento.shiftKey || evento.altKey) return;
      const enlace = evento.target instanceof Element ? evento.target.closest("a") : null;
      if (!enlace || enlace.target || enlace.hasAttribute("download") || enlace.origin !== location.origin ||
          !enlace.pathname.startsWith("/panel/")) return;
      evento.preventDefault();
      evento.stopPropagation();
      if (guardando) return;
      destino.current = enlace.pathname + enlace.search + enlace.hash;
      dialogo.current?.showModal();
    };
    window.addEventListener("beforeunload", salir);
    document.addEventListener("click", revisar, true);
    return () => {
      window.removeEventListener("beforeunload", salir);
      document.removeEventListener("click", revisar, true);
    };
  }, [cambiado, guardando]);

  return (
    <dialog ref={dialogo} className={ui.dialogo} aria-labelledby="salir-titulo">
      <h2 id="salir-titulo">Hay cambios sin guardar</h2>
      <p>{conflicto ? "Compará las dos versiones antes de guardar." : "Podés guardar antes de salir o seguir editando esta ficha."}</p>
      <div className={estilos.row}>
        <button type="button" className={ui.secundario} onClick={() => dialogo.current?.close()}>Seguir editando</button>
        {!conflicto && <button type="button" className={ui.primario} onClick={() => {
          dialogo.current?.close();
          guardar(destino.current);
        }}>Guardar y seguir</button>}
        <button type="button" className={ui.descartar} onClick={() => {
          dialogo.current?.close();
          descartar(destino.current);
        }}>Salir sin guardar</button>
      </div>
    </dialog>
  );
}
