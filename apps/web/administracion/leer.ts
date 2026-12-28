import { buscarEnPaginas, leerPrimeras, leerTodo } from "../comun/paginas";
import type { Api, Resultado } from "../comun/resultado";
import type { Agencia, Solicitud } from "./tipos";

export function leerAgencias(api: Api): Promise<Resultado<Agencia[]>> {
  return leerTodo((cursor) =>
    api((cliente, comunes) =>
      cliente.GET("/agencias", { ...comunes, params: { query: { ...cursor, limite: 100 } } }),
    ),
  );
}

const pedirSolicitudes =
  (api: Api, estado?: Solicitud["estado"]) =>
  (cursor: { cursor?: string }): Promise<Resultado<{ items: Solicitud[]; siguiente?: string }>> =>
    api((cliente, comunes) =>
      cliente.GET("/solicitudes", {
        ...comunes,
        params: { query: { ...cursor, ...(estado && { estado }), limite: 100 } },
      }),
    );

/** Las más nuevas en ese estado. Cualquiera puede enviar solicitudes, así que no se juntan todas. */
export function leerSolicitudes(api: Api, estado: Solicitud["estado"]) {
  return leerPrimeras(pedirSolicitudes(api, estado));
}

export function encontrarSolicitud(
  api: Api,
  es: (solicitud: Solicitud) => boolean,
  estado?: Solicitud["estado"],
): Promise<Resultado<Solicitud | undefined>> {
  return buscarEnPaginas(pedirSolicitudes(api, estado), es);
}
