import { type Archivo, esFotoRecibida } from "./datos";

type Resultado =
  | { foto: Archivo; recuperada: boolean }
  | { incierta: true }
  | { error: string; reemplazar: boolean };

/** Una lectura fallida no equivale a una consulta confirmada sin coincidencias. */
export async function enviarIntento(
  slug: string, revision: string, { archivo, clave }: { archivo: File; clave: string },
  reintento: boolean, progreso: (estado: "comprobando" | "enviando") => void, pedir: typeof fetch = fetch,
): Promise<Resultado> {
  const url = "/panel/" + slug + "/fotos";
  const headers = { "X-Revision-Id": revision, "Idempotency-Key": clave };
  // La API conserva el tamaño del original, incluso una vez preparada la copia.
  const coincide = (valor: unknown): valor is Archivo => esFotoRecibida(valor) && valor.bytes === archivo.size;
  async function comprobar(): Promise<Archivo | null | undefined> {
    progreso("comprobando");
    try {
      const r = await pedir(url, { method: "GET", headers, cache: "no-store", signal: AbortSignal.timeout(12000) });
      if (!r.ok) return undefined;
      const datos: unknown = await r.json();
      if (datos && typeof datos === "object" && "foto" in datos) {
        if (datos.foto === null || coincide(datos.foto)) return datos.foto;
      }
    } catch {
      // La persona podrá reintentar con la misma clave al recuperar conexión.
    }
    return undefined;
  }

  if (reintento) {
    const foto = await comprobar();
    if (foto) return { foto, recuperada: true };
    if (foto !== null) return { incierta: true };
  }
  progreso("enviando");
  try {
    const r = await pedir(url, {
      method: "POST", headers: {
        ...headers,
        "Content-Type": archivo.type,
        "X-Nombre-Archivo": encodeURIComponent(archivo.name),
      },
      body: archivo, signal: AbortSignal.timeout(45000),
    });
    if (r.status === 201) {
      const foto: unknown = await r.json();
      if (coincide(foto)) return { foto, recuperada: false };
    } else if (r.status >= 400 && r.status < 500 && r.status !== 408 && r.status !== 429) {
      const datos: unknown = await r.json().catch(() => null);
      return {
        error: datos && typeof datos === "object" && "mensaje" in datos ? String(datos.mensaje) : "No se completó la subida.",
        reemplazar: [413, 415, 422].includes(r.status),
      };
    }
  } catch {
    // También puede cortarse la respuesta después de que el servidor recibió la foto.
  }
  const foto = await comprobar();
  return foto ? { foto, recuperada: true } : { incierta: true };
}
