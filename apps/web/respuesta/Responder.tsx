"use client";

import { useRouter } from "next/navigation";
import { useEffect, useRef, useState, useSyncExternalStore } from "react";

import p from "../cartera/panel.module.css";
import { crearIntentos } from "../comun/intento";
import { Aviso, Estado } from "../revision/Partes";
import { copiarRespuesta, prepararRespuesta } from "./acciones";
import { abrirMenu, puedeCompartir } from "./compartir";
import { type AlCopiar, conSaludo, type Preparada, SIN_CONFIRMAR, vigenteHasta } from "./datos";
import { copiarAlTocar } from "./portapapeles";
import e from "./respuesta.module.css";

export type Elegible = { id: string; referencia: string; titulo: string; version_comercial: number };

type Paso = "preparando" | "lista" | "copiada" | "compartida" | "cambio" | "falla";
type Falla = { mensaje: string; detalle?: string; repetir?: () => void };
type Operacion = "copiar" | "compartir";

const sinCambios = () => () => undefined;

/** Elegir la propiedad, ver el texto y copiarlo o compartirlo. Sale lo que devuelve la API al revalidar, no lo mostrado. */
export function Responder({ slug, ofertas, inicial }: { slug: string; ofertas: readonly Elegible[]; inicial: string }) {
  const router = useRouter();
  const [elegida, setElegida] = useState(inicial);
  const [paso, setPaso] = useState<Paso>("preparando");
  const [preparacion, setPreparacion] = useState<Preparada>();
  const [falla, setFalla] = useState<Falla>();
  const [ocupado, setOcupado] = useState<Operacion>();
  const [alternativa, setAlternativa] = useState(false);
  // Cubre dos eventos seguidos incluso antes de que React deshabilite los controles.
  const enCurso = useRef(false);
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

  function elegir(referencia: string) {
    if (enCurso.current) return;
    turno.current++;
    setAlternativa(false);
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

  async function salir(accion: Operacion) {
    if (!preparacion || enCurso.current) return;
    enCurso.current = true;
    const mio = turno.current;
    setOcupado(accion);
    setAlternativa(false);
    setFalla(undefined);
    // Durante un reintento todavía no sabemos si el texto anterior es válido.
    setPaso((anterior) => anterior === "falla" ? anterior : "lista");

    try {
      // Incluso después de un menú bloqueado se consulta de nuevo a E04_06.
      const pedido = pedirSalida(preparacion);
      // El portapapeles con ClipboardItem se inicia dentro del gesto del usuario.
      const escritura = accion === "copiar"
        ? copiarAlTocar(pedido.then((r) => r.tipo === "copiar" ? { ...r, texto: conSaludo(r.texto) } : r))
        : undefined;
      const [r, copiado] = await Promise.all([pedido, escritura]);
      if (mio !== turno.current) return;
      if (r.tipo !== "error" || !r.repetible) copias.current.cerrar();
      if (r.tipo === "cambio") {
        setPreparacion(undefined);
        return setPaso("cambio");
      }
      if (r.tipo === "error") {
        // Se conserva la versión para reintentar con la misma clave, sin mostrar su texto.
        setPaso("falla");
        const sinConfirmar = r.mensaje === SIN_CONFIRMAR.mensaje;
        setFalla({
          mensaje: sinConfirmar ? "No pudimos confirmarlo." : r.mensaje,
          ...(sinConfirmar && { detalle: "Revisá la conexión y volvé a intentarlo." }),
          ...(r.repetible && { repetir: () => void salir(accion) }),
        });
        return;
      }

      // Si el teléfono no permite la operación, el servidor igualmente avanzó de versión.
      setPreparacion({ ...preparacion, texto: r.texto, version: r.version });
      setPaso("lista");
      if (accion === "copiar") {
        if (copiado) return setPaso("copiada");
        setFalla({
          mensaje: "El navegador no permitió copiar.",
          detalle: "Revisá el permiso del portapapeles y volvé a tocar «Copiar respuesta».",
        });
        return;
      }

      const resultado = await abrirMenu(conSaludo(r.texto));
      if (mio !== turno.current) return;
      if (resultado === "compartida") setPaso("compartida");
      else if (resultado !== "cerrado") setAlternativa(true);
    } finally {
      enCurso.current = false;
      setOcupado(undefined);
    }
  }

  /** Relee la cartera: la página vuelve a dibujarse con la versión nueva y prepara otra vez. */
  function deNuevo() {
    router.replace(`?ref=${encodeURIComponent(elegida)}`);
    router.refresh();
    // Si lo que venció fue el plazo, la versión no cambió y se prepara otra con esta misma.
    setAlternativa(false);
    setPaso("preparando");
    void preparar(elegida);
  }

  const visible = paso === "falla" ? undefined : preparacion;
  const referencia = elegida.toUpperCase();

  return (
    <>
      <div className={p.bar}>
        <select className={e.elegir} aria-label="Propiedad" value={elegida} disabled={!!ocupado} onChange={(ev) => elegir(ev.target.value)}>
          {ofertas.map((o) => (
            <option key={o.id} value={o.referencia}>
              {o.referencia.toUpperCase()} · {o.titulo}
            </option>
          ))}
        </select>
      </div>
      {paso === "cambio" && (
        <Aviso titulo="La propiedad cambió." tono="falla">
          <p>Prepará una respuesta nueva antes de continuar.</p>
          <button type="button" className={`${p.btn} ${p.sec} ${e.repetir}`} onClick={deNuevo}>
            Preparar de nuevo
          </button>
        </Aviso>
      )}
      {falla && (
        <Aviso titulo={falla.mensaje} tono="falla">
          {falla.detalle && <p>{falla.detalle}</p>}
          {falla.repetir && (
            <button type="button" className={`${p.btn} ${p.sec} ${e.repetir}`} onClick={falla.repetir}>
              Reintentar
            </button>
          )}
        </Aviso>
      )}
      {alternativa && (
        <Aviso titulo="El teléfono no abrió el menú.">
          <p role="status">No se compartió nada. Tocá «Copiar respuesta» para volver a comprobar la propiedad y copiar el texto.</p>
        </Aviso>
      )}
      <div className={p.cols}>
        <div className={p.box}>
          <h2>Respuesta</h2>
          <p className={e.texto} aria-busy={paso === "preparando"} aria-live="polite">
            {visible ? conSaludo(visible.texto) : paso === "preparando" ? "Preparando…" : "Sin texto para copiar."}
          </p>
          <div className={`${p.row} ${e.acciones}`}>
            <button type="button" className={p.btn} disabled={!visible || !!ocupado} onClick={() => void salir("copiar")}>
              {ocupado === "copiar" ? "Copiando…" : "Copiar respuesta"}
            </button>
            {comparte && (
              <button
                type="button"
                className={`${p.btn} ${p.sec}`}
                disabled={!visible || !!ocupado}
                onClick={() => void salir("compartir")}
              >
                {ocupado === "compartir" ? "Comprobando…" : "Compartir"}
              </button>
            )}
            {(paso === "copiada" || paso === "compartida") && (
              <span className={e.listo} role="status">
                {paso === "copiada" ? "Respuesta copiada" : "Listo"} · {referencia}
              </span>
            )}
          </div>
        </div>
        <div className={p.box}>
          <h2>Vigencia</h2>
          {visible ? (
            <Estado tono="ok">{vigenteHasta(visible.vence_en)}</Estado>
          ) : (
            <Estado tono="rev">{paso === "preparando" ? "Comprobando" : paso === "falla" ? "Sin confirmar" : "Sin vigencia"}</Estado>
          )}
          <p className={`${p.muted} ${p.small} ${e.nota}`}>Se comprueba de nuevo al copiar o compartir. No se guarda el destinatario.</p>
        </div>
      </div>
    </>
  );
}
