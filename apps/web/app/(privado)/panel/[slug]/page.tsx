import { auth } from "@clerk/nextjs/server";
import { notFound, redirect } from "next/navigation";

import { consultarSesion } from "../../../../ingreso/consultarSesion";
import estilos from "../../../../ingreso/ingreso.module.css";
import { Tarjeta } from "../../../../ingreso/Tarjeta";

/** Entrada a una inmobiliaria, hasta que sus pantallas lleguen con las próximas fichas. */
export default async function PaginaDeAgencia({ params }: { params: Promise<{ slug: string }> }) {
  const { getToken } = await auth.protect();
  const token = await getToken();
  const sesion = token
    ? await consultarSesion(process.env.INMORURAL_API_URL ?? "http://api:8000", token)
    : ({ tipo: "falla" } as const);
  if (sesion.tipo !== "accesos") redirect("/panel");
  const { slug } = await params;
  const acceso = sesion.accesos.find((a) => a.slug === slug);
  if (!acceso) notFound();
  return (
    <Tarjeta titulo={acceso.nombre} bajada="Todavía no hay nada para mostrar acá.">
      <div className={estilos.acciones}>
        <a className={estilos.segundo} href="/panel">
          Cambiar de inmobiliaria
        </a>
      </div>
    </Tarjeta>
  );
}
