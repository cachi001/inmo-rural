import { redirect } from "next/navigation";

import { buscarSolicitud } from "../../../../../administracion/buscar";
import { MarcoDeAdministracion } from "../../../../../administracion/MarcoDeAdministracion";
import { RevisarSolicitud } from "../../../../../administracion/RevisarSolicitud";
import { nombreDeLugar } from "../../../../../alta/lugares";
import { Falla } from "../../../../../comun/pantalla/Falla";
import { exigirSesion } from "../../../../../panel/exigirSesion";

export default async function PaginaDeSolicitud({ params }: { params: Promise<{ id: string }> }) {
  const { api } = await exigirSesion();
  const { id } = await params;
  const solicitud = await buscarSolicitud(api, id);
  if (solicitud.bien && solicitud.datos.agencia_id) {
    redirect(`/administracion/inmobiliarias/${solicitud.datos.agencia_id}`);
  }
  return (
    <MarcoDeAdministracion>
      {solicitud.bien ? (
        <RevisarSolicitud
          solicitud={solicitud.datos}
          lugar={nombreDeLugar(solicitud.datos.provincia_id, solicitud.datos.localidad_id)}
        />
      ) : (
        <Falla fallo={solicitud.fallo} href={`/administracion/solicitudes/${id}`} />
      )}
    </MarcoDeAdministracion>
  );
}
