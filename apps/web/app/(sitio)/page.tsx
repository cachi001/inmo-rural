import type { Metadata } from "next";

import { leerCatalogoGeneral } from "../../catalogo/api";
import { tarjetasDe } from "../../catalogo/datos";
import { tipoDeError } from "../../comun/permitidos";
import { registro } from "../../comun/registro";
import { consultarEstado } from "../../inicio/consultarEstado";
import { Estado } from "../../inicio/Estado";
import { Reintentar } from "../../inicio/Reintentar";
import { Portada } from "../../publico/Portada";

export const metadata: Metadata = { robots: { index: false } };

/** Las que entran en la portada; el resto está en `/propiedades`. */
const CUANTAS = 6;

/** Nada si no se pudieron leer: la portada se muestra igual y lo dice, sin dar 500. */
async function enVenta(base: string) {
  if ((await consultarEstado(base)) !== "disponible") return undefined;
  try {
    const lectura = await leerCatalogoGeneral(base, { operacion: "venta", limite: CUANTAS });
    return lectura.tipo === "pagina" ? tarjetasDe(undefined, lectura.pagina) : undefined;
  } catch (error) {
    registro.warn("La portada no pudo leer las propiedades", { "error.type": tipoDeError(error) });
    return undefined;
  }
}

/** `/`: la portada (C-19b). */
export default async function Inicio() {
  const tarjetas = await enVenta(process.env.INMORURAL_API_URL ?? "http://api:8000");
  if (tarjetas) return <Portada tarjetas={tarjetas} />;
  return <Portada tarjetas={[]} aviso={<Estado estado="no-disponible" accion={<Reintentar />} />} />;
}
