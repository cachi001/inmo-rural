/** El mapa de fondo. Para cambiar de proveedor alcanza con este archivo. */
export const ORIGEN_DEL_MAPA = "https://wms.ign.gob.ar";
export const CREDITO = "Instituto Geográfico Nacional · OpenStreetMap";

/** Argenmap, del IGN: sin clave y con las filas numeradas de abajo hacia arriba. */
export const ARGENMAP = {
  type: "raster" as const,
  tileSize: 256,
  scheme: "tms" as const,
  minzoom: 3,
  maxzoom: 18,
  tiles: [`${ORIGEN_DEL_MAPA}/geoserver/gwc/service/tms/1.0.0/capabaseargenmap@EPSG%3A3857@png/{z}/{x}/{y}.png`],
};
