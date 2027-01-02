import { FUENTES_ESRI } from "../recorrido/fuentes";
import e from "./creditos.module.css";

function Fuente({ href, children }: { href: string; children: string }) {
  return (
    <a href={href} target="_blank" rel="noopener noreferrer" title="Abre en otra pestaña">
      {children}
    </a>
  );
}

export function CreditosArgenmap() {
  return (
    <p className={e.creditos}>
      <Fuente href="https://www.ign.gob.ar/AreaServicios/Argenmap/Introduccion">Instituto Geográfico Nacional</Fuente>
      {" · "}
      <Fuente href="https://www.openstreetmap.org/copyright">© OpenStreetMap</Fuente>
    </p>
  );
}

export function CreditosRecorrido({ abiertas }: { abiertas: boolean }) {
  return (
    <p className={`${e.creditos} ${e.relieve}`}>
      {abiertas ? (
        <>
          <Fuente href="https://www.ign.gob.ar/NuestrasActividades/ProduccionCartografica/Fotogrametria/ProductosYServicios">
            Instituto Geográfico Nacional
          </Fuente>
          {" · "}
          <span lang="en">
            <Fuente href="https://cloudless.eox.at/">EOxCloudless</Fuente> by{" "}
            <Fuente href="https://eox.at/">EOX IT Services GmbH</Fuente> (Contains modified Copernicus Sentinel data 2016 &amp; 2017)
          </span>
          {" · "}
          <Fuente href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</Fuente>
        </>
      ) : (
        <span lang="en">
          <Fuente href="https://www.esri.com/">Powered by Esri</Fuente> · {FUENTES_ESRI}
        </span>
      )}
      {" · Relieve de "}
      <Fuente href="https://registry.opendata.aws/terrain-tiles/">Terrain Tiles (AWS)</Fuente>
      {" · SRTM cortesía del "}
      <Fuente href="https://www.usgs.gov/">USGS</Fuente>
    </p>
  );
}
