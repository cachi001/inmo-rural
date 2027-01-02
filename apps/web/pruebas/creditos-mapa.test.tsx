import { renderToStaticMarkup } from "react-dom/server";
import { expect, test } from "vitest";

import { CreditosArgenmap, CreditosRecorrido } from "../ubicacion/CreditosMapa";

function enlaces(html: string) {
  const vinculos = [...html.matchAll(/<a [^>]*href="([^"]+)"[^>]*>/g)];
  for (const [etiqueta] of vinculos) {
    expect(etiqueta).toContain('target="_blank"');
    expect(etiqueta).toContain('rel="noopener noreferrer"');
  }
  return vinculos.map(([, url]) => url);
}

const relieve = ["https://registry.opendata.aws/terrain-tiles/", "https://www.usgs.gov/"];

test("las calles acreditan al IGN y enlazan la licencia de OpenStreetMap", () => {
  const html = renderToStaticMarkup(<CreditosArgenmap />);
  expect(enlaces(html)).toEqual([
    "https://www.ign.gob.ar/AreaServicios/Argenmap/Introduccion",
    "https://www.openstreetmap.org/copyright",
  ]);
  expect(html).toContain("© OpenStreetMap");
});

test("la imagen abierta identifica las fuentes, los años y la licencia, incluso al reemplazar a Esri", () => {
  const html = renderToStaticMarkup(<CreditosRecorrido abiertas />);
  expect(enlaces(html)).toEqual([
    "https://www.ign.gob.ar/NuestrasActividades/ProduccionCartografica/Fotogrametria/ProductosYServicios",
    "https://cloudless.eox.at/",
    "https://eox.at/",
    "https://creativecommons.org/licenses/by/4.0/",
    ...relieve,
  ]);
  expect(html).toContain("EOxCloudless");
  expect(html).toContain("Contains modified Copernicus Sentinel data 2016 &amp; 2017");
  expect(html).toContain("CC BY 4.0");
  expect(html).toContain("SRTM");
  expect(html).not.toContain("Esri");
});

test("con Esri acredita su imagen y conserva la autoría del relieve", () => {
  const html = renderToStaticMarkup(<CreditosRecorrido abiertas={false} />);
  expect(enlaces(html)).toEqual(["https://www.esri.com/", ...relieve]);
  expect(html).toContain("Powered by Esri");
  expect(html).toContain("Vantor, Earthstar Geographics, and the GIS User Community");
  expect(html).not.toContain("EOX");
});
