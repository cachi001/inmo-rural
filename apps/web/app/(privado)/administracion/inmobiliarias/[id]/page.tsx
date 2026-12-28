import { buscarAgencia } from "../../../../../administracion/buscar";
import { DetalleDeAgencia } from "../../../../../administracion/DetalleDeAgencia";
import { encontrarSolicitud } from "../../../../../administracion/leer";
import { MarcoDeAdministracion } from "../../../../../administracion/MarcoDeAdministracion";
import { nombreDeLugar } from "../../../../../alta/lugares";
import { Falla } from "../../../../../comun/pantalla/Falla";
import { exigirSesion } from "../../../../../panel/exigirSesion";

export default async function PaginaDeAgencia({ params }: { params: Promise<{ id: string }> }) {
  const { api } = await exigirSesion();
  const { id } = await params;
  const agencia = await buscarAgencia(api, id);
  // Hace falta solo para entregar otra contraseña junto con el correo de ingreso.
  const origen =
    agencia.bien && agencia.datos.acceso_inicial
      ? await encontrarSolicitud(api, (s) => s.agencia_id === id, "aprobada")
      : undefined;
  return (
    <MarcoDeAdministracion>
      {agencia.bien ? (
        <DetalleDeAgencia
          agencia={agencia.datos}
          lugar={nombreDeLugar(agencia.datos.provincia_id, agencia.datos.localidad_id)}
          correoDeIngreso={origen?.bien ? origen.datos?.encargado.correo : undefined}
        />
      ) : (
        <Falla fallo={agencia.fallo} href={`/administracion/inmobiliarias/${id}`} />
      )}
    </MarcoDeAdministracion>
  );
}
