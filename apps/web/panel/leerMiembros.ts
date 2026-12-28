import type { components } from "@inmorural/cliente";

import { leerTodo } from "../comun/paginas";
import type { Api, Resultado } from "../comun/resultado";

export function leerMiembros(
  api: Api,
  agenciaId: string,
): Promise<Resultado<components["schemas"]["Miembro"][]>> {
  return leerTodo((cursor) =>
    api((cliente, comunes) =>
      cliente.GET("/agencias/{agenciaId}/miembros", {
        ...comunes,
        params: { path: { agenciaId }, query: { ...cursor, limite: 100 } },
      }),
    ),
  );
}
