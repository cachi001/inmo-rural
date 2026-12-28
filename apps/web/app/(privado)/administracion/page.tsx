import { Inmobiliarias } from "../../../administracion/Inmobiliarias";
import { leerAgencias, leerSolicitudes } from "../../../administracion/leer";
import { MarcoDeAdministracion } from "../../../administracion/MarcoDeAdministracion";
import { armarRenglones } from "../../../administracion/tipos";
import { nombreDeLugar } from "../../../alta/lugares";
import { Falla } from "../../../comun/pantalla/Falla";
import { exigirSesion } from "../../../panel/exigirSesion";

export default async function PaginaDeAdministracion() {
  const { api } = await exigirSesion();
  const [agencias, solicitudes] = await Promise.all([leerAgencias(api), leerSolicitudes(api)]);
  const fallida = agencias.bien ? solicitudes : agencias;
  return (
    <MarcoDeAdministracion>
      {agencias.bien && solicitudes.bien ? (
        <Inmobiliarias renglones={armarRenglones(agencias.datos, solicitudes.datos, nombreDeLugar)} />
      ) : (
        !fallida.bien && <Falla fallo={fallida.fallo} href="/administracion" />
      )}
    </MarcoDeAdministracion>
  );
}
