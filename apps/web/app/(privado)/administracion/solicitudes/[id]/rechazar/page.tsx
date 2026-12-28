import { redirect } from "next/navigation";

import { buscarSolicitud } from "../../../../../../administracion/buscar";
import { MarcoDeAdministracion } from "../../../../../../administracion/MarcoDeAdministracion";
import { RechazarSolicitud } from "../../../../../../administracion/RechazarSolicitud";
import { Falla } from "../../../../../../comun/pantalla/Falla";
import estilos from "../../../../../../comun/pantalla/pantalla.module.css";
import { Cabecera, Volver } from "../../../../../../comun/pantalla/Piezas";
import { exigirSesion } from "../../../../../../panel/exigirSesion";

export default async function PaginaDeRechazo({ params }: { params: Promise<{ id: string }> }) {
  const { api } = await exigirSesion();
  const { id } = await params;
  const solicitud = await buscarSolicitud(api, id);
  const detalle = `/administracion/solicitudes/${id}`;
  // Solo se rechaza una pendiente.
  if (solicitud.bien && solicitud.datos.estado !== "pendiente") redirect(detalle);
  return (
    <MarcoDeAdministracion>
      {solicitud.bien ? (
        <div className={estilos.angosto}>
          <Volver href={detalle}>Volver a la solicitud</Volver>
          <Cabecera
            titulo={`Rechazar a ${solicitud.datos.nombre}`}
            bajada="No se crea ninguna cuenta."
          />
          <section className={estilos.caja}>
            <RechazarSolicitud solicitud={solicitud.datos} />
          </section>
        </div>
      ) : (
        <Falla fallo={solicitud.fallo} href={`${detalle}/rechazar`} />
      )}
    </MarcoDeAdministracion>
  );
}
