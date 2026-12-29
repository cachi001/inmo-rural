import Link from "next/link";

import p from "../cartera/panel.module.css";
import { dicha, type Lugar } from "./datos";
import { Mapa } from "./Mapa";
import { SoloElNombre } from "./Partes";
import u from "./ubicacion.module.css";

/** En «Revisión»: la ubicación tal como se va a publicar. Al navegador no va el punto privado, y la entrada solo si se va a mostrar. */
export function EnRevision({
  lugar,
  paraje,
  enlace,
  faltantes,
}: {
  lugar: Lugar;
  paraje: string | undefined;
  enlace: string;
  /** Los de la vista previa: dicen si una exacta tiene permiso vigente. Sin ellos, no se pudo comprobar. */
  faltantes: readonly string[] | undefined;
}) {
  const zona = lugar.punto_publico?.coordinates;
  const exacta = lugar.precision === "exacta";
  const entrada = exacta && lugar.permitir_llegada ? lugar.entrada?.coordinates : undefined;
  const sinPermiso = faltantes?.includes("permiso_precision");
  const permiso = !faltantes
    ? "exacta. No pudimos comprobar el permiso del propietario"
    : sinPermiso
      ? "exacta, sin permiso vigente del propietario"
      : "exacta, con permiso del propietario";
  return (
    <div className={p.box}>
      <h2>Ubicación que ve el visitante</h2>
      {exacta && (zona ?? entrada) ? (
        <>
          <p className={p.small}>
            <b>{paraje ?? "Falta el paraje"}</b> · {permiso}
          </p>
          <Mapa
            chico
            puntos={{ ...(zona && { publico: zona }), ...(entrada && { entrada }) }}
            sinMapa={sinPermiso ? "La ubicación está guardada." : "La ubicación está guardada y se publica igual."}
          />
          <p className={`${p.muted} ${p.small} ${u.bajo}`}>
            {sinPermiso
              ? "Así no se ve en el sitio."
              : entrada
                ? "El punto privado no se publica. La entrada sí."
                : "El punto privado y la entrada no se publican."}{" "}
            <Link href={enlace}>Ver todos los puntos</Link>
          </p>
        </>
      ) : zona ? (
        <>
          <p className={p.small}>
            <b>{paraje ?? "Falta el paraje"}</b> · aproximada, por {dicha(lugar.precision)}
          </p>
          <Mapa chico puntos={{ publico: zona }} sinMapa="La zona está guardada y se publica igual." />
          <p className={`${p.muted} ${p.small} ${u.bajo}`}>
            El punto privado y la entrada no se publican. <Link href={enlace}>Ver todos los puntos</Link>
          </p>
        </>
      ) : (
        <SoloElNombre paraje={paraje}>No se marcó una zona en el mapa. Se puede publicar así.</SoloElNombre>
      )}
    </div>
  );
}
