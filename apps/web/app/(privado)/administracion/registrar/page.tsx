import { MarcoDeAdministracion } from "../../../../administracion/MarcoDeAdministracion";
import { Registrar } from "../../../../administracion/Registrar";
import { provincias } from "../../../../alta/lugares";
import { Falla } from "../../../../comun/pantalla/Falla";
import { exigirSesion } from "../../../../panel/exigirSesion";

export default async function PaginaDeAlta() {
  const { api } = await exigirSesion();
  // La API dice si esta persona administra la plataforma.
  const permiso = await api((cliente, comunes) =>
    cliente.GET("/agencias", { ...comunes, params: { query: { limite: 1 } } }),
  );
  return (
    <MarcoDeAdministracion>
      {permiso.bien ? (
        <Registrar provincias={provincias()} />
      ) : (
        <Falla fallo={permiso.fallo} href="/administracion/registrar" />
      )}
    </MarcoDeAdministracion>
  );
}
