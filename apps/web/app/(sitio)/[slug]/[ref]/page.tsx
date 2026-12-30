import { FichaPublica } from "../../../../publico/Ficha";
import { type Params, siEstaDisponible } from "../../../../publico/Pagina";

/** `/<inmobiliaria>/<referencia>`: la dirección del enlace que se copia al responder (C-09) y del QR. */
export default function PaginaDeFicha(props: Params) {
  return siEstaDisponible(props, (ficha) => <FichaPublica ficha={ficha} />);
}
