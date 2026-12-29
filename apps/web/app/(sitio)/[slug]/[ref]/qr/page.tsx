import { PaginaDeCodigo } from "../../../../../publico/Ficha";
import { type Params, siEstaDisponible } from "../../../../../publico/Pagina";

/** El QR de la ficha. Si la oferta no está disponible, el mismo aviso que en la ficha y sin código. */
export default function PaginaDelQr(props: Params) {
  return siEstaDisponible(props, (ficha) => <PaginaDeCodigo ficha={ficha} />);
}
