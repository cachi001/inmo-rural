import { localidades, provincias } from "../../../../../alta/lugares";
import { Falla } from "../../../../../comun/pantalla/Falla";
import { falloDe } from "../../../../../comun/resultado";
import { exigirAcceso } from "../../../../../panel/exigirSesion";
import { leerMiembros } from "../../../../../panel/leerMiembros";
import { MarcoDeAgencia } from "../../../../../panel/MarcoDeAgencia";
import { MiInmobiliaria } from "../../../../../panel/MiInmobiliaria";

export default async function PaginaDeInmobiliaria({ params }: { params: Promise<{ slug: string }> }) {
  const { api, acceso, persona } = await exigirAcceso(params);
  const { agencia_id: agenciaId, slug, perfil } = acceso;
  const [vista, equipo] = await Promise.all([
    api((cliente, comunes) =>
      cliente.GET("/agencias/{agenciaId}", { ...comunes, params: { path: { agenciaId } } }),
    ),
    // Solo para el nombre de la persona: si no se puede leer, la pantalla sirve igual.
    perfil === "colaborador" ? undefined : leerMiembros(api, agenciaId),
  ]);
  const propio = equipo?.bien ? equipo.datos.find((m) => m.persona_id === persona) : undefined;
  // A la plataforma la API le da solo el estado, que acá no alcanza.
  const agencia = vista.bien && "nombre" in vista.datos ? vista.datos : undefined;
  return (
    <MarcoDeAgencia acceso={acceso} seccion="inmobiliaria" nombre={propio?.nombre}>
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
    </MarcoDeAgencia>
  );
}
