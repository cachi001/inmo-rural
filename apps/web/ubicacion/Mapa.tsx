"use client";

import "maplibre-gl/dist/maplibre-gl.css";

import type { GeoJSONSource, Map as MapaDeLibre, Marker } from "maplibre-gl";
import { type ReactNode, useEffect, useRef, useState } from "react";

import p from "../cartera/panel.module.css";
import { afinar, contornoDe, problemaDe, puntosDelTrazo, type Trazo } from "./contorno";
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

/** El contorno y, si se está dibujando, lo que se hace con sus esquinas. */
export type Dibujo = {
  trazo: Trazo;
  /** Sin esto se ve, pero no se mueve. */
  editar?: { mover: (esquina: number, par: Par) => void; cerrar: () => void };
};
/** Para marcar las esquinas de un lote hay que verlo de cerca. */
const DE_CERCA = 17;
const AZUL = "#1d4ed8";
const ROJO = "#b3261e";

/** Lo dibujado hasta ahora: una línea mientras está abierto y una superficie cuando se cierra. */
function figura(trazo: Trazo) {
  // Cruzado se dibuja como línea: el mapa descarta una superficie que se anula a sí misma.
  const cruzado = problemaDe(trazo) !== undefined;
  const cerrado = cruzado ? undefined : contornoDe(trazo);
  const linea = cruzado ? [...trazo.vertices, ...trazo.vertices.slice(0, 1)] : trazo.vertices;
  const geometria = cerrado
    ? { type: "MultiPolygon" as const, coordinates: cerrado.coordinates as unknown as number[][][][] }
    : { type: "LineString" as const, coordinates: linea.map(([x, y]) => [x, y]) };
  const hay = Boolean(cerrado) || trazo.vertices.length > 1;
  return {
    type: "FeatureCollection" as const,
    features: hay ? [{ type: "Feature" as const, properties: {}, geometry: geometria }] : [],
  };
}

type Listo = { mapa: MapaDeLibre; Marcador: typeof Marker; encuadrar: (puntos: readonly Par[], maximo: number) => void };

