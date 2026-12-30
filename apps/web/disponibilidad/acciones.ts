"use server";

import { auth } from "@clerk/nextjs/server";
import { revalidatePath } from "next/cache";

import { baseDeLaApi } from "../cartera/acceso";
import { type Api, conectar } from "../cartera/api";
import { esReferencia } from "../cartera/ficha";
import { tipoDeError } from "../comun/permitidos";
import { registro } from "../comun/registro";
import { consultarSesion } from "../ingreso/consultarSesion";
import { hoy, momentoDelDia } from "../revision/datos";
import { cambiar } from "../visibilidad/api";
import type { Accion as DeVisibilidad } from "../visibilidad/datos";
import { cerrar, corregirImporte, liberar, reofertar, reservar, type Sobre } from "./api";
import { errorDeFecha, leerVenta, type Operacion, type Respuesta } from "./datos";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** Quién decide es la API: acá solo se arma el pedido con el acceso de la sesión. */
async function ejecutar(
  slug: string,
  ids: readonly string[],
  hacer: (api: Api) => Promise<Respuesta>,
): Promise<Respuesta> {
  // Los identificadores van en la dirección del pedido: solo se admiten con su forma.
  if (!ids.every((id) => UUID.test(id))) return { tipo: "error", mensaje: "No tenés acceso a esta propiedad." };
  try {
    const { getToken } = await auth();
    const token = await getToken();
    const sesion = token ? await consultarSesion(baseDeLaApi(), token) : undefined;
    if (!token || sesion?.tipo !== "accesos") {
      // El pedido no salió, pero uno anterior pudo quedar sin confirmar: se reintenta con la misma clave.
      return {
        tipo: "error",
        mensaje: "No pudimos comprobar tu acceso. Volvé a ingresar en otra pestaña y reintentá.",
        repetible: true,
      };
    }
    const acceso = sesion.accesos.find((a) => a.slug === slug);
    if (!acceso) return { tipo: "error", mensaje: "No tenés acceso a esta inmobiliaria." };
    const respuesta = await hacer(conectar(baseDeLaApi(), token, acceso.agencia_id));
    if (respuesta.tipo === "hecho") revalidatePath("/panel/[slug]", "layout");
    return respuesta;
  } catch (error) {
    registro.error("Falló una acción de disponibilidad", { "error.type": tipoDeError(error) });
    return {
      tipo: "error",
      mensaje: "No pudimos confirmar el cambio. Reintentá: no se va a repetir.",
      repetible: true,
    };
  }
}

/** El motivo limpio, o qué le falta. */
function leerMotivo(texto: string): { motivo: string } | { error: Respuesta } {
  const motivo = texto.trim();
  if (!/[\p{L}\p{N}]/u.test(motivo)) {
    return { error: { tipo: "error", mensaje: "Escribí el motivo.", campo: "motivo" } };
  }
  if (motivo.length > 500) {
    return { error: { tipo: "error", mensaje: "Puede tener hasta 500 caracteres.", campo: "motivo" } };
  }
  return { motivo };
}

export async function reservarOferta(slug: string, oferta: Sobre, clave: string): Promise<Respuesta> {
  return ejecutar(slug, [oferta.id, clave], (api) => reservar(api, oferta, clave));
}

export async function liberarReserva(
  slug: string,
  oferta: Sobre,
  reservaId: string,
  texto: string,
  clave: string,
): Promise<Respuesta> {
  const leido = leerMotivo(texto);
  if ("error" in leido) return leido.error;
  return ejecutar(slug, [oferta.id, reservaId, clave], (api) => liberar(api, oferta, reservaId, leido.motivo, clave));
}

const DE_VISIBILIDAD: readonly string[] = [
  "ocultar",
  "mostrar",
  "proteger_ubicacion",
  "retirar",
] satisfies DeVisibilidad[];

export async function cambiarVisibilidad(
  slug: string,
  oferta: Sobre,
  accion: DeVisibilidad,
  texto: string,
  clave: string,
): Promise<Respuesta> {
  // La acción llega del navegador: el tipo no la comprueba.
  if (!DE_VISIBILIDAD.includes(accion)) return { tipo: "error", mensaje: "Esa acción no existe." };
  const leido = leerMotivo(texto);
  if ("error" in leido) return leido.error;
  return ejecutar(slug, [oferta.id, clave], (api) => cambiar(api, oferta, accion, leido.motivo, clave));
}

export async function cerrarOferta(
  slug: string,
  oferta: Sobre,
  datos: { tipo: Operacion; fecha: string; importe: string },
  clave: string,
): Promise<Respuesta> {
  const fecha = momentoDelDia(datos.fecha);
  const error = fecha ? errorDeFecha(datos.fecha, hoy()) : "Elegí la fecha.";
  if (!fecha || error) return { tipo: "error", mensaje: error ?? "Elegí la fecha.", campo: "fecha" };
  if (datos.tipo !== "venta") {
    return ejecutar(slug, [oferta.id, clave], (api) => cerrar(api, oferta, { tipo: "alquiler", fecha }, clave));
  }
  const leido = leerVenta(datos.importe);
  if ("error" in leido) return { tipo: "error", mensaje: leido.error, campo: "importe" };
  return ejecutar(slug, [oferta.id, clave], (api) => cerrar(api, oferta, { tipo: "venta", fecha, ...leido }, clave));
}

export async function guardarImporte(
  slug: string,
  cierre: Sobre,
  datos: { importe: string; motivo: string },
  clave: string,
): Promise<Respuesta> {
  const leido = leerVenta(datos.importe);
  if ("error" in leido) return { tipo: "error", mensaje: leido.error, campo: "importe" };
  const { importe } = leido;
  if (!importe) return { tipo: "error", mensaje: "Escribí el importe.", campo: "importe" };
  const motivo = leerMotivo(datos.motivo);
  if ("error" in motivo) return motivo.error;
  return ejecutar(slug, [cierre.id, clave], (api) => corregirImporte(api, cierre, importe, motivo.motivo, clave));
}

export async function volverAOfrecer(
  slug: string,
  oferta: Sobre,
  datos: { referencia: string; operacion: Operacion },
  clave: string,
): Promise<Respuesta> {
  const referencia = datos.referencia.trim().toLowerCase();
  if (!esReferencia(referencia)) {
    return { tipo: "error", mensaje: "Usá letras, números y guiones, como LA-014-B.", campo: "referencia" };
  }
  const operacion: Operacion = datos.operacion === "alquiler" ? "alquiler" : "venta";
  return ejecutar(slug, [oferta.id, clave], (api) => reofertar(api, oferta, { referencia, operacion }, clave));
}
