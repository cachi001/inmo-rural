export type Lugar = { id: string; nombre: string };

function esLugar(dato: unknown): dato is Lugar {
  return (
    typeof dato === "object" &&
    dato !== null &&
    "id" in dato &&
    "nombre" in dato &&
    typeof dato.id === "string" &&
    typeof dato.nombre === "string"
  );
}

/** Las localidades de una sola provincia, servidas por la propia web. */
export async function pedirLocalidades(
  provincia: string,
  corte: AbortSignal,
  pedir: typeof fetch = fetch,
): Promise<readonly Lugar[]> {
  const respuesta = await pedir(`/lugares/${encodeURIComponent(provincia)}`, { signal: corte });
  const cuerpo: unknown = respuesta.ok ? await respuesta.json() : undefined;
  if (!Array.isArray(cuerpo) || !cuerpo.every(esLugar)) throw new Error("Sin localidades");
  return cuerpo;
}