function Lienzo({
  puntos,
  limites,
  chico,
  alPublico,
  dibujo,
  nombres,
  alTocar,
  alFallar,
}: {
  puntos: Puntos;
  limites: boolean;
  chico: boolean;
  alPublico: boolean;
  dibujo: Dibujo | undefined;
  nombres: Partial<Record<Clave, string>> | undefined;
  alTocar: ((par: Par) => void) | undefined;
  alFallar: () => void;
}) {
  const caja = useRef<HTMLDivElement>(null);
  const [listo, setListo] = useState<Listo>();
  // El mapa se crea una sola vez: lee de acá lo último sin volver a montarse.
  const actual = useRef({ puntos, alTocar, alFallar, chico, dibujo });
  useEffect(() => {
    actual.current = { puntos, alTocar, alFallar, chico, dibujo };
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
          // El fondo llega a 18; para acertarle a la esquina de un lote, de ahí en más se agranda.
          maxZoom: actual.current.dibujo ? 20 : 18,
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
        const angosto = caja.current.clientWidth < 600;
        const encuadrar = (lista: readonly Par[], maximo: number) => {
          const marco = new libre.LngLatBounds();
          for (const [x, y] of lista) marco.extend([x, y]);
          nuevo.fitBounds(marco, {
            padding: angosto ? { top: 95, bottom: 100, left: 35, right: 55 } : { top: 80, bottom: 100, left: 60, right: 60 },
            duration: 0,
            maxZoom: maximo,
          });
        };
        const borde = actual.current.dibujo ? puntosDelTrazo(actual.current.dibujo.trazo) : [];
        const { privado } = actual.current.puntos;
        if (borde.length > 0) encuadrar(borde, 19);
        else if (actual.current.dibujo?.editar && privado) nuevo.jumpTo({ center: [privado[0], privado[1]], zoom: DE_CERCA });
        else if (marcados.length > 1) encuadrar(marcados, 13);
        nuevo.on("sourcedata", (evento) => {
          if (evento.sourceId === "ign" && evento.tile?.state === "loaded") llego = true;
        });
        nuevo.on("error", fallar);
        nuevo.on("click", (evento) => {
          const par: Par = [evento.lngLat.wrap().lng, evento.lngLat.lat];
          actual.current.alTocar?.(actual.current.dibujo?.editar ? afinar(par) : redondear(par));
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
          nuevo.addSource("contorno", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
          nuevo.addLayer({
            id: "contorno-fondo",
            type: "fill",
            source: "contorno",
            filter: ["==", ["geometry-type"], "Polygon"],
            paint: { "fill-color": AZUL, "fill-opacity": 0.16 },
          });
          nuevo.addLayer({
            id: "contorno-borde",
            type: "line",
            source: "contorno",
            paint: { "line-color": AZUL, "line-width": 3 },
          });
          if (!cancelado) setListo({ mapa: nuevo, Marcador: libre.Marker, encuadrar });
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
  const nombrados = JSON.stringify(nombres ?? {});
  const previos = useRef<Puntos>(undefined);
  useEffect(() => {
    if (!listo) return;
    const { mapa, Marcador } = listo;
    const dichos = JSON.parse(nombrados) as Partial<Record<Clave, string>>;
    const marcados = Object.entries(JSON.parse(firma) as Puntos) as [Clave, [number, number]][];
    const pines = marcados.map(([clave, par]) => {
      const pin = document.createElement("div");
      pin.className = `${u.pin} ${CLASE[clave]}`;
      // La letra nombra los puntos del panel: a un visitante no le dice nada.
      if (!alPublico) pin.textContent = PUNTOS[clave].letra;
      const marcador = new Marcador({ element: pin }).setLngLat(par).addTo(mapa);
      pin.setAttribute("aria-label", dichos[clave] ?? (alPublico ? "Zona aproximada" : PUNTOS[clave].nombre));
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
  }, [listo, firma, limites, alPublico, nombrados]);

  const trazo = dibujo?.trazo;
  const editando = Boolean(dibujo?.editar);
  useEffect(() => {
    if (!listo || !trazo) return;
    const { mapa, Marcador } = listo;
    const pintar = (este: Trazo) => {
      const color = problemaDe(este) ? ROJO : AZUL;
      mapa.getSource<GeoJSONSource>("contorno")?.setData(figura(este));
      mapa.setPaintProperty("contorno-fondo", "fill-color", color);
      mapa.setPaintProperty("contorno-borde", "line-color", color);
    };
    pintar(trazo);
    if (!editando) return;
    const cierra = !trazo.cerrado && trazo.vertices.length > 2;
    const mal = problemaDe(trazo) !== undefined;
    const esquinas = trazo.vertices.map(([x, y], i) => {
      const esquina = document.createElement("div");
      esquina.className = `${u.esquina} ${i === 0 && cierra ? u.primera : ""} ${mal ? u.mal : ""}`;
      const marcador = new Marcador({ element: esquina, draggable: true }).setLngLat([x, y]).addTo(mapa);
      esquina.setAttribute("aria-label", `Esquina ${i + 1}`);
      const donde = (): Par => afinar([marcador.getLngLat().lng, marcador.getLngLat().lat]);
      marcador.on("drag", () => pintar({ ...trazo, vertices: trazo.vertices.map((v, j) => (j === i ? donde() : v)) }));
      marcador.on("dragend", () => actual.current.dibujo?.editar?.mover(i, donde()));
      esquina.addEventListener("click", (evento) => {
        // Tocar una esquina no marca otra encima.
        evento.stopPropagation();
        if (i === 0 && cierra) actual.current.dibujo?.editar?.cerrar();
      });
      return marcador;
    });
    return () => esquinas.forEach((esquina) => esquina.remove());
  }, [listo, trazo, editando]);

  // Al empezar a dibujar, el mapa se acerca a lo que hay que marcar.
  const yaEditaba = useRef(editando);
  useEffect(() => {
    if (!listo) return;
    const empieza = editando && !yaEditaba.current;
    yaEditaba.current = editando;
    if (!empieza || !actual.current.dibujo) return;
    const { mapa, encuadrar } = listo;
    const borde = puntosDelTrazo(actual.current.dibujo.trazo);
    const centro = actual.current.puntos.privado;
    if (borde.length > 0) encuadrar(borde, 19);
    else if (centro) mapa.jumpTo({ center: [centro[0], centro[1]], zoom: Math.max(mapa.getZoom(), DE_CERCA) });
  }, [listo, editando]);

  return <div ref={caja} className={`${u.lienzo} ${editando ? u.dibujando : ""}`} data-listo={listo ? true : undefined} />;
}

/** El mapa con los puntos marcados. Si no se puede mostrar, lo dice y deja seguir. */
export function Mapa({
  puntos,
  guia,
  limites = false,
  chico = false,
  alPublico = false,
  dibujo,
  herramientas,
  nombres,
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
  dibujo?: Dibujo | undefined;
  /** Los botones para dibujar, sobre el mapa. */
  herramientas?: ReactNode;
  /** Cómo se llama cada punto para quien usa lector de pantalla. */
  nombres?: Partial<Record<Clave, string>>;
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
            dibujo={dibujo}
            nombres={nombres}
            alTocar={alTocar}
            alFallar={() => cambiar(false)}
          />
          {guia && (
            <div className={u.guia}>
              <span>{guia}</span>
            </div>
          )}
          {herramientas && <div className={u.herramientas}>{herramientas}</div>}
          <div className={u.credito}>{CREDITO}</div>
        </>
      )}
    </div>
  );
}
