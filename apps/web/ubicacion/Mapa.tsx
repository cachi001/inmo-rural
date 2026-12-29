"use client";

import "maplibre-gl/dist/maplibre-gl.css";

import type { GeoJSONSource, Map as MapaDeLibre, Marker } from "maplibre-gl";
import { useEffect, useRef, useState } from "react";

import p from "../cartera/panel.module.css";
import { type Clave, METROS_MINIMOS, type Par, PUNTOS, redondear } from "./datos";
import { ARGENMAP, CREDITO } from "./mapaBase";
import u from "./ubicacion.module.css";

export type Puntos = Partial<Record<Clave, Par>>;

const ARGENTINA: [number, number] = [-63.6, -38.4];
/** Desde este acercamiento se distinguen caminos y parajes. */
const CERCA = 9;
/** Si en este tiempo no llegó ningún cuadro, se ofrece la carga a mano. */
const ESPERA = 12_000;
const TEXTOS = {
  "Map.Title": "Mapa",
  "NavigationControl.ZoomIn": "Acercar",
  "NavigationControl.ZoomOut": "Alejar",
  "CooperativeGesturesHandler.WindowsHelpText": "Usá Ctrl y la rueda para acercar el mapa",
  "CooperativeGesturesHandler.MacHelpText": "Usá ⌘ y la rueda para acercar el mapa",
  "CooperativeGesturesHandler.MobileHelpText": "Usá dos dedos para mover el mapa",
};
const CLASE: Record<Clave, string | undefined> = { privado: u.privado, publico: u.publico, entrada: u.entrada };

/** El límite de 1 km alrededor de lo privado, como polígono. */
function circulo([longitud, latitud]: Par) {
  const borde = Array.from({ length: 65 }, (_, i) => {
    const angulo = (i / 64) * 2 * Math.PI;
    return [
      longitud + (Math.cos(angulo) * METROS_MINIMOS) / (111_320 * Math.cos((latitud * Math.PI) / 180)),
      latitud + (Math.sin(angulo) * METROS_MINIMOS) / 111_320,
    ];
  });
  return {
    type: "Feature" as const,
    properties: {},
    geometry: { type: "Polygon" as const, coordinates: [borde] },
  };
}

type Listo = { mapa: MapaDeLibre; Marcador: typeof Marker };

