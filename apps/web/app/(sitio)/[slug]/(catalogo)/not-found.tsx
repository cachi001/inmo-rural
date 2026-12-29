import { Aviso } from "../../../../catalogo/Catalogo";

/** Inexistente o suspendida: el mismo aviso, sin decir cuál es. */
export default function NoEncontrada() {
  return <Aviso titulo="No encontramos esta página" detalle="Revisá el enlace o consultá a la inmobiliaria." />;
}
