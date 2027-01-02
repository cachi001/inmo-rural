"use client";

import "maplibre-gl/dist/maplibre-gl.css";

import type { Map as MapaDeLibre, StyleSpecification } from "maplibre-gl";
import { useCallback, useEffect, useRef, useState } from "react";

import { CreditosRecorrido } from "../ubicacion/CreditosMapa";
import type { Recorrido } from "./api";
import { alDejarLaPagina } from "./ciclo";
import { cajaDe, ESTADOS, filaDe, ladosDe, limiteDe, nombreDeVista } from "./datos";
import { type Fondo, fondosDe, RELIEVE } from "./fuentes";
import { PanelDeFicha } from "./PanelDeFicha";
import e from "./recorrido.module.css";
import { teselasDelVisor } from "./teselas";

type Vista = "campo" | "arriba" | "zona";

/** Si en este tiempo no llegó ninguna imagen, se avisa: los datos siguen a la vista. */
const ESPERA = 20_000;
const INCLINACION = 52;
/** Alcanza para la vista «La zona» en el teléfono. */
const ZOOM_MINIMO = 12.4;
const RUMBO = -35;
const TEXTOS = { "Map.Title": "Mapa en tres dimensiones" };

const quieto = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/** Cada lote con su estado; una propiedad suelta, su contorno. Sin contorno no se dibuja nada. */
function figuras(recorrido: Recorrido) {
  const conEstado = recorrido.lotes.length
    ? recorrido.lotes.map((l) => ({ ref: l.referencia, contorno: l.contorno, color: ESTADOS[l.estado].color }))
    : [{ ref: recorrido.referencia, contorno: recorrido.contorno, color: ESTADOS.disponible.color }];
  return {
    type: "FeatureCollection" as const,
    features: conEstado.flatMap(({ ref, contorno, color }) =>
      contorno
        ? [
            {
              type: "Feature" as const,
              properties: { ref, color },
              geometry: { type: "MultiPolygon" as const, coordinates: contorno.coordinates as number[][][][] },
            },
          ]
        : [],
    ),
  };
}

const fuentesDe = (fondos: Fondo[]) => Object.fromEntries(fondos.map((f) => [f.id, f.fuente]));
const capaDe = (f: Fondo) => ({ id: f.id, type: "raster" as const, source: f.id });

function estiloDe(recorrido: Recorrido, fondos: Fondo[]): StyleSpecification {
  return {
    version: 8,
    sources: { ...fuentesDe(fondos), relieve: RELIEVE, lotes: { type: "geojson", data: figuras(recorrido) } },
    layers: [
      ...fondos.map(capaDe),
      { id: "lotes-fondo", type: "fill", source: "lotes", paint: { "fill-color": ["get", "color"], "fill-opacity": 0.38 } },
      { id: "lotes-borde", type: "line", source: "lotes", paint: { "line-color": ["get", "color"], "line-width": 3 } },
      { id: "elegido", type: "line", source: "lotes", filter: ["==", ["get", "ref"], ""], paint: { "line-color": "#fff", "line-width": 3 } },
    ],
    terrain: { source: "relieve", exaggeration: 1.3 },
    sky: { "sky-color": "#9fc0d8", "horizon-color": "#e8eee6", "fog-color": "#dfe6dc", "fog-ground-blend": 0.8 },
  };
}

type Control = { ver: (vista: Vista) => void; acercar: (cuanto: number) => void; elegir: (referencia: string) => void };

