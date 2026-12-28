import { redirect } from "next/navigation";

import { exigirAcceso } from "../../../../panel/exigirSesion";

/** Entrada a una inmobiliaria: lleva a la primera pantalla de cada perfil. */
export default async function PaginaDeAgencia({ params }: { params: Promise<{ slug: string }> }) {
  const { acceso } = await exigirAcceso(params);
  redirect(`/panel/${acceso.slug}/${acceso.perfil === "colaborador" ? "inmobiliaria" : "usuarios"}`);
}
