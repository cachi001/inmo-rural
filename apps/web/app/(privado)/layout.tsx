import { ClerkProvider } from "@clerk/nextjs";
import { headers } from "next/headers";
import type { ReactNode } from "react";

import { ApiDeSesion } from "../../comun/api";
import { clavePublicable } from "../../comun/clerk";

export default async function Privado({ children }: { children: ReactNode }) {
  const nonce = (await headers()).get("x-nonce") ?? "";
  return (
    <ClerkProvider
      publishableKey={clavePublicable()}
      nonce={nonce}
      signInUrl="/ingresar"
      signInFallbackRedirectUrl="/panel"
      afterSignOutUrl="/ingresar"
    >
      <ApiDeSesion>{children}</ApiDeSesion>
    </ClerkProvider>
  );
}
