import { Inmobiliarias } from "../../../administracion/Inmobiliarias";
import { leerAgencias, leerSolicitudes } from "../../../administracion/leer";
import { MarcoDeAdministracion } from "../../../administracion/MarcoDeAdministracion";
import { armarRenglones } from "../../../administracion/tipos";
import { nombreDeLugar } from "../../../alta/lugares";
import { Falla } from "../../../comun/pantalla/Falla";
import { exigirSesion } from "../../../panel/exigirSesion";

export default async function PaginaDeAdministracion() {
  const { api } = await exigirSesion();
  const [agencias, pendientes, rechazadas] = await Promise.all([
    leerAgencias(api),
    leerSolicitudes(api, "pendiente"),
    leerSolicitudes(api, "rechazada"),
  ]);
  if (!agencias.bien) {
    return (
      <MarcoDeAdministracion>
        <Falla fallo={agencias.fallo} href="/administracion" />
      </MarcoDeAdministracion>
    );
  }
  const solicitudes = [pendientes, rechazadas].flatMap((r) => (r.bien ? r.datos.items : []));
  return (
    <MarcoDeAdministracion>
      <Inmobiliarias
        renglones={armarRenglones(agencias.datos, solicitudes, nombreDeLugar)}
        // Un problema con las solicitudes no impide administrar las inmobiliarias.
        faltan={!pendientes.bien || !rechazadas.bien}
        hayMas={[pendientes, rechazadas].some((r) => r.bien && r.datos.hayMas)}
      />
    </MarcoDeAdministracion>
  );
}
