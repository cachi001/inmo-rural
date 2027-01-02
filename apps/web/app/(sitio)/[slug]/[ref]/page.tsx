import type { Metadata } from "next";

import { NOMBRE_DE_MARCA } from "../../../../comun/marca";
import { FichaPublica } from "../../../../publico/Ficha";
import { type Params, siEstaDisponible } from "../../../../publico/Pagina";

export const metadata: Metadata = {
  title: `Ficha de propiedad | ${NOMBRE_DE_MARCA}`,
  robots: { index: false },
};

/** `/<inmobiliaria>/<referencia>`: la dirección del enlace que se copia al responder (C-09) y del QR. */
export default async function PaginaDeFicha(props: Params & { searchParams?: Promise<{ volver?: string | string[] }> }) {
  const origen = await props.searchParams;
  return siEstaDisponible(props, (ficha) => <FichaPublica ficha={ficha} volver={origen?.volver} />);
}
