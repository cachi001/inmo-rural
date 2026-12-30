import { PantallaDeCanales } from "../../../../../canales/Canales";
import { Falla } from "../../../../../comun/pantalla/Falla";
import { exigirAcceso } from "../../../../../panel/exigirSesion";

/** Los sitios externos donde también se anuncia, y los avisos que faltan bajar (C-24a). */
export default async function PaginaDeCanales({ params }: { params: Promise<{ slug: string }> }) {
  const { api, acceso } = await exigirAcceso(params);
  const { agencia_id: id, slug, perfil } = acceso;
  const canales = await api((cliente, comunes) =>
    cliente.GET("/agencias/{agenciaId}/canales", { ...comunes, params: { path: { agenciaId: id } } }),
  );
  if (!canales.bien) return <Falla fallo={canales.fallo} href={`/panel/${slug}/canales`} />;
  return (
    <PantallaDeCanales
      agencia={{ id, slug }}
      datos={canales.datos}
      administra={perfil === "encargado"}
      ahora={new Date().toISOString()}
    />
  );
}
