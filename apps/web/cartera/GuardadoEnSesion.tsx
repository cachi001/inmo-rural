import { useSyncExternalStore } from "react";

// Solo una referencia y la hora de la última respuesta satisfactoria de esta pestaña.
// No persistimos la ficha ni atribuimos esta hora al servidor.
let ultimo: { ruta: string; hora: string } | undefined;
const suscripciones = new Set<() => void>();
function suscribir(avisar: () => void) {
  suscripciones.add(avisar);
  return () => { suscripciones.delete(avisar); };
}

export function confirmarGuardado(ruta: string) {
  ultimo = { ruta, hora: new Date().toLocaleTimeString("es-AR", { hour: "2-digit", minute: "2-digit" }) };
  suscripciones.forEach((avisar) => avisar());
}

export function GuardadoEnSesion({ ruta }: { ruta: string }) {
  const hora = useSyncExternalStore(suscribir, () => ultimo?.ruta === ruta ? ultimo.hora : null, () => null);
  return hora ? <span>Guardado en esta sesión a las {hora}</span> : null;
}
