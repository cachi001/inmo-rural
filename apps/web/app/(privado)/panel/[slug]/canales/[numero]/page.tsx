import { notFound } from "next/navigation";

import { candidatos } from "../../../../../../canales/datos";
import { EditarCanal } from "../../../../../../canales/Editar";
import { Falla } from "../../../../../../comun/pantalla/Falla";
import { falloDe } from "../../../../../../comun/resultado";
import { exigirAcceso } from "../../../../../../panel/exigirSesion";
import { leerMiembros } from "../../../../../../panel/leerMiembros";

type Params = Promise<{ slug: string; numero: string }>;

export default async function PaginaDeCanal({ params }: { params: Params }) {
  const { api, acceso } = await exigirAcceso(params);
  const { numero } = await params;
  const lugar = ([1, 2] as const).find((n) => String(n) === numero);
  if (!lugar) notFound();
  const { agencia_id: id, nombre, slug, perfil } = acceso;
  const href = `/panel/${slug}/canales`;
  if (perfil !== "encargado") return <Falla fallo={falloDe(403)} href={href} />;
  const [canales, miembros] = await Promise.all([
    api((cliente, comunes) =>
      cliente.GET("/agencias/{agenciaId}/canales", { ...comunes, params: { path: { agenciaId: id } } }),
    ),
    leerMiembros(api, id),
  ]);
  if (!canales.bien) return <Falla fallo={canales.fallo} href={href} />;
  if (!miembros.bien) return <Falla fallo={miembros.fallo} href={href} />;
  const canal = canales.datos.canales.find((c) => c.numero === lugar);
  return (
    <EditarCanal
      agencia={{ id, nombre, slug }}
      numero={lugar}
      canal={canal}
      conBajas={canales.datos.bajas.some((b) => b.canal_id === canal?.id)}
      personas={candidatos(miembros.datos).map((m) => ({ id: m.id, nombre: m.nombre }))}
    />
  );
}