function Lienzo({
  puntos,
  limites,
  chico,
  alPublico,
  alTocar,
  alFallar,
}: {
  puntos: Puntos;
  limites: boolean;
  chico: boolean;
  alPublico: boolean;
  alTocar: ((par: Par) => void) | undefined;
  alFallar: () => void;
}) {
  const caja = useRef<HTMLDivElement>(null);
  const [listo, setListo] = useState<Listo>();
  // El mapa se crea una sola vez: lee de acá lo último sin volver a montarse.
  const actual = useRef({ puntos, alTocar, alFallar, chico });
  useEffect(() => {
    actual.current = { puntos, alTocar, alFallar, chico };
  });

  useEffect(() => {
    let mapa: MapaDeLibre | undefined;
    let cancelado = false;
    let llego = false;
    const fallar = () => {
      if (!cancelado && !llego) actual.current.alFallar();
    };
    const reloj = setTimeout(fallar, ESPERA);
    void (async () => {
      try {
        const libre = await import("maplibre-gl");
        if (cancelado || !caja.current) return;
        libre.setWorkerUrl(new URL("maplibre-gl/dist/maplibre-gl-worker.mjs", import.meta.url).href);
        const marcados = Object.values(actual.current.puntos);
        const unico = marcados.length === 1 ? marcados[0] : undefined;
        const nuevo = new libre.Map({
          container: caja.current,
          center: unico ? [unico[0], unico[1]] : ARGENTINA,
          zoom: unico ? (actual.current.chico ? 11 : 12) : 3.4,
          minZoom: 3,
          maxZoom: 18,
          attributionControl: false,
          dragRotate: false,
          pitchWithRotate: false,
          doubleClickZoom: false,
          cooperativeGestures: true,
          locale: TEXTOS,
          // El proveedor no recibe de qué página viene el pedido.
          transformRequest: (url) => ({ url, referrerPolicy: "no-referrer" }),
          style: { version: 8, sources: { ign: ARGENMAP }, layers: [{ id: "ign", type: "raster", source: "ign" }] },
        });
        mapa = nuevo;
        nuevo.touchZoomRotate.disableRotation();
        nuevo.addControl(new libre.NavigationControl({ showCompass: false }), "top-right");
        if (marcados.length > 1) {
          const marco = new libre.LngLatBounds();
          for (const [x, y] of marcados) marco.extend([x, y]);
          const angosto = caja.current.clientWidth < 600;
          nuevo.fitBounds(marco, {
            padding: angosto ? { top: 95, bottom: 45, left: 35, right: 55 } : { top: 80, bottom: 50, left: 60, right: 60 },
            duration: 0,
            maxZoom: 13,
          });
        }
        nuevo.on("sourcedata", (evento) => {
          if (evento.sourceId === "ign" && evento.tile?.state === "loaded") llego = true;
        });
        nuevo.on("error", fallar);
        nuevo.on("click", (evento) => {
          actual.current.alTocar?.(redondear([evento.lngLat.wrap().lng, evento.lngLat.lat]));
        });
        nuevo.on("load", () => {
          nuevo.addSource("limite", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
          nuevo.addLayer({
            id: "limite-fondo",
            type: "fill",
            source: "limite",
            paint: { "fill-color": "#8c1d17", "fill-opacity": 0.08 },
          });
          nuevo.addLayer({
            id: "limite-borde",
            type: "line",
            source: "limite",
            paint: { "line-color": "#8c1d17", "line-width": 1.5, "line-dasharray": [3, 2] },
          });
          if (!cancelado) setListo({ mapa: nuevo, Marcador: libre.Marker });
        });
      } catch {
        // Sin WebGL o sin poder bajar el mapa: se carga a mano.
        fallar();
      }
    })();
    return () => {
      cancelado = true;
      clearTimeout(reloj);
      mapa?.remove();
    };
  }, []);

  const firma = JSON.stringify(puntos);
  const previos = useRef<Puntos>(undefined);
  useEffect(() => {
    if (!listo) return;
    const { mapa, Marcador } = listo;
    const marcados = Object.entries(JSON.parse(firma) as Puntos) as [Clave, [number, number]][];
    const pines = marcados.map(([clave, par]) => {
      const pin = document.createElement("div");
      pin.className = `${u.pin} ${CLASE[clave]}`;
      // La letra nombra los puntos del panel: a un visitante no le dice nada.
      if (!alPublico) pin.textContent = PUNTOS[clave].letra;
      const marcador = new Marcador({ element: pin }).setLngLat(par).addTo(mapa);
      pin.setAttribute("aria-label", alPublico ? "Zona aproximada" : PUNTOS[clave].nombre);
      return marcador;
    });
    // El punto recién marcado o escrito tiene que verse, y de cerca: en el mapa del país no se ubica un campo.
    const antes = previos.current;
    previos.current = JSON.parse(firma) as Puntos;
    const movido = antes && marcados.find(([clave, par]) => String(antes[clave]) !== String(par));
    if (movido && (mapa.getZoom() < CERCA || !mapa.getBounds().contains(movido[1]))) {
      mapa.jumpTo({ center: movido[1], zoom: Math.max(mapa.getZoom(), CERCA + 2) });
    }
    mapa.getSource<GeoJSONSource>("limite")?.setData({
      type: "FeatureCollection",
      features: limites ? marcados.filter(([clave]) => clave !== "publico").map(([, par]) => circulo(par)) : [],
    });
    return () => pines.forEach((pin) => pin.remove());
  }, [listo, firma, limites, alPublico]);

  return <div ref={caja} className={u.lienzo} data-listo={listo ? true : undefined} />;
}

/** El mapa con los puntos marcados. Si no se puede mostrar, lo dice y deja seguir. */
export function Mapa({
  puntos,
  guia,
  limites = false,
  chico = false,
  alPublico = false,
  sinMapa,
  alTocar,
  alCambiar,
}: {
  puntos: Puntos;
  guia?: string | undefined;
  limites?: boolean;
  chico?: boolean;
  /** En la ficha pública: el punto no lleva letra. */
  alPublico?: boolean;
  /** Lo que se puede hacer igual si el mapa no carga. */
  sinMapa: string;
  alTocar?: ((par: Par) => void) | undefined;
  alCambiar?: ((anda: boolean) => void) | undefined;
}) {
  const [vez, setVez] = useState(0);
  const [fallo, setFallo] = useState(false);
  const cambiar = (anda: boolean) => {
    setFallo(!anda);
    alCambiar?.(anda);
  };
  return (
    <div className={`${u.mapa} ${chico ? u.chico : ""} ${alPublico ? u.alPublico : ""}`}>
      {fallo ? (
        <div className={u.sinMapa} role="status">
          <div>
            <b>El mapa no está disponible</b>
            <p className={`${p.muted} ${p.small}`}>{sinMapa}</p>
            <button
              type="button"
              className={`${p.btn} ${p.sec}`}
              onClick={() => {
                setVez((antes) => antes + 1);
                cambiar(true);
              }}
            >
              Probar de nuevo
            </button>
          </div>
        </div>
      ) : (
        <>
          <Lienzo
            key={vez}
            puntos={puntos}
            limites={limites}
            chico={chico}
            alPublico={alPublico}
            alTocar={alTocar}
            alFallar={() => cambiar(false)}
          />
          {guia && (
            <div className={u.guia}>
              <span>{guia}</span>
            </div>
          )}
          <div className={u.credito}>{CREDITO}</div>
        </>
      )}
    </div>
  );
}
