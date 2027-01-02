import { ORIGENES_DEL_RECORRIDO, referenciaPara } from "./fuentes";

let numero = 0;

/** Imágenes nativas cancelables. Evita dejar fetch y decodificaciones de blobs al salir en WebKit. */
function cargar(url: string, signal: AbortSignal): Promise<{ data: HTMLImageElement }> {
  return new Promise((resolve, reject) => {
    signal.throwIfAborted();
    if (!ORIGENES_DEL_RECORRIDO.some((base) => url.startsWith(base.endsWith("/") ? base : base + "/"))) {
      throw new Error("Origen de imagen desconocido");
    }
    const imagen = new Image();
    function limpiar() {
      imagen.onload = imagen.onerror = null;
      signal.removeEventListener("abort", cancelar);
    }
    function cancelar() {
      limpiar();
      imagen.removeAttribute("src");
      reject(signal.reason);
    }
    signal.addEventListener("abort", cancelar);
    imagen.crossOrigin = "anonymous";
    imagen.referrerPolicy = referenciaPara(url);
    imagen.onload = () => {
      limpiar();
      resolve({ data: imagen });
    };
    imagen.onerror = () => {
      limpiar();
      reject(new Error("No se pudo cargar la imagen del mapa"));
    };
    imagen.src = url;
  });
}

type Protocolos = Pick<typeof import("maplibre-gl"), "addProtocol" | "removeProtocol">;

export function teselasDelVisor(libre: Protocolos) {
  const vida = new AbortController();
  const nombre = `recorrido-${++numero}`;
  const prefijo = nombre + "://";
  libre.addProtocol(nombre, ({ url }, solicitud) =>
    cargar(url.slice(prefijo.length), AbortSignal.any([vida.signal, solicitud.signal])),
  );
  return {
    transformar: (url: string, tipo?: string) =>
      tipo === "Tile" ? { url: prefijo + url } : { url, referrerPolicy: referenciaPara(url) },
    cerrar() {
      vida.abort();
      libre.removeProtocol(nombre);
    },
  };
}
