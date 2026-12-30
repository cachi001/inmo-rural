// En un navegador, sin llegar al proveedor del mapa ni al de identidad. Lo corre `ensayo.sh mapa`,
// en la máquina y no en un contenedor: usa el Chrome instalado y el Playwright de PLAYWRIGHT.
const { chromium } = require(process.env.PLAYWRIGHT || "playwright");

const sitio = `https://inmorural.localhost:${process.env.INMORURAL_PUERTO_HTTPS}`;
const capturas = process.env.FALLAS_CAPTURAS;
let fallas = 0;
const comprobar = (texto, bien) => {
  console.log(bien ? `  ok: ${texto}` : `  FALLA: ${texto}`);
  if (!bien) fallas += 1;
};

(async () => {
  const navegador = await chromium.launch({ channel: "chrome", headless: true });
  const contexto = await navegador.newContext({ ignoreHTTPSErrors: true, viewport: { width: 390, height: 844 } });
  let cortados = 0;
  await contexto.route(/wms\.ign\.gob\.ar|identidad\.ensayo\.invalid/, (ruta) => {
    cortados += 1;
    return ruta.abort();
  });
  const pagina = await contexto.newPage();
  const ver = async (ruta, nombre, listo) => {
    await pagina.goto(sitio + ruta, { waitUntil: "networkidle" });
    await listo().catch(() => undefined);
    if (capturas) await pagina.screenshot({ path: `${capturas}/${nombre}.png`, fullPage: true });
    return pagina.locator("body").innerText();
  };
  const esperarTexto = (texto) => () => pagina.getByText(texto).first().waitFor({ timeout: 20000 });

  // En el teléfono la lista va primero y el mapa se abre aparte.
  const abrirMapa = async () => {
    await pagina.getByRole("link", { name: "Ver en el mapa" }).click();
    await esperarTexto("El mapa no está disponible")();
  };
  const catalogo = await ver("/ensayo-norte", "catalogo-sin-mapa", abrirMapa);
  comprobar("el catálogo avisa que el mapa no está", catalogo.includes("El mapa no está disponible"));
  await pagina.getByRole("link", { name: "Ocultar mapa" }).click().catch(() => undefined);
  comprobar("y la lista se ve", await pagina.locator('a[href="/ensayo-norte/campo-1"]').first().isVisible());

  const ficha = await ver("/ensayo-norte/campo-1", "ficha-sin-mapa", () => pagina.waitForTimeout(14000));
  comprobar("la ficha muestra sus datos", ficha.includes("Pergamino"));
  comprobar("el proveedor del mapa estuvo cortado", cortados > 0);

  // Solo se informa: con claves de ensayo la web manda al navegador al dominio del proveedor.
  try {
    const ingreso = await ver("/ingresar", "ingreso-sin-proveedor", () => pagina.waitForTimeout(8000));
    console.log(`  /ingresar sin proveedor muestra: ${ingreso.replace(/\s+/g, " ").slice(0, 200)}`);
  } catch (error) {
    console.log(`  /ingresar sin proveedor no abre: ${error.message.split("\n")[0].split(" at ")[0]}`);
  }

  await navegador.close();
  process.exit(fallas ? 1 : 0);
})();
