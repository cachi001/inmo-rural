import { redirect } from "next/navigation";

import { buscarAgencia } from "../../../../../../administracion/buscar";
import { CambiarEstado } from "../../../../../../administracion/CambiarEstado";
import { MarcoDeAdministracion } from "../../../../../../administracion/MarcoDeAdministracion";
import { Falla } from "../../../../../../comun/pantalla/Falla";
import estilos from "../../../../../../comun/pantalla/pantalla.module.css";
import { Cabecera, Volver } from "../../../../../../comun/pantalla/Piezas";
import { exigirSesion } from "../../../../../../panel/exigirSesion";

export default async function PaginaDeSuspension({ params }: { params: Promise<{ id: string }> }) {
  const { api } = await exigirSesion();
  const { id } = await params;
  const agencia = await buscarAgencia(api, id);
  const detalle = `/administracion/inmobiliarias/${id}`;
  if (agencia.bien && agencia.datos.estado !== "activa") redirect(detalle);
  return (
    <MarcoDeAdministracion>
      {agencia.bien ? (
        <div className={estilos.angosto}>
          <Volver href={detalle}>Volver</Volver>
          <Cabecera
            titulo={`Suspender a ${agencia.datos.nombre}`}
            bajada="Su equipo deja de operar enseguida y sus propiedades dejan de verse."
          />
          <section className={estilos.caja}>
            <CambiarEstado agencia={agencia.datos} estado="suspendida" />
          </section>
        </div>
      ) : (
        <Falla fallo={agencia.fallo} href={`${detalle}/suspender`} />
      )}
    </MarcoDeAdministracion>
  );
}
