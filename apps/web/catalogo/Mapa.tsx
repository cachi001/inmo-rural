"use client";

import "maplibre-gl/dist/maplibre-gl.css";

import type { Map as MapaDeLibre } from "maplibre-gl";
import { useEffect, useRef, useState } from "react";

import { clases } from "../comun/clases";
import { CreditosArgenmap } from "../ubicacion/CreditosMapa";
import { ARGENMAP } from "../ubicacion/mapaBase";
import e from "./catalogo.module.css";
import { idDeOferta } from "./busqueda";
import { notaDelMapa, type Tarjeta } from "./datos";
import { enlaceDeFicha, Propiedad } from "./Propiedad";

const ARGENTINA: [number, number] = [-63.6, -38.4];
/** Si en este tiempo no llegó ningún cuadro, se avisa: la lista sigue abajo. */
const ESPERA = 12_000;
const TEXTOS = {
  "Map.Title": "Mapa de propiedades",
  "NavigationControl.ZoomIn": "Acercar",
  "NavigationControl.ZoomOut": "Alejar",
  "CooperativeGesturesHandler.WindowsHelpText": "Usá Ctrl y la rueda para acercar el mapa",
  "CooperativeGesturesHandler.MacHelpText": "Usá ⌘ y la rueda para acercar el mapa",
  "CooperativeGesturesHandler.MobileHelpText": "Usá dos dedos para mover el mapa",
};

function Lienzo({
  tarjetas,
  elegida,
  alElegir,
  alFallar,
}: {
  tarjetas: Tarjeta[];
  elegida: string | undefined;
  alElegir: (ruta: string) => void;
  alFallar: () => void;
}) {
  const caja = useRef<HTMLDivElement>(null);
  const [mapaActivo, marcarListo] = useState<MapaDeLibre>();
  const pines = useRef(new Map<string, HTMLButtonElement>());
  // El mapa se crea una sola vez: cada búsqueda es otra página.
  const inicial = useRef({ tarjetas, alElegir, alFallar });

  useEffect(() => {
    const { tarjetas: propiedades, alElegir: elegir, alFallar: avisar } = inicial.current;
    const creados = pines.current;
    let mapa: MapaDeLibre | undefined;
    let cancelado = false;
    let llego = false;
    const fallar = () => {
      if (!cancelado && !llego) avisar();
    };
    const reloj = setTimeout(fallar, ESPERA);
    void (async () => {
      try {
        const libre = await import("maplibre-gl");
        if (cancelado || !caja.current) return;
        libre.setWorkerUrl(new URL("maplibre-gl/dist/maplibre-gl-worker.mjs", import.meta.url).href);
        const nuevo = new libre.Map({
          container: caja.current,
          center: ARGENTINA,
          zoom: 3.4,
          minZoom: 3,
          maxZoom: 11,
          attributionControl: false,
          dragRotate: false,
          pitchWithRotate: false,
          cooperativeGestures: true,
          locale: TEXTOS,
          // El proveedor no recibe de qué página viene el pedido.
          transformRequest: (url) => ({ url, referrerPolicy: "no-referrer" }),
          style: { version: 8, sources: { ign: ARGENMAP }, layers: [{ id: "ign", type: "raster", source: "ign" }] },
        });
        mapa = nuevo;
        nuevo.touchZoomRotate.disableRotation();
        nuevo.addControl(new libre.NavigationControl({ showCompass: false }), "top-right");
        nuevo.on("sourcedata", (evento) => {
          if (evento.sourceId === "ign" && evento.tile?.state === "loaded") llego = true;
        });
        nuevo.on("error", fallar);

        const marco = new libre.LngLatBounds();
        // Por dirección: en la lista de todas, dos agencias pueden repetir una referencia.
        for (const { href, titulo, referencia, inmobiliaria, punto } of propiedades) {
          if (!punto) continue;
          marco.extend(punto);
          const pin = document.createElement("button");
          pin.type = "button";
          pin.className = e.pin ?? "";
          pin.textContent = referencia.toUpperCase();
          pin.addEventListener("click", () => {
            pin.focus({ preventScroll: true });
            elegir(href);
          });
          new libre.Marker({ element: pin }).setLngLat(punto).addTo(nuevo);
          // La biblioteca pone los suyos al agregarlo.
          pin.removeAttribute("role");
          pin.setAttribute("aria-label", [referencia.toUpperCase(), titulo, inmobiliaria].filter(Boolean).join(", "));
          pin.setAttribute("aria-controls", idDeOferta(href));
          pin.setAttribute("aria-pressed", "false");
          creados.set(href, pin);
        }
        // De cerca, una zona aproximada parecería exacta.
        if (!marco.isEmpty()) {
          nuevo.fitBounds(marco, { padding: { top: 48, bottom: 173, left: 64, right: 72 }, duration: 0, maxZoom: 11 });
        }
        marcarListo(nuevo);
      } catch {
        // Sin WebGL o sin poder bajar el mapa: queda la lista.
        fallar();
      }
    })();
    return () => {
      cancelado = true;
      clearTimeout(reloj);
      creados.clear();
      mapa?.remove();
    };
  }, []);

  useEffect(() => {
    for (const [clave, pin] of pines.current) {
      const es = clave === elegida;
      pin.setAttribute("aria-pressed", String(es));
      pin.classList.toggle(e.elegido ?? "", es);
    }
    // Si se desplazó el mapa, recuperar el punto elegido sin aumentar la precisión.
    const pin = elegida && pines.current.get(elegida);
    const punto = inicial.current.tarjetas.find((t) => t.href === elegida)?.punto;
    if (mapaActivo && pin && punto && caja.current) {
      const { x, y } = mapaActivo.project(punto);
      const { clientWidth, clientHeight } = caja.current;
      if (x < 40 || x > clientWidth - 40 || y < 26 || y > clientHeight - 145) {
        mapaActivo.easeTo({ center: punto, offset: [0, -60], duration: 0 });
      }
    }
  }, [elegida, mapaActivo]);

  return <div ref={caja} className={e.lienzo} />;
}

