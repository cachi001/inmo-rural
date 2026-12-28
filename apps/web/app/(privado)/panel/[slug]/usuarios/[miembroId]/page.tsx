import { notFound } from "next/navigation";

import estilos from "../../../../../../comun/pantalla/pantalla.module.css";
import { Falla } from "../../../../../../comun/pantalla/Falla";
import { exigirAcceso } from "../../../../../../panel/exigirSesion";
import { type Accion, Integrante } from "../../../../../../panel/Integrante";
import { leerMiembros } from "../../../../../../panel/leerMiembros";
import { encargadosActivos } from "../../../../../../panel/perfiles";

const ACCIONES = ["activar", "suspender", "revocar", "perfil"] as const satisfies readonly Accion[];

export default async function PaginaDeIntegrante({
  params,
  searchParams,
}: {
  params: Promise<{ slug: string; miembroId: string }>;
  searchParams: Promise<{ accion?: string | string[] }>;
}) {
  const { api, acceso, persona } = await exigirAcceso(params);
  const [{ miembroId }, { accion }] = await Promise.all([params, searchParams]);
  const { agencia_id: id, nombre, slug } = acceso;
  const [miembro, equipo] = await Promise.all([
    api((cliente, comunes) =>
      cliente.GET("/agencias/{agenciaId}/miembros/{miembroId}", {
        ...comunes,
        params: { path: { agenciaId: id, miembroId } },
      }),
    ),
    leerMiembros(api, id),
  ]);
  // Una persona de otra inmobiliaria, o un identificador mal escrito.
  if (!miembro.bien && (miembro.fallo.estado === 404 || miembro.fallo.estado === 400)) notFound();
  const fallo = miembro.bien ? (equipo.bien ? undefined : equipo.fallo) : miembro.fallo;
  return (
    <div className={estilos.pantalla} data-ancho="">
      {miembro.bien && equipo.bien ? (
        <Integrante
          agencia={{ id, nombre, slug }}
          miembro={miembro.datos}
          unico={
            miembro.datos.perfil === "encargado" &&
            miembro.datos.estado === "activa" &&
            encargadosActivos(equipo.datos) === 1
          }
          propio={miembro.datos.persona_id === persona}
          pedida={ACCIONES.find((a) => a === accion)}
        />
      ) : (
        fallo && <Falla fallo={fallo} href={`/panel/${slug}/usuarios`} />
      )}
    </div>
  );
}
