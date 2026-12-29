import type { Intento } from "../comun/intento";
import type { Api, Fallo } from "../comun/resultado";
import type { Solicitud } from "./tipos";

export function aprobar(api: Api, solicitud: Solicitud, slug: string, { clave, id }: Intento) {
  return api((cliente, comunes) =>
    cliente.POST("/solicitudes/{solicitudId}/resolucion", {
      ...comunes,
      params: {
        path: { solicitudId: solicitud.id },
        header: { "Idempotency-Key": clave, "X-Version-Esperada": solicitud.version },
      },
      // El identificador propuesto también se repite en cada reintento.
      body: { decision: "aprobar", agencia_id: id, slug },
    }),
  );
}

export function rechazar(api: Api, solicitud: Solicitud, motivo: string, { clave }: Intento) {
  return api((cliente, comunes) =>
    cliente.POST("/solicitudes/{solicitudId}/resolucion", {
      ...comunes,
      params: {
        path: { solicitudId: solicitud.id },
        header: { "Idempotency-Key": clave, "X-Version-Esperada": solicitud.version },
      },
      body: { decision: "rechazar", motivo },
    }),
  );
}

/** Un 409 puede ser por la dirección o porque otra persona resolvió antes: la API lo aclara. */
export function direccionOcupada({ estado, campos }: Fallo): boolean {
  return estado === 409 && campos.includes("slug");
}

export const DIRECCION_OCUPADA = "Esa dirección ya la usa otra inmobiliaria. Elegí otra.";