type Props = { tarjetas: Tarjeta[]; volver: string };

/** La dirección incluye agencia y referencia. Una referencia sola puede aparecer varias veces. */
export function Mapa({ tarjetas, volver }: Props) {
  const conZona = tarjetas.filter((t) => t.punto);
  const [fallo, fallar] = useState(false);
  const [elegida, elegir] = useState(conZona[0]?.href);
  const panel = useRef<HTMLDivElement>(null);
  const origen = useRef<HTMLElement | null>(null);
  const propiedad = conZona.find((t) => t.href === elegida);
  const visible = !fallo && conZona.length > 0;

  const reintentando = useRef(false);
  useEffect(() => {
    const restaurar = () => {
      const volver = tarjetas.find((t) => t.punto && idDeOferta(t.href) === location.hash.slice(1));
      if (volver) elegir(volver.href);
    };
    restaurar();
    window.addEventListener("hashchange", restaurar);
    return () => window.removeEventListener("hashchange", restaurar);
  }, [tarjetas]);

  useEffect(() => {
    if (!fallo && reintentando.current) {
      reintentando.current = false;
      panel.current?.focus({ preventScroll: true });
    }
  }, [fallo]);

  function seleccionar(ruta: string) {
    origen.current = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    elegir(ruta);
    panel.current?.focus({ preventScroll: true });
    panel.current?.scrollIntoView({ block: "nearest" });
  }

  function cerrar() {
    elegir(undefined);
    origen.current?.focus();
    origen.current = null;
  }

  return (
    <div className={visible ? e.dividido : undefined}>
      <section aria-label="Zonas de esta página">
        {fallo ? (
          <div className={e.caido} role="status">
            El mapa no está disponible. Los resultados siguen acá.
            <button type="button" className={clases(e.boton, e.segundo)}
              onClick={() => { reintentando.current = true; fallar(false); }}>Reintentar</button>
          </div>
        ) : !visible ? (
          <p className={e.caido} role="status">Sin zonas para mostrar. Podés consultar todas las fichas de la lista.</p>
        ) : (
          <div className={e.mapa} ref={panel} tabIndex={-1} aria-label="Mapa de propiedades" role="region"
            onKeyDown={(ev) => { if (ev.key === "Escape") cerrar(); }}>
            <Lienzo tarjetas={conZona} elegida={elegida} alElegir={seleccionar} alFallar={() => fallar(true)} />
            {propiedad && (
              <section className={e.globo} aria-label="Propiedad elegida" aria-live="polite">
                <button type="button" className={e.cerrar} aria-label="Cerrar" onClick={cerrar}><span aria-hidden="true">×</span></button>
                <div>
                  <h2>{propiedad.titulo}</h2>
                  <p>{[propiedad.inmobiliaria, propiedad.referencia.toUpperCase()].filter(Boolean).join(" · ")}</p>
                  <p>{propiedad.superficie} · {propiedad.precio}</p>
                </div>
                <a className={e.boton} href={enlaceDeFicha(propiedad.href, volver)}>Ver ficha</a>
              </section>
            )}
            <CreditosArgenmap />
          </div>
        )}
        {!fallo && <p className={clases(e.tenue, e.nota)}>{notaDelMapa(tarjetas.length - conZona.length)}</p>}
      </section>
      <ul className={clases(e.lista, visible && e.resultados)}>
        {tarjetas.map((t) => (
          <li key={t.href} className={visible && elegida === t.href ? e.seleccion : undefined}>
            <Propiedad tarjeta={t} volver={volver} compacta={visible} />
            {visible && t.punto && (
              <button type="button" className={e.localizar} aria-pressed={elegida === t.href}
                aria-label={`Ver en el mapa: ${t.titulo} · ${t.inmobiliaria ?? t.referencia}`}
                onClick={(ev) => { ev.currentTarget.focus({ preventScroll: true }); seleccionar(t.href); }}>
                Ver en el mapa
              </button>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}
