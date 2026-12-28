import estilos from "../../../../../comun/pantalla/pantalla.module.css";
import { Falla } from "../../../../../comun/pantalla/Falla";
import { Equipo } from "../../../../../panel/Equipo";
import { exigirAcceso } from "../../../../../panel/exigirSesion";
import { leerMiembros } from "../../../../../panel/leerMiembros";

export default async function PaginaDeUsuarios({ params }: { params: Promise<{ slug: string }> }) {
  const { api, acceso } = await exigirAcceso(params);
  const { agencia_id: id, nombre, slug, perfil } = acceso;
  const miembros = await leerMiembros(api, id);
  return (
    <div className={estilos.pantalla} data-ancho="">
      {miembros.bien ? (
        <Equipo
          agencia={{ id, nombre, slug }}
          miembros={miembros.datos}
          administra={perfil === "encargado"}
        />
      ) : (
        <Falla fallo={miembros.fallo} href={`/panel/${slug}/usuarios`} />
      )}
    </div>
  );
}
