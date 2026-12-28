import { type components, crearCliente } from "@inmorural/cliente";

import { resolver, type Resultado } from "../comun/resultado";

/** Pública: va sin sesión y no lleva clave de operación. */
export function enviarSolicitud(
  cuerpo: components["schemas"]["SolicitarAlta"],
  base = "",
  pedir: (pedido: Request) => Promise<Response> = (pedido) =>
    fetch(pedido, { signal: AbortSignal.timeout(15_000) }),
): Promise<Resultado<unknown>> {
  return resolver(crearCliente(base).POST("/solicitudes", { body: cuerpo, fetch: pedir }));
}
