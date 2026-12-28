import { provincias } from "../../alta/lugares";
import { Solicitud } from "../../alta/Solicitud";
import { Encabezado } from "../../comun/Encabezado";

/** Pública y sin Clerk: quien pide el alta todavía no tiene cuenta. */
export default function PaginaDeRegistro() {
  return <Solicitud provincias={provincias()} encabezado={<Encabezado />} />;
}
