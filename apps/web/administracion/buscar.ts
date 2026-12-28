import { notFound } from "next/navigation";

import type { Api, Resultado } from "../comun/resultado";
import { encontrarSolicitud, leerAgencias } from "./leer";
import type { Agencia, Solicitud } from "./tipos";

/** El contrato no tiene una consulta de a una: se busca en la lista. */
export async function buscarSolicitud(api: Api, id: string): Promise<Resultado<Solicitud>> {
  return exigir(await encontrarSolicitud(api, (s) => s.id === id));
}

export async function buscarAgencia(api: Api, id: string): Promise<Resultado<Agencia>> {
  const lista = await leerAgencias(api);
  return exigir(lista.bien ? { bien: true, datos: lista.datos.find((a) => a.id === id) } : lista);
}

function exigir<T>(hallado: Resultado<T | undefined>): Resultado<T> {
  if (!hallado.bien) return hallado;
  if (hallado.datos === undefined) notFound();
  return { bien: true, datos: hallado.datos };
}
