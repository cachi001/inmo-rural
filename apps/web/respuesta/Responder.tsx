"use client";

import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";

import p from "../cartera/panel.module.css";
import { crearIntentos } from "../comun/intento";
import { Aviso, Estado } from "../revision/Partes";
import { copiarRespuesta, prepararRespuesta } from "./acciones";
import { CAMBIO, type Preparada, vigenteHasta } from "./datos";
import { copiarAlTocar } from "./portapapeles";
import e from "./respuesta.module.css";

export type Elegible = { id: string; referencia: string; titulo: string; version_comercial: number };

type Paso = "preparando" | "lista" | "copiada" | "cambio" | "falla";
type Falla = { mensaje: string; repetir?: () => void };

/** Elegir la propiedad, ver el texto y copiarlo. Se copia lo que devuelve la API al revalidar, no lo mostrado. */
export function Responder({ slug, ofertas, inicial }: { slug: string; ofertas: readonly Elegible[]; inicial: string }) {
  const router = useRouter();
  const [elegida, setElegida] = useState(inicial);
  const [paso, setPaso] = useState<Paso>("preparando");
  const [preparacion, setPreparacion] = useState<Preparada>();
  const [falla, setFalla] = useState<Falla>();
  const [ocupado, setOcupado] = useState(false);
  // Una clave por intento: reintentar lo mismo no prepara ni copia dos veces.
  const preparaciones = useRef(crearIntentos());
  const copias = useRef(crearIntentos());
  const turno = useRef(0);

  async function preparar(referencia: string) {
    const oferta = ofertas.find((o) => o.referencia === referencia);
    if (!oferta) return;
    const mio = ++turno.current;
    const { clave } = preparaciones.current.para({ oferta: oferta.id, version: oferta.version_comercial });
    const r = await prepararRespuesta(slug, oferta.id, oferta.version_comercial, clave);
    // Si mientras tanto eligió otra propiedad, esta respuesta ya no sirve.
    if (mio !== turno.current) return;
    if (r.tipo === "preparada") {
      preparaciones.current.cerrar();
      setPreparacion(r.preparacion);
      setFalla(undefined);
      return setPaso("lista");
    }
    if (r.tipo === "cambio" || !r.repetible) preparaciones.current.cerrar();
    setPreparacion(undefined);
    if (r.tipo === "cambio") {
      // La página tiene una versión vieja: «Preparar de nuevo» la vuelve a leer.
      setFalla(undefined);
      return setPaso("cambio");
    }
    setFalla({ mensaje: r.mensaje, ...(r.repetible && { repetir: () => void preparar(referencia) }) });
    setPaso("falla");
  }

  useEffect(() => {
    void preparar(elegida);
    // Solo al cambiar de propiedad; `preparar` cambia en cada dibujo.
  }, [elegida]);

  function elegir(referencia: string) {
    setPaso("preparando");
    setPreparacion(undefined);
    setFalla(undefined);
    setElegida(referencia);
  }

  async function copiar() {
    if (!preparacion) return;
    setOcupado(true);
    const { clave } = copias.current.para({ id: preparacion.id, version: preparacion.version });
    const pedido = copiarRespuesta(slug, preparacion.id, preparacion.version, clave);
    const copiado = copiarAlTocar(pedido);
    const r = await pedido;
    setOcupado(false);
    if (r.tipo !== "error" || !r.repetible) copias.current.cerrar();
    if (r.tipo === "cambio") {
      // No se copia nada: el texto mostrado ya no vale.
      setPreparacion(undefined);
      setFalla(undefined);
      return setPaso("cambio");
    }
    if (r.tipo === "error") {
      setFalla({ mensaje: r.mensaje, ...(r.repetible && { repetir: () => void copiar() }) });
      return;
    }
    if (await copiado) {
      setPreparacion({ ...preparacion, texto: r.texto, version: r.version });
      setFalla(undefined);
      setPaso("copiada");
    } else {
      setPreparacion({ ...preparacion, version: r.version });
      setFalla({ mensaje: "El navegador no dejó copiar. Seleccioná el texto y copialo a mano." });
    }
  }

  /** Relee la cartera: la página vuelve a dibujarse con la versión nueva y prepara otra vez. */
  function deNuevo() {
    router.replace(`?ref=${encodeURIComponent(elegida)}`);
    router.refresh();
    // Si lo que venció fue el plazo, la versión no cambió y se prepara otra con esta misma.
    setPaso("preparando");
    void preparar(elegida);
  }

  return (
    <>
      <div className={p.bar}>
        <select className={e.elegir} aria-label="Propiedad" value={elegida} onChange={(ev) => elegir(ev.target.value)}>
          {ofertas.map((o) => (
            <option key={o.id} value={o.referencia}>
              {o.referencia.toUpperCase()} · {o.titulo}
            </option>
          ))}
        </select>
      </div>
      {paso === "cambio" && (
        <Aviso titulo={CAMBIO} tono="falla">
          <button type="button" className={`${p.btn} ${p.sec}`} onClick={deNuevo}>
            Preparar de nuevo
          </button>
        </Aviso>
      )}
      {falla && (
        <Aviso titulo={falla.mensaje} tono="falla">
          {falla.repetir && (
            <button type="button" className={`${p.btn} ${p.sec}`} onClick={falla.repetir}>
              Reintentar
            </button>
          )}
        </Aviso>
      )}
      <div className={p.cols}>
        <div className={p.box}>
          <h2>Respuesta</h2>
          <p className={e.texto} aria-busy={paso === "preparando"} aria-live="polite">
            {preparacion?.texto ?? (paso === "preparando" ? "Preparando…" : "Sin texto para copiar.")}
          </p>
          <div className={`${p.row} ${e.acciones}`}>
            <button type="button" className={p.btn} disabled={!preparacion || ocupado} onClick={() => void copiar()}>
              Copiar respuesta
            </button>
            {paso === "copiada" && (
              <span className={e.listo} role="status">
                Copiado ✓
              </span>
            )}
          </div>
        </div>
        <div className={p.box}>
          <h2>Vigencia</h2>
          {preparacion ? (
            <Estado tono="ok">{vigenteHasta(preparacion.vence_en)}</Estado>
          ) : (
            <Estado tono="rev">{paso === "preparando" ? "Comprobando" : "Sin vigencia"}</Estado>
          )}
          <p className={`${p.muted} ${p.small} ${e.nota}`}>Se comprueba de nuevo al copiar. No se guarda el destinatario.</p>
        </div>
      </div>
    </>
  );
}
