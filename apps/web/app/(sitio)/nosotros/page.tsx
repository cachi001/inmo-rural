import type { Metadata } from "next";

import { Nosotros } from "../../../publico/Portada";

export const metadata: Metadata = { title: "Sobre nosotros", robots: { index: false } };

export default function Pagina() {
  return <Nosotros />;
}
