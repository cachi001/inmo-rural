import { leerTodo } from "../comun/paginas";
import type { Api, Resultado } from "../comun/resultado";
import type { Agencia, Solicitud } from "./tipos";

export function leerAgencias(api: Api): Promise<Resultado<Agencia[]>> {
  return leerTodo((cursor) =>
    api((cliente, comunes) =>
      cliente.GET("/agencias", { ...comunes, params: { query: { ...cursor, limite: 100 } } }),
    ),
  );
}

export function leerSolicitudes(
  api: Api,
  estado?: Solicitud["estado"],
): Promise<Resultado<Solicitud[]>> {
  return leerTodo((cursor) =>
    api((cliente, comunes) =>
      cliente.GET("/solicitudes", {
        ...comunes,
        params: { query: { ...cursor, ...(estado && { estado }), limite: 100 } },
      }),
    ),
  );
}
