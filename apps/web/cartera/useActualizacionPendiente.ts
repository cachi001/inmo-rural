"use client";

import { useRouter } from "next/navigation";
import { useEffect, useTransition } from "react";

/** Un único reloj por pantalla. Volver al panel suele disparar visibilidad y foco juntos. */
export function vigilarPendiente(leer: () => void) {
  let reloj: ReturnType<typeof setTimeout> | undefined;
  const disponible = () => !document.hidden && navigator.onLine !== false;
  const programar = (demora: number) => {
    clearTimeout(reloj);
    if (!disponible()) return;
    reloj = setTimeout(() => {
      if (!disponible()) return;
      leer();
      programar(6000);
    }, demora);
  };
  const reanudar = () => programar(200);
  programar(6000);
  document.addEventListener("visibilitychange", reanudar);
  window.addEventListener("focus", reanudar);
  window.addEventListener("online", reanudar);
  return () => {
    clearTimeout(reloj);
    document.removeEventListener("visibilitychange", reanudar);
    window.removeEventListener("focus", reanudar);
    window.removeEventListener("online", reanudar);
  };
}

/** Volver a leer sin recargar el documento ni ocupar los controles de edición. */
export function useActualizacionPendiente(activa: boolean) {
  const router = useRouter();
  const [consultando, consultar] = useTransition();
  useEffect(() => {
    if (!activa || consultando) return;
    return vigilarPendiente(() => consultar(() => router.refresh()));
  }, [activa, consultando, router]);
}