function Lienzo({
  recorrido,
  clave,
  alElegir,
  alFallar,
  alUsarAbiertas,
  alListo,
}: {
  recorrido: Recorrido;
  clave: string | undefined;
  alElegir: (referencia: string) => void;
  alFallar: () => void;
  alUsarAbiertas: () => void;
  alListo: (control: Control) => void;
}) {
  const caja = useRef<HTMLDivElement>(null);
  const [sesion, reanudar] = useState(0);
  const camara = useRef<{ center: [number, number]; zoom: number; pitch: number; bearing: number } | undefined>(undefined);
  const ultimaVista = useRef<Vista>("campo");
  // Una carga por documento o restauración desde el historial.
  const inicial = useRef({ recorrido, clave, alElegir, alFallar, alUsarAbiertas, alListo });

  useEffect(() => {
    const { recorrido: datos, clave: llave, alElegir: elegir, alFallar: avisar, alUsarAbiertas: cambiar, alListo: listo } = inicial.current;
    let mapa: MapaDeLibre | undefined;
    let teselas: ReturnType<typeof teselasDelVisor> | undefined;
    let cancelado = false;
    let llego = false;
    const fallar = () => {
      if (!cancelado && !llego) avisar();
    };
    let reloj = setTimeout(fallar, ESPERA);
    void (async () => {
      try {
        const libre = await import("maplibre-gl");
        if (cancelado || !caja.current) return;
        libre.setWorkerUrl(new URL("maplibre-gl/dist/maplibre-gl-worker.mjs", import.meta.url).href);
        const aproximada = datos.precision !== "exacta";
        const conDibujo = figuras(datos).features.length > 0;
        const centro = datos.punto.coordinates as [number, number];
        let conEsri = Boolean(llave);
        const [[oeste, sur], [este, norte]] = limiteDe(datos);
        const entre = (valor: number, min: number, max: number) => Math.min(max, Math.max(min, valor));
        teselas = teselasDelVisor(libre);
        const nuevo = new libre.Map({
          container: caja.current,
          center: centro,
          zoom: aproximada ? 12.4 : 15.5,
          pitch: INCLINACION,
          bearing: RUMBO,
          maxPitch: 75,
          maxZoom: 19,
          // No se puede recorrer el mapa entero: solo la propiedad y sus alrededores.
          transformConstrain: (donde, zoom) => ({
            center: new libre.LngLat(entre(donde.lng, oeste, este), entre(donde.lat, sur, norte)),
            zoom: entre(zoom, ZOOM_MINIMO, 19),
          }),
          attributionControl: false,
          fadeDuration: quieto() ? 0 : 300,
          locale: TEXTOS,
          transformRequest: teselas.transformar,
          style: estiloDe(datos, fondosDe(llave)),
        });
        mapa = nuevo;

        const angosto = caja.current.clientWidth < 900;
        if (conDibujo && !aproximada) {
          nuevo.fitBounds(cajaDe(datos), {
            padding: angosto
              ? { top: 80, bottom: 240, left: 16, right: 16 }
              : { top: 80, bottom: 110, left: 290, right: caja.current.clientWidth < 1200 ? 90 : 400 },
            pitch: INCLINACION,
            bearing: RUMBO,
            maxZoom: 17,
            duration: 0,
          });
        }
        const inicio = { center: nuevo.getCenter(), zoom: nuevo.getZoom(), pitch: INCLINACION, bearing: RUMBO };

        if (camara.current) nuevo.jumpTo(camara.current);

        let fallas = 0;
        // Ni los contornos locales ni el relieve confirman que haya llegado la imagen de fondo.
        nuevo.on("sourcedata", ({ tile, sourceId }) => {
          if (tile?.state !== "loaded") return;
          if (conEsri ? sourceId === "esri" : sourceId === "ign" || sourceId === "sentinel") {
            llego = true;
            clearTimeout(reloj);
          }
        });
        nuevo.on("error", (evento) => {
          // Los errores de una tesela llevan la clave en la dirección: no se escriben en ningún lado.
          const origen = "sourceId" in evento ? evento.sourceId : undefined;
          if (cancelado || !conEsri || origen !== "esri" || ++fallas < (llego ? 40 : 6)) return;
          conEsri = false;
          llego = false;
          clearTimeout(reloj);
          reloj = setTimeout(fallar, ESPERA);
          inicial.current.clave = undefined;
          const abiertas = fondosDe(undefined);
          for (const f of abiertas) {
            nuevo.addSource(f.id, f.fuente);
            nuevo.addLayer(capaDe(f), "lotes-fondo");
          }
          nuevo.removeLayer("esri");
          nuevo.removeSource("esri");
          cambiar();
        });
        nuevo.on("click", "lotes-fondo", (evento) => {
          const ref: unknown = evento.features?.[0]?.properties["ref"];
          if (typeof ref === "string" && datos.lotes.length) elegir(ref);
        });

        const etiquetas = new Map<string, HTMLButtonElement>();
        for (const lote of datos.lotes) {
          const vertices = lote.contorno?.coordinates[0]?.[0]?.slice(0, -1) ?? [];
          const medio = vertices.length
            ? ([0, 1].map((i) => vertices.reduce((suma, v) => suma + (v[i] ?? 0), 0) / vertices.length) as [number, number])
            : (lote.punto?.coordinates as [number, number] | undefined);
          if (!medio) continue;
          const boton = document.createElement("button");
          boton.type = "button";
          boton.className = e.etiqueta ?? "";
          boton.dataset["estado"] = lote.estado;
          boton.textContent = lote.numero;
          boton.addEventListener("click", () => elegir(lote.referencia));
          new libre.Marker({ element: boton }).setLngLat(medio).addTo(nuevo);
          // La biblioteca pone los suyos al agregarlo.
          boton.removeAttribute("role");
          boton.setAttribute("aria-label", `Lote ${lote.numero}, ${ESTADOS[lote.estado].texto}`);
          etiquetas.set(lote.referencia, boton);
        }
        if (aproximada || (!conDibujo && !datos.lotes.length)) {
          const marca = document.createElement("div");
          marca.className = aproximada ? (e.zona ?? "") : (e.punto ?? "");
          marca.textContent = aproximada ? "Zona aproximada" : "";
          new libre.Marker({ element: marca }).setLngLat(centro).addTo(nuevo);
          marca.setAttribute("aria-label", aproximada ? "Zona aproximada" : "La propiedad");
        }

        let medidas: InstanceType<typeof libre.Marker>[] = [];
        /** Las medidas de cada lado de lo elegido, sobre el mapa. */
        const medir = (referencia: string) => {
          for (const marca of medidas) marca.remove();
          const contorno = datos.lotes.length ? datos.lotes.find((l) => l.referencia === referencia)?.contorno : datos.contorno;
          medidas = ladosDe(contorno).map(({ medio: enMedio, texto }) => {
            const cartel = document.createElement("span");
            cartel.className = e.medida ?? "";
            cartel.textContent = texto;
            return new libre.Marker({ element: cartel }).setLngLat(enMedio).addTo(nuevo);
          });
        };

        // Antes de que cargue el estilo, tocar sus capas falla.
        nuevo.once("style.load", () => {
          if (cancelado) return;
          const relieve = (vista: Vista) =>
            nuevo.setTerrain(vista === "arriba" ? null : { source: "relieve", exaggeration: vista === "zona" ? 1.6 : 1.3 });
          if (ultimaVista.current !== "campo") relieve(ultimaVista.current);
          listo({
            ver: (vista) => {
              if (cancelado) return;
              ultimaVista.current = vista;
              relieve(vista);
              const destino =
                vista === "campo"
                  ? inicio
                  : vista === "arriba"
                    ? { ...inicio, pitch: 0, bearing: 0 }
                    : { center: centro, zoom: angosto ? 12.4 : 13.2, pitch: 55, bearing: -20 };
              nuevo.flyTo({ ...destino, duration: quieto() ? 0 : 1800, essential: true });
            },
            acercar: (cuanto) => {
              if (!cancelado) nuevo.easeTo({ zoom: nuevo.getZoom() + cuanto, duration: quieto() ? 0 : 350, essential: true });
            },
            elegir: (referencia) => {
              if (cancelado) return;
              nuevo.setFilter("elegido", ["==", ["get", "ref"], referencia]);
              for (const [ref, boton] of etiquetas) boton.setAttribute("aria-pressed", String(ref === referencia));
              medir(referencia);
            },
          });
        });
      } catch {
        // Sin WebGL o sin poder bajar el mapa: quedan los datos.
        fallar();
      }
    })();
    return alDejarLaPagina(
      window,
      () => {
        cancelado = true;
        clearTimeout(reloj);
        if (mapa) {
          const { lng, lat } = mapa.getCenter();
          camara.current = {
            center: [lng, lat],
            zoom: mapa.getZoom(),
            pitch: mapa.getPitch(),
            bearing: mapa.getBearing(),
          };
          mapa.remove();
        }
        teselas?.cerrar();
      },
      () => reanudar((actual) => actual + 1),
    );
  }, [sesion]);

  return <div ref={caja} className={e.lienzo} />;
}

