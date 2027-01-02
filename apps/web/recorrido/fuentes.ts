/**
 * De dónde salen la imagen y el relieve del recorrido 3D. Con `ESRI_API_KEY`, la imagen de Esri
 * (ArcGIS Location Platform); sin ella, o si Esri falla, los vuelos del IGN sobre Sentinel-2. El
 * relieve son las teselas abiertas de AWS. La clave es de aplicación pública: llega al navegador,
 * pero no se escribe en el repositorio, en la imagen ni en los registros.
 */
const ESRI = "https://ibasemaps-api.arcgis.com";
const IGN = "https://imagenes.ign.gob.ar";
const EOX = "https://tiles.maps.eox.at";
const AWS = "https://s3.amazonaws.com/elevation-tiles-prod/";

/** Lo que la política de contenido habilita en la página del recorrido. */
export const ORIGENES_DEL_RECORRIDO = [ESRI, IGN, EOX, AWS] as const;

const CLAVE = /^[A-Za-z0-9._~+/=-]+$/;

/** Se lee al atender el pedido. Con otro nombre que `NEXT_PUBLIC_`, Next.js no la fija al compilar. */
export function claveDeEsri(entorno: Readonly<Record<string, string | undefined>> = process.env): string | undefined {
  const clave = entorno["ESRI_API_KEY"]?.trim();
  return clave && CLAVE.test(clave) ? clave : undefined;
}

type Raster = { type: "raster"; tileSize: number; maxzoom: number; tiles: string[] };
export type Fondo = { id: "esri" | "sentinel" | "ign"; fuente: Raster };

const raster = (maxzoom: number, url: string): Raster => ({ type: "raster", tileSize: 256, maxzoom, tiles: [url] });

/** De abajo hacia arriba: donde el IGN no tiene vuelo queda transparente y se ve Sentinel-2. */
export function fondosDe(clave: string | undefined): Fondo[] {
  if (clave) {
    // En zonas rurales no siempre hay teselas más allá de 17: se agrandan las de ese nivel.
    const token = encodeURIComponent(clave);
    return [
      {
        id: "esri",
        fuente: raster(17, `${ESRI}/arcgis/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}?token=${token}`),
      },
    ];
  }
  return [
    // La capa de 2016 es la de licencia CC BY 4.0; las posteriores no admiten uso comercial.
    { id: "sentinel", fuente: raster(14, `${EOX}/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg`) },
    {
      id: "ign",
      fuente: raster(
        18,
        `${IGN}/geoserver/wms?service=WMS&version=1.1.1&request=GetMap&layers=mosaicos_vuelos&styles=` +
          "&format=image/png&transparent=true&srs=EPSG:3857&bbox={bbox-epsg-3857}&width=256&height=256",
      ),
    },
  ];
}

export const RELIEVE = {
  type: "raster-dem" as const,
  tileSize: 256,
  maxzoom: 13,
  encoding: "terrarium" as const,
  tiles: [`${AWS}terrarium/{z}/{x}/{y}.png`],
};

/** Esri recibe solo el nombre del sitio, para poder restringir la clave a él; el resto, nada. */
export const referenciaPara = (url: string): ReferrerPolicy =>
  url.startsWith(`${ESRI}/`) ? "strict-origin-when-cross-origin" : "no-referrer";

export const FUENTES_ESRI = "Source: Esri, Vantor, Earthstar Geographics, and the GIS User Community";

export const CREDITOS = {
  esri: `Powered by Esri · ${FUENTES_ESRI}`,
  abiertas:
    "Instituto Geográfico Nacional · Sentinel-2 cloudless (s2maps.eu) by EOX IT Services GmbH, contains modified Copernicus Sentinel data 2016, CC BY 4.0",
  relieve: "Relieve: Terrain Tiles (AWS), SRTM cortesía del USGS",
} as const;
