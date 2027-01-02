import type { Metadata } from "next";

import { NOMBRE_DE_MARCA } from "../../../../../comun/marca";
import { PaginaDeCodigo } from "../../../../../publico/Ficha";
import { type Params, siEstaDisponible } from "../../../../../publico/Pagina";

export const metadata: Metadata = {
  title: `Código QR de propiedad | ${NOMBRE_DE_MARCA}`,
  robots: { index: false },
};

/** El QR de la ficha. Si la oferta no está disponible, el mismo aviso que en la ficha y sin código. */
export default function PaginaDelQr(props: Params) {
  return siEstaDisponible(props, (ficha) => <PaginaDeCodigo ficha={ficha} />);
}
