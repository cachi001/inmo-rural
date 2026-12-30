"use client";

import "maplibre-gl/dist/maplibre-gl.css";

import type { Map as MapaDeLibre } from "maplibre-gl";
import { useEffect, useRef, useState } from "react";

import { clases } from "../comun/clases";
import { ARGENMAP, CREDITO } from "../ubicacion/mapaBase";
import e from "./catalogo.module.css";
import type { Tarjeta } from "./datos";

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
  alElegir: (referencia: string) => void;
  alFallar: () => void;
}) {
  const caja = useRef<HTMLDivElement>(null);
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
          maxZoom: 18,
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
        for (const { href, titulo, precio, punto } of propiedades) {
          if (!punto) continue;
          marco.extend(punto);
          const pin = document.createElement("button");
          pin.type = "button";
          pin.className = e.pin ?? "";
          pin.append(document.createElement("i"));
          pin.addEventListener("click", () => elegir(href));
          new libre.Marker({ element: pin }).setLngLat(punto).addTo(nuevo);
          // La biblioteca pone los suyos al agregarlo.
          pin.removeAttribute("role");
          pin.setAttribute("aria-label", `${titulo}, ${precio}`);
          pin.setAttribute("aria-pressed", "false");
          creados.set(href, pin);
        }
        // De cerca, una zona aproximada parecería exacta.
        if (!marco.isEmpty()) nuevo.fitBounds(marco, { padding: 60, duration: 0, maxZoom: 11 });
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
    const pin = elegida === undefined ? undefined : pines.current.get(elegida);
    // Al cerrar, el foco vuelve al punto que se había tocado.
    return () => {
      if (pin && (document.activeElement === document.body || document.activeElement?.closest("[data-elegida]"))) pin.focus();
    };
  }, [elegida]);

  return <div ref={caja} className={e.lienzo} />;
}

/** Las propiedades de la lista que tienen zona pública. Si el mapa no carga, lo dice y queda la lista. */
export function Mapa({ tarjetas }: { tarjetas: Tarjeta[] }) {
  const [vez, setVez] = useState(0);
  const [fallo, setFallo] = useState(false);
  const [elegida, setElegida] = useState<string>();
  const propiedad = tarjetas.find((t) => t.href === elegida);
  if (fallo) {
    return (
      <div className={clases(e.mapa, e.caido)} role="status">
        <div>
          <b>El mapa no está disponible</b>
          <p className={clases(e.tenue, e.chico)}>La lista y las propiedades se pueden usar igual.</p>
          <button
            type="button"
            className={clases(e.boton, e.segundo)}
            onClick={() => {
              setElegida(undefined);
              setVez((antes) => antes + 1);
              setFallo(false);
            }}
          >
            Probar de nuevo
          </button>
        </div>
      </div>
    );
  }
  return (
    <div
      className={e.mapa}
      onKeyDown={(evento) => {
        if (evento.key === "Escape") setElegida(undefined);
      }}
    >
      <Lienzo key={vez} tarjetas={tarjetas} elegida={elegida} alElegir={setElegida} alFallar={() => setFallo(true)} />
      {propiedad && (
        <section className={e.globo} aria-label="Propiedad elegida" aria-live="polite" data-elegida>
          <button type="button" className={e.cerrar} aria-label="Cerrar" onClick={() => setElegida(undefined)}>
            ×
          </button>
          <h2>{propiedad.titulo}</h2>
          <p className={clases(e.tenue, e.chico)}>
            {propiedad.zona} · {propiedad.superficie}
          </p>
          {propiedad.inmobiliaria && <p className={clases(e.tenue, e.chico)}>{propiedad.inmobiliaria}</p>}
          <b>{propiedad.precio}</b>
          <a href={propiedad.href}>Ver propiedad</a>
        </section>
      )}
      <span className={e.credito}>{CREDITO}</span>
    </div>
  );
}
