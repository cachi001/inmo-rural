"use client";

import { useRouter } from "next/navigation";
import { useEffect, useRef, useState, useSyncExternalStore } from "react";

import p from "../cartera/panel.module.css";
import { crearIntentos } from "../comun/intento";
import { Aviso, Estado } from "../revision/Partes";
import { copiarRespuesta, prepararRespuesta } from "./acciones";
import { abrirMenu, type Comprobada, comprobada, puedeCompartir, sigueValiendo } from "./compartir";
import { type AlCopiar, CAMBIO, conSaludo, type Preparada, SIN_CONFIRMAR, vigenteHasta } from "./datos";
import { copiarAlTocar } from "./portapapeles";
import e from "./respuesta.module.css";

export type Elegible = { id: string; referencia: string; titulo: string; version_comercial: number };

type Paso = "preparando" | "lista" | "copiada" | "compartida" | "cambio" | "falla";
type Falla = { mensaje: string; repetir?: () => void };

const sinCambios = () => () => undefined;

/** Elegir la propiedad, ver el texto y copiarlo o compartirlo. Sale lo que devuelve la API al revalidar, no lo mostrado. */
export function Responder({ slug, ofertas, inicial }: { slug: string; ofertas: readonly Elegible[]; inicial: string }) {
  const router = useRouter();
  const [elegida, setElegida] = useState(inicial);
  const [paso, setPaso] = useState<Paso>("preparando");
  const [preparacion, setPreparacion] = useState<Preparada>();
  const [falla, setFalla] = useState<Falla>();
  const [ocupado, setOcupado] = useState<"copiar" | "compartir">();
  // Comprobada hace instantes: el próximo toque en «Compartir ahora» abre el menú sin esperar.
  const [pendiente, setPendiente] = useState<Comprobada>();
  // En el servidor no se sabe si el navegador comparte: el botón aparece ya en el navegador.
  const comparte = useSyncExternalStore(sinCambios, puedeCompartir, () => false);
  // Una clave por intento: reintentar lo mismo no prepara ni copia dos veces.
  const preparaciones = useRef(crearIntentos());
  const copias = useRef(crearIntentos());
  const turno = useRef(0);

  async function preparar(referencia: string) {
    const oferta = ofertas.find((o) => o.referencia === referencia);
    if (!oferta) return;
    const mio = ++turno.current;
    const { clave } = preparaciones.current.para({ oferta: oferta.id, version: oferta.version_comercial });
    // Sin señal, la acción ni siquiera responde: se reintenta con la misma clave.
    const r = await prepararRespuesta(slug, oferta.id, oferta.version_comercial, clave).catch(() => SIN_CONFIRMAR);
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

  useEffect(() => {
    if (!pendiente) return;
    const plazo = setTimeout(() => setPendiente(undefined), pendiente.hasta - Date.now());
    return () => clearTimeout(plazo);
  }, [pendiente]);

  function elegir(referencia: string) {
    turno.current++;
    setPendiente(undefined);
    setPaso("preparando");
    setPreparacion(undefined);
    setFalla(undefined);
    setElegida(referencia);
  }

  /** E04_06: la API vuelve a comprobar y devuelve el texto. Copiar y compartir son la misma salida. */
  function pedirSalida(actual: Preparada): Promise<AlCopiar> {
    const { clave } = copias.current.para({ id: actual.id, version: actual.version });
    return copiarRespuesta(slug, actual.id, actual.version, clave).catch(() => SIN_CONFIRMAR);
  }

  /** Cierra el intento y avisa si no salió nada. */
  function rechazada(r: AlCopiar, repetir: () => void): r is Exclude<AlCopiar, { tipo: "copiar" }> {
    if (r.tipo !== "error" || !r.repetible) copias.current.cerrar();
    if (r.tipo === "cambio") {
      // No sale nada: el texto mostrado ya no vale.
      setPreparacion(undefined);
      setPendiente(undefined);
      setFalla(undefined);
      setPaso("cambio");
    } else if (r.tipo === "error") {
      setFalla({ mensaje: r.mensaje, ...(r.repetible && { repetir }) });
    }
    return r.tipo !== "copiar";
  }

  async function copiar() {
    if (!preparacion) return;
    const mio = turno.current;
    setOcupado("copiar");
    setPendiente(undefined);
    const pedido = pedirSalida(preparacion);
    const copiado = copiarAlTocar(pedido.then((r) => (r.tipo === "copiar" ? { ...r, texto: conSaludo(r.texto) } : r)));
    const r = await pedido;
    setOcupado(undefined);
    // Si mientras tanto eligió otra propiedad, la respuesta de la anterior no se muestra bajo la nueva.
    if (mio !== turno.current || rechazada(r, () => void copiar())) return;
    const salio = await copiado;
    if (mio !== turno.current) return;
    if (salio) {
      setPreparacion({ ...preparacion, texto: r.texto, version: r.version });
      setFalla(undefined);
      setPaso("copiada");
    } else {
      setPreparacion({ ...preparacion, version: r.version });
      setFalla({ mensaje: "El navegador no dejó copiar. Seleccioná el texto y copialo a mano." });
    }
  }

  async function compartir() {
    if (!preparacion) return;
    setFalla(undefined);
    setPaso("lista");
    if (sigueValiendo(pendiente, preparacion.id, Date.now())) {
      setPendiente(undefined);
      return mostrar(await abrirMenu(pendiente.texto));
    }
    const mio = turno.current;
    setOcupado("compartir");
    setPendiente(undefined);
    const r = await pedirSalida(preparacion);
    setOcupado(undefined);
    // Si mientras tanto eligió otra propiedad, no se comparte la anterior.
    if (mio !== turno.current || rechazada(r, () => void compartir())) return;
    setPreparacion({ ...preparacion, texto: r.texto, version: r.version });
    const texto = conSaludo(r.texto);
    const resultado = await abrirMenu(texto);
    if (resultado === "falta_toque") setPendiente(comprobada(preparacion.id, texto, preparacion.vence_en, Date.now()));
    else mostrar(resultado);
  }

  function mostrar(resultado: Awaited<ReturnType<typeof abrirMenu>>) {
    if (resultado === "compartida") setPaso("compartida");
    else if (resultado !== "cerrado") setFalla({ mensaje: "No se pudo compartir. Usá «Copiar respuesta»." });
  }

  /** Relee la cartera: la página vuelve a dibujarse con la versión nueva y prepara otra vez. */
  function deNuevo() {
    router.replace(`?ref=${encodeURIComponent(elegida)}`);
    router.refresh();
    // Si lo que venció fue el plazo, la versión no cambió y se prepara otra con esta misma.
    setPendiente(undefined);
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
      {pendiente && <Aviso titulo="Ya está comprobada. Tocá «Compartir ahora»." />}
      <div className={p.cols}>
        <div className={p.box}>
          <h2>Respuesta</h2>
          <p className={e.texto} aria-busy={paso === "preparando"} aria-live="polite">
            {preparacion ? conSaludo(preparacion.texto) : paso === "preparando" ? "Preparando…" : "Sin texto para copiar."}
          </p>
          <div className={`${p.row} ${e.acciones}`}>
            <button type="button" className={p.btn} disabled={!preparacion || !!ocupado} onClick={() => void copiar()}>
              Copiar respuesta
            </button>
            {comparte && (
              <button
                type="button"
                className={`${p.btn} ${p.sec}`}
                disabled={!preparacion || !!ocupado}
                onClick={() => void compartir()}
              >
                {ocupado === "compartir" ? "Comprobando…" : pendiente ? "Compartir ahora" : "Compartir"}
              </button>
            )}
            {(paso === "copiada" || paso === "compartida") && (
              <span className={e.listo} role="status">
                {paso === "copiada" ? "Copiado ✓" : "Listo ✓"}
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
          <p className={`${p.muted} ${p.small} ${e.nota}`}>Se comprueba de nuevo al copiar o compartir. No se guarda el destinatario.</p>
        </div>
      </div>
    </>
  );
}
