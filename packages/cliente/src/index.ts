import createClient, { type Client } from "openapi-fetch";

import type { paths } from "./contrato";

export type { components, operations, paths } from "./contrato";

/** Cliente de la API. Los tipos salen del contrato: no se editan a mano. */
export function crearCliente(baseUrl: string): Client<paths> {
  return createClient<paths>({ baseUrl: `${baseUrl}/api/v1` });
}
