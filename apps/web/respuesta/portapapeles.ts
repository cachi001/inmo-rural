import type { AlCopiar } from "./datos";

/**
 * Copia el texto que devuelva la API. Se llama dentro del toque, sin esperar antes: Safari rechaza una
 * escritura que empieza después. Si la API no habilita la copia, no se escribe nada.
 */
export async function copiarAlTocar(pedido: Promise<AlCopiar>): Promise<boolean> {
  const texto = pedido.then((r) => {
    if (r.tipo !== "copiar") throw new Error("La API no habilitó la copia");
    return r.texto;
  });
  try {
    if (typeof ClipboardItem === "undefined") {
      await navigator.clipboard.writeText(await texto);
    } else {
      const contenido = texto.then((t) => new Blob([t], { type: "text/plain" }));
      // Algunos navegadores rechazan el permiso sin leer la promesa de contenido.
      // Conservar el rechazo original para que un 409 nunca escriba un texto vacío.
      void contenido.catch(() => undefined);
      await navigator.clipboard.write([new ClipboardItem({ "text/plain": contenido })]);
    }
    return true;
  } catch {
    // Si el navegador se negó antes de leerlo, que el rechazo del pedido no quede sin atender.
    await texto.catch(() => undefined);
    return false;
  }
}
