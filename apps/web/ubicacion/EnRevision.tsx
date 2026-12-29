import Link from "next/link";

import p from "../cartera/panel.module.css";
import { dicha, type Lugar } from "./datos";
import { Mapa } from "./Mapa";
import { SoloElNombre } from "./Partes";
import u from "./ubicacion.module.css";

/** En «Revisión»: la ubicación tal como se va a publicar. Al navegador solo va la zona. */
export function EnRevision({ lugar, paraje, enlace }: { lugar: Lugar; paraje: string | undefined; enlace: string }) {
  const zona = lugar.precision === "exacta" ? undefined : lugar.punto_publico?.coordinates;
  return (
    <div className={p.box}>
      <h2>Ubicación que ve el visitante</h2>
      {lugar.precision === "exacta" ? (
        <p className={p.small}>Está guardada como exacta, y todavía no se puede publicar así.</p>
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
