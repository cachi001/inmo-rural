"use client";

import { Aviso } from "../../../../catalogo/Catalogo";
import { CATALOGO_SIN_SERVICIO } from "../../../../catalogo/disponible";

/** Si la API falla después de que el proxy la consultó. */
export default function Falla() {
  return <Aviso titulo={CATALOGO_SIN_SERVICIO} detalle="Probá de nuevo en unos minutos." />;
}
