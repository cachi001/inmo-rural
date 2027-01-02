"use client";

import { useEffect, useRef, useState, useSyncExternalStore } from "react";

import { Icono } from "../catalogo/Icono";
import { type Ficha, leerFicha } from "./api";
import e from "./publico.module.css";

const suscribir = () => () => {};
const INTERVALO = 30_000;

type Datos = Pick<Ficha, "titulo" | "url" | "referencia" | "imagenes">;

/** El servidor conserva la galería desplegable para navegar sin JavaScript. */
export function Galeria({ ficha }: { ficha: Datos }) {
  const { titulo, url, referencia, imagenes } = ficha;
  const interactiva = useSyncExternalStore(suscribir, () => true, () => false);
  const dialogo = useRef<HTMLDialogElement>(null);
  const disparador = useRef<HTMLElement>(null);
  const aviso = useRef<HTMLDivElement>(null);
  const gesto = useRef<{ x: number; y: number } | null>(null);
  const [fotos, actualizar] = useState<readonly string[]>(imagenes);
  const [actual, elegir] = useState<string>();
  const [abierta, abrir] = useState(false);
  const [verificada, confirmar] = useState(false);
  const [error, fallar] = useState(false);
  const indice = Math.max(0, fotos.findIndex((foto) => foto === actual));
  const portada = fotos[0];

  useEffect(() => {
    if (!abierta) return;
    const slug = new URL(url).pathname.split("/")[1];
    let vigente = true;
    let pendiente = false;
    async function comprobar() {
      if (pendiente || !slug || document.hidden) return;
      pendiente = true;
      try {
        const respuesta = await leerFicha(window.location.origin, slug, referencia);
        if (!vigente) return;
        const disponibles = respuesta.tipo === "ficha" && respuesta.ficha.url === url &&
          respuesta.ficha.referencia === referencia ? respuesta.ficha.imagenes : [];
        actualizar(disponibles);
        confirmar(true);
        fallar(false);
      } catch {
        if (vigente) fallar(true);
      } finally {
        pendiente = false;
      }
    }
    void comprobar();
    const reloj = setInterval(comprobar, INTERVALO);
    window.addEventListener("focus", comprobar);
    document.addEventListener("visibilitychange", comprobar);
    return () => {
      vigente = false;
      clearInterval(reloj);
      window.removeEventListener("focus", comprobar);
      document.removeEventListener("visibilitychange", comprobar);
    };
  }, [abierta, referencia, url]);

  useEffect(() => {
    if (!portada && abierta) {
      dialogo.current?.close();
      aviso.current?.focus();
    }
  }, [portada, abierta]);

  function mover(paso: number) {
    if (fotos.length > 1) elegir(fotos[(indice + paso + fotos.length) % fotos.length]);
  }

  function descartar(fuente: string) {
    actualizar((lista) => lista.filter((foto) => foto !== fuente));
  }

  function ampliar() {
    confirmar(false);
    fallar(false);
    elegir(undefined);
    abrir(true);
    dialogo.current?.showModal();
  }

  const foto = fotos[indice];
  const cantidad = fotos.length;
  const etiqueta = cantidad === 1 ? "Ver foto" : `Ver ${cantidad} fotos`;
  const cubierta = portada && (
    <>
      <img key={portada} src={portada} alt={`${titulo}, portada`} fetchPriority="high"
        ref={(imagen) => {
          if (imagen?.complete && !imagen.naturalWidth) descartar(portada);
        }}
        onError={() => descartar(portada)} />
      <span><Icono de="ampliar" />{etiqueta}</span>
    </>
  );

  return (
    <div className={e.fotos}>
      {!portada ? (
        <div className={e.sinFotos} tabIndex={-1} ref={aviso} role="status">
          <Icono de="foto" />Sin fotos publicadas
        </div>
      ) : (
        <details>
          {/* Conservar el mismo nodo evita volver a pedir la portada sin caché al hidratar. */}
          <summary ref={disparador}
            className={interactiva ? e.ampliar : undefined}
            role={interactiva ? "button" : undefined}
            aria-label={interactiva ? etiqueta : undefined}
            aria-haspopup={interactiva ? "dialog" : undefined}
            onClick={(evento) => {
              if (!interactiva) return;
              evento.preventDefault();
              ampliar();
            }}>
            {cubierta}<span>Cerrar fotos</span>
          </summary>
          {!interactiva && (
            <div className={e.galeria}>
              {fotos.slice(1).map((src, i) => (
                <img key={src} src={src} alt={`${titulo}, foto ${i + 2} de ${cantidad}`} loading="lazy" />
              ))}
            </div>
          )}
        </details>
      )}
      {(foto || abierta) && (
        <dialog ref={dialogo} aria-labelledby="titulo-galeria" className={e.visor}
          onClose={() => {
            abrir(false);
            gesto.current = null;
            disparador.current?.focus({ preventScroll: true });
          }}
          onKeyDown={(ev) => {
            if (ev.key === "ArrowLeft" || ev.key === "ArrowRight") {
              ev.preventDefault();
              mover(ev.key === "ArrowLeft" ? -1 : 1);
            }
          }}>
          <header>
            <h2 id="titulo-galeria">{titulo}</h2>
            <button type="button" aria-label="Cerrar" onClick={() => dialogo.current?.close()}><span aria-hidden="true">×</span></button>
          </header>
          {abierta && (
            <figure
              onTouchStart={(ev) => {
                const t = ev.touches[0];
                gesto.current = t && ev.touches.length === 1 ? { x: t.clientX, y: t.clientY } : null;
              }}
              onTouchCancel={() => { gesto.current = null; }}
              onTouchEnd={(ev) => {
                const inicio = gesto.current;
                gesto.current = null;
                const fin = ev.changedTouches[0];
                if (!inicio || !fin) return;
                const dx = fin.clientX - inicio.x;
                const dy = fin.clientY - inicio.y;
                if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.3) mover(dx < 0 ? 1 : -1);
                else if (dy > 75 && dy > Math.abs(dx) * 1.3) dialogo.current?.close();
              }}>
              {error ? <p role="alert">No pudimos verificar las fotos. Cerrá y volvé a intentar.</p> :
                verificada && foto ? (
                  <img key={foto} src={foto} alt={`${titulo}, foto ${indice + 1} de ${cantidad}`}
                    onError={() => descartar(foto)} />
                ) : <p role="status">Verificando fotos…</p>}
            </figure>
          )}
          <div>
            <button type="button" aria-label="Anterior" disabled={cantidad < 2 || !verificada || error}
              onClick={() => mover(-1)}>←</button>
            <b aria-live="polite" aria-atomic="true">{`Foto ${indice + 1} de ${cantidad}`}</b>
            <button type="button" aria-label="Siguiente" disabled={cantidad < 2 || !verificada || error}
              onClick={() => mover(1)}>→</button>
          </div>
        </dialog>
      )}
    </div>
  );
}
