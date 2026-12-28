import { notFound } from "next/navigation";

import type { Api, Resultado } from "../comun/resultado";
import { leerAgencias, leerSolicitudes } from "./leer";
import type { Agencia, Solicitud } from "./tipos";

/** El contrato no tiene una consulta de a una: se busca en la lista. */
export async function buscarSolicitud(api: Api, id: string): Promise<Resultado<Solicitud>> {
  return elegir(await leerSolicitudes(api), (s) => s.id === id);
}

export async function buscarAgencia(api: Api, id: string): Promise<Resultado<Agencia>> {
  return elegir(await leerAgencias(api), (a) => a.id === id);
}

function elegir<T>(lista: Resultado<T[]>, es: (item: T) => boolean): Resultado<T> {
  if (!lista.bien) return lista;
  const datos = lista.datos.find(es);
  if (!datos) notFound();
  return { bien: true, datos };
}
