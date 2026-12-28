"use client";

import { type RefObject, useEffect, useRef } from "react";

/** Lleva el foco al primer campo con error, para que se vea en el teléfono. */
export function useFocoEnError(errores: unknown): RefObject<HTMLFormElement | null> {
  const formulario = useRef<HTMLFormElement>(null);
  useEffect(() => {
    formulario.current?.querySelector<HTMLElement>("[aria-invalid=true]")?.focus();
  }, [errores]);
  return formulario;
}
