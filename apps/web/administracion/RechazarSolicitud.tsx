"use client";

import { useApi } from "../comun/api";
import { FormularioDeMotivo } from "./FormularioDeMotivo";
import { rechazar } from "./resolver";
import type { Solicitud } from "./tipos";

export function RechazarSolicitud({ solicitud }: { solicitud: Solicitud }) {
  const api = useApi();
  const detalle = `/administracion/solicitudes/${solicitud.id}`;
  return (
    <FormularioDeMotivo
      etiqueta="Motivo del rechazo"
      ayuda="Queda guardado con tu nombre y la fecha. No se le envía a la persona."
      boton="Rechazar solicitud"
      peligro
      cancelar={detalle}
      enviar={(motivo, intento) => rechazar(api, solicitud, motivo, intento)}
      alTerminar={() => window.location.assign(detalle)}
      textos={{
        409: "Alguien ya resolvió esta solicitud. Volvé a Inmobiliarias para ver cómo quedó.",
      }}
    />
  );
}
