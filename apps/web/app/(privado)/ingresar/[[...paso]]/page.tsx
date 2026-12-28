import { auth } from "@clerk/nextjs/server";
import { redirect } from "next/navigation";

import { avisoDeIngreso } from "../../../../ingreso/avisos";
import { Ingreso } from "../../../../ingreso/Ingreso";

export default async function Ingresar({
  searchParams,
}: {
  searchParams: Promise<{ clave?: string | string[] }>;
}) {
  const aviso = avisoDeIngreso((await searchParams).clave);
  // Después del cambio la sesión ya está cerrada, aunque su cookie dure unos segundos más.
  if (aviso) return <Ingreso aviso={aviso} />;
  // Con la sesión abierta el formulario fallaría: Clerk no inicia una segunda.
  const { userId } = await auth();
  if (userId) redirect("/panel");
  return <Ingreso />;
}
