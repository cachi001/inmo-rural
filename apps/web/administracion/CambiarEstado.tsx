"use client";

import { useApi } from "../comun/api";
import { FormularioDeMotivo } from "./FormularioDeMotivo";
import type { Agencia } from "./tipos";

/** Suspende o reactiva una inmobiliaria. */
export function CambiarEstado({
  agencia,
  estado,
}: {
  agencia: Pick<Agencia, "id" | "version">;
  estado: Agencia["estado"];
}) {
  const api = useApi();
  const detalle = `/administracion/inmobiliarias/${agencia.id}`;
  const suspender = estado === "suspendida";
  return (
    <FormularioDeMotivo
      boton={suspender ? "Suspender inmobiliaria" : "Reactivar"}
      peligro={suspender}
      {...(suspender && { cancelar: detalle })}
      enviar={(motivo, { clave }) =>
        api((cliente, comunes) =>
          cliente.PUT("/agencias/{agenciaId}/estado", {
            ...comunes,
            params: {
              path: { agenciaId: agencia.id },
              header: { "Idempotency-Key": clave, "X-Version-Esperada": agencia.version },
            },
            body: { estado, motivo },
          }),
        )
      }
      alTerminar={() => window.location.assign(detalle)}
      textos={{
        409: "Alguien cambió esta inmobiliaria recién. Volvé a cargarla antes de seguir.",
        ...(!suspender && {
          422: "No se puede reactivar: necesita al menos un encargado activo.",
        }),
      }}
    />
  );
}
