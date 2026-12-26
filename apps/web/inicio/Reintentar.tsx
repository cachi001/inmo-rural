"use client";

import { useRouter } from "next/navigation";
import { useTransition } from "react";

import { BotonReintentar } from "./BotonReintentar";

export function Reintentar() {
  const router = useRouter();
  const [consultando, iniciar] = useTransition();
  return (
    <BotonReintentar
      consultando={consultando}
      alReintentar={() => iniciar(() => router.refresh())}
    />
  );
}
