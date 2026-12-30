import type { Metadata } from "next";

import { Sumar } from "../../../publico/Portada";

export const metadata: Metadata = { title: "Sumá tu inmobiliaria", robots: { index: false } };

export default function Pagina() {
  return <Sumar />;
}
