import { currentUser } from "@clerk/nextjs/server";
import type { ReactNode } from "react";

import { exigirAcceso } from "../../../../cartera/acceso";
import { Marco } from "../../../../cartera/Marco";

export default async function MarcoDeAgencia({
  children,
  params,
}: {
  children: ReactNode;
  params: Promise<{ slug: string }>;
}) {
  const { acceso, accesos } = await exigirAcceso((await params).slug);
  // Si Clerk no responde, el panel sigue andando sin el nombre.
  const usuario = await currentUser().catch(() => null);
  return (
    <Marco acceso={acceso} accesos={accesos} persona={usuario?.fullName ?? "Tu cuenta"}>
      {children}
    </Marco>
  );
}
