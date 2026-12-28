import { crearCliente } from "@inmorural/cliente";

/** Lo que la API no hizo. Un corte de red cuenta como 503: no se sabe si llegó. */
export type Fallo = {
  estado: 400 | 401 | 403 | 404 | 409 | 422 | 429 | 503;
  /** Campos que la API nombró, con la forma `encargado.correo`. */
  campos: readonly string[];
};

export type Resultado<T> = { bien: true; datos: T } | { bien: false; fallo: Fallo };

const CONOCIDOS = [400, 401, 403, 404, 409, 422, 429] as const;

export function falloDe(status: number, cuerpo?: unknown): Fallo {
  const estado = CONOCIDOS.find((e) => e === status) ?? (status >= 500 ? 503 : 400);
  const campos =
    typeof cuerpo === "object" && cuerpo !== null && "campos" in cuerpo && Array.isArray(cuerpo.campos)
      ? cuerpo.campos.filter((c): c is string => typeof c === "string")
      : [];
  return { estado, campos };
}

/** Espera un pedido a la API y lo pasa a un resultado. Nunca lanza ni registra nada. */
export async function resolver<T>(
  pedido: Promise<{ data?: T; error?: unknown; response: Response }>,
): Promise<Resultado<T>> {
  try {
    const { data, error, response } = await pedido;
    // Sin contenido (204), `data` llega vacío y el tipo de la operación ya lo dice.
    if (response.ok) return { bien: true, datos: data as T };
    return { bien: false, fallo: falloDe(response.status, error) };
  } catch {
    return { bien: false, fallo: falloDe(503) };
  }
}

type Comunes = {
  headers: { Authorization: string };
  fetch: (pedido: Request) => Promise<Response>;
};

/** Hace un pedido a la API con la sesión abierta. */
export type Api = <T>(
  operacion: (
    cliente: ReturnType<typeof crearCliente>,
    comunes: Comunes,
  ) => Promise<{ data?: T; error?: unknown; response: Response }>,
) => Promise<Resultado<T>>;

/** Más que el plazo de la entrada: un alta espera al proveedor de identidad. */
const ESPERA_MAXIMA_MS = 35_000;

export function crearApi(
  leerToken: () => Promise<string | null>,
  base: string,
  pedir: Comunes["fetch"] = (pedido) =>
    fetch(pedido, { cache: "no-store", signal: AbortSignal.timeout(ESPERA_MAXIMA_MS) }),
): Api {
  const cliente = crearCliente(base);
  return async (operacion) => {
    const token = await leerToken().catch(() => null);
    if (!token) return { bien: false, fallo: falloDe(401) };
    const comunes = { headers: { Authorization: `Bearer ${token}` }, fetch: pedir };
    return resolver(operacion(cliente, comunes));
  };
}

const TEXTOS: Record<Fallo["estado"], string> = {
  400: "Hay un dato que no es válido. Revisalo y probá de nuevo.",
  401: "Tu sesión terminó. Volvé a ingresar.",
  403: "No tenés permiso para hacer esto.",
  404: "No encontramos lo que buscás. Puede que ya no esté.",
  409: "Alguien cambió estos datos recién. Volvé a cargarlos antes de seguir.",
  422: "No se puede hacer ese cambio.",
  429: "Hay demasiados pedidos. Esperá un momento y probá de nuevo.",
  503: "No pudimos confirmar el cambio. Esperá un momento y reintentá.",
};

export function textoDeFallo(
  fallo: Fallo,
  propios: Partial<Record<Fallo["estado"], string>> = {},
): string {
  return propios[fallo.estado] ?? TEXTOS[fallo.estado];
}
