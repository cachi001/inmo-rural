import { localidades, provincias } from "../../../../../alta/lugares";
import estilos from "../../../../../comun/pantalla/pantalla.module.css";
import { Falla } from "../../../../../comun/pantalla/Falla";
import { falloDe } from "../../../../../comun/resultado";
import { exigirAcceso } from "../../../../../panel/exigirSesion";
import { MiInmobiliaria } from "../../../../../panel/MiInmobiliaria";

export default async function PaginaDeInmobiliaria({ params }: { params: Promise<{ slug: string }> }) {
  const { api, acceso } = await exigirAcceso(params);
  const { agencia_id: agenciaId, slug, perfil } = acceso;
  const vista = await api((cliente, comunes) =>
    cliente.GET("/agencias/{agenciaId}", { ...comunes, params: { path: { agenciaId } } }),
  );
  // A la plataforma la API le da solo el estado, que acá no alcanza.
  const agencia = vista.bien && "nombre" in vista.datos ? vista.datos : undefined;
  return (
    <div className={estilos.pantalla} data-ancho="">
      {agencia ? (
        <MiInmobiliaria
          agencia={agencia}
          provincias={provincias()}
          localidades={agencia.provincia_id ? localidades(agencia.provincia_id) : undefined}
          edita={perfil === "encargado"}
        />
      ) : (
        <Falla fallo={vista.bien ? falloDe(403) : vista.fallo} href={`/panel/${slug}/inmobiliaria`} />
      )}
    </div>
  );
}
