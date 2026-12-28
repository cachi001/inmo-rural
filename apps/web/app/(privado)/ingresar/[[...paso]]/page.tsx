import { auth } from "@clerk/nextjs/server";
import { redirect } from "next/navigation";

import { Ingreso } from "../../../../ingreso/Ingreso";

export default async function Ingresar() {
  // Con la sesión abierta el formulario fallaría: Clerk no inicia una segunda.
  const { userId } = await auth();
  if (userId) redirect("/panel");
  return <Ingreso />;
}
