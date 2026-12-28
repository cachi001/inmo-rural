import { Falla } from "../../../../../comun/pantalla/Falla";
import { Equipo } from "../../../../../panel/Equipo";
import { exigirAcceso } from "../../../../../panel/exigirSesion";
import { leerMiembros } from "../../../../../panel/leerMiembros";
import { MarcoDeAgencia } from "../../../../../panel/MarcoDeAgencia";

export default async function PaginaDeUsuarios({ params }: { params: Promise<{ slug: string }> }) {
  const { api, acceso, persona } = await exigirAcceso(params);
  const { agencia_id: id, nombre, slug, perfil } = acceso;
  const miembros = await leerMiembros(api, id);
  const propio = miembros.bien ? miembros.datos.find((m) => m.persona_id === persona) : undefined;
  return (
    <MarcoDeAgencia acceso={acceso} seccion="usuarios" nombre={propio?.nombre}>
      {miembros.bien ? (
        <Equipo
          agencia={{ id, nombre, slug }}
          miembros={miembros.datos}
          administra={perfil === "encargado"}
        />
      ) : (
        <Falla fallo={miembros.fallo} href={`/panel/${slug}/usuarios`} />
      )}
    </MarcoDeAgencia>
  );
}
