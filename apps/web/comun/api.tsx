"use client";

import { useAuth } from "@clerk/nextjs";
import { createContext, type ReactNode, use, useMemo } from "react";

import { type Api, crearApi } from "./resultado";

export const ContextoDeApi = createContext<Api | null>(null);

/** Los cambios van directo del navegador a la API: las contraseñas no pasan por el servidor web. */
export function ApiDeSesion({ children }: { children: ReactNode }) {
  const { getToken } = useAuth();
  const api = useMemo(() => crearApi(() => getToken(), ""), [getToken]);
  return <ContextoDeApi value={api}>{children}</ContextoDeApi>;
}

export function useApi(): Api {
  const api = use(ContextoDeApi);
  if (!api) throw new Error("Falta ApiDeSesion");
  return api;
}