/** El recorrido a pantalla completa, con la lista de lotes si es un loteo. */
export function Visor({ slug, recorrido, clave }: { slug: string; recorrido: Recorrido; clave: string | undefined }) {
  const [vista, setVista] = useState<Vista>("campo");
  const [elegido, setElegido] = useState(recorrido.referencia);
  // Sin pedido, manda el ancho de la pantalla. Elegir un lote pide ver su ficha.
  const [fichaPedida, setFichaPedida] = useState<boolean>();
  const elegirLote = useCallback((referencia: string) => {
    setElegido(referencia);
    setFichaPedida(true);
  }, []);
  const [abiertas, setAbiertas] = useState(!clave);
  const [fallo, setFallo] = useState(false);
  const [control, setControl] = useState<Control>();
  const filas = recorrido.lotes.map(filaDe);
  const seleccionada = filas.find((f) => f.referencia === elegido);
  const contornoElegido = recorrido.lotes.length ? recorrido.lotes.find((l) => l.referencia === elegido)?.contorno : recorrido.contorno;
  // Cada largo una vez: en un lote rectangular son dos.
  const largos = [...new Set(ladosDe(contornoElegido).map((lado) => lado.texto))];
  const conMedidas = Boolean(recorrido.contorno) || recorrido.lotes.some((l) => l.contorno);

  const lista = useRef<HTMLUListElement>(null);
  useEffect(() => {
    control?.elegir(elegido);
  }, [control, elegido]);
  // En el teléfono la lista es una tira: lo elegido en el mapa queda a la vista.
  useEffect(() => {
    lista.current?.querySelector("[aria-pressed=true]")?.scrollIntoView({ block: "nearest", inline: "nearest" });
  }, [elegido]);

  const vistas: [Vista, string][] = [
    ["campo", nombreDeVista(recorrido)],
    ["arriba", "Desde arriba"],
    ["zona", "La zona"],
  ];
  return (
    <div className={e.marco}>
      <div className={e.visor}>
        {fallo ? (
          <div className={e.caido} role="status">
            <b>El mapa no está disponible</b>
            <p>La ficha y la lista de lotes se pueden usar igual.</p>
          </div>
        ) : (
          <Lienzo
            recorrido={recorrido}
            clave={clave}
            alElegir={elegirLote}
            alFallar={() => setFallo(true)}
            alUsarAbiertas={() => setAbiertas(true)}
            alListo={setControl}
          />
        )}
        <aside className={e.panel}>
          <a className={e.volver} href={`/${slug}/${recorrido.referencia}`}>
            ← Volver a la ficha
          </a>
          <h1>{recorrido.titulo}</h1>
          {seleccionada && (
            <p className={e.resumen} data-estado={seleccionada.estado}>
              {seleccionada.nombre} · <b>{seleccionada.precio ?? "Sin precio"}</b> · <span className={e.estado}>{ESTADOS[seleccionada.estado].texto}</span>
            </p>
          )}
          {largos.length > 0 && <p className={`${e.resumen} ${e.tenue}`}>Lados: {largos.join(" · ")} (aproximados)</p>}
          {recorrido.precision !== "exacta" && (
            <p className={e.tenue}>
              <b>Zona aproximada</b>: {recorrido.zona}. No marca la entrada ni el lugar exacto.
            </p>
          )}
          {filas.length > 0 && (
            <section className={e.lotes} aria-label="Lotes del loteo">
              <header>
                <h2>Lotes del loteo</h2>
                <p>{filas.filter((f) => f.estado === "disponible").length} disponibles de {filas.length}</p>
              </header>
              <ul ref={lista}>
                {filas.map((f) => (
                  <li key={f.referencia}>
                    <button type="button" data-estado={f.estado} aria-pressed={f.referencia === elegido} onClick={() => elegirLote(f.referencia)}>
                      <span className={e.numero}>{f.nombre.replace("Lote ", "")}</span>
                      <span className={e.nombre}>{f.nombre}</span>
                      <span className={e.monto}>{f.precio ?? <span className={e.estado}>{ESTADOS[f.estado].texto}</span>}</span>
                    </button>
                  </li>
                ))}
              </ul>
            </section>
          )}
          {conMedidas && <p className={e.nota}>Las medidas salen del dibujo: son aproximadas, no de mensura.</p>}
        </aside>
        <PanelDeFicha
          slug={slug}
          referencia={elegido}
          pedida={fichaPedida}
          alPedir={setFichaPedida}
          lote={seleccionada && { numero: seleccionada.nombre.replace("Lote ", ""), estado: seleccionada.estado }}
        />
        {!fallo && (
          <>
            <div className={e.herramientas} role="group" aria-label="Vista">
              {vistas.map(([cual, texto]) => (
                <button
                  key={cual}
                  type="button"
                  aria-pressed={vista === cual}
                  onClick={() => {
                    setVista(cual);
                    control?.ver(cual);
                  }}
                >
                  {texto}
                </button>
              ))}
            </div>
            <div className={e.zoom} role="group" aria-label="Zoom">
              <button type="button" aria-label="Acercar" onClick={() => control?.acercar(0.6)}>
                +
              </button>
              <button type="button" aria-label="Alejar" onClick={() => control?.acercar(-0.6)}>
                −
              </button>
            </div>
          </>
        )}
        {!fallo && <p className={e.ayuda}>Arrastrá para moverte · botón derecho para girar · rueda para acercar</p>}
      </div>
      <CreditosRecorrido abiertas={abiertas} />
    </div>
  );
}
