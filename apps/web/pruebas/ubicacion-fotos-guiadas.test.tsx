import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { conectar } from "../cartera/api";
import { CAMPOS_VACIOS } from "../cartera/ficha";
import { archivosDe } from "../fotos/api";
import { Fotos } from "../fotos/Fotos";
import { LIMITE_DE_BYTES, type Archivo } from "../fotos/datos";
import { problemaDeArchivo } from "../fotos/Subidas";
import { Ubicacion } from "../ubicacion/Ubicacion";

vi.mock("next/navigation", () => ({ useRouter: () => ({}) }));
vi.mock("../fotos/acciones", () => ({}));
vi.mock("../ubicacion/acciones", () => ({}));

const destino = {
  slug: "sur", titulo: "Campo La Aurora", cerrada: false,
  oferta: { id: "oferta1", referencia: "ca-014", version: 1 },
  revision: { id: "r", estado: "borrador" },
};
const campos = { ...CAMPOS_VACIOS, referencia: "CA-014" };
const foto: Archivo = { id: "f1", estado: "autorizado", version: 3, tipo: "image/jpeg", bytes: 12 };

test("el filtro de oferta se mantiene en cada página de la galería", async () => {
  const urls: URL[] = [];
  const api = conectar("https://api.test", "t", "agencia", async (entrada) => {
    urls.push(new URL((entrada as Request).url));
    return Response.json(urls.length === 1 ? { items: [foto], siguiente: "f1" } : { items: [{ ...foto, id: "f2" }] });
  });
  expect((await archivosDe(api, destino.oferta.id)).map((f) => f.id)).toEqual(["f1", "f2"]);
  expect(urls.map((u) => u.searchParams.get("ofertaId"))).toEqual(["oferta1", "oferta1"]);
  expect(urls[1]?.searchParams.get("cursor")).toBe("f1");
});

test("la validación del lote de archivos distingue tamaño, formato y archivos vacíos", () => {
  expect(problemaDeArchivo({ type: "image/jpeg", size: LIMITE_DE_BYTES })).toBeUndefined();
  expect(problemaDeArchivo({ type: "image/webp", size: 25 })).toContain("JPG o PNG");
  expect(problemaDeArchivo({ type: "image/png", size: LIMITE_DE_BYTES + 1 })).toContain("10 MB");
  expect(problemaDeArchivo({ type: "image/png", size: 0 })).toContain("vacío");
});

test("una subida sin permiso queda fuera de la selección y de la portada", () => {
  const html = renderToStaticMarkup(<Fotos destino={destino} campos={campos} archivos={[{ ...foto, estado: "listo" }]}
    fotos={[]} encargada={false} />);
  expect(html).toContain("Esperando permiso");
  expect(html).not.toContain(">Lista<");
  expect(html).not.toContain("Falta permiso");
  expect(html).toContain("El encargado debe autorizarla antes de que puedas agregarla.");
  expect(html).toContain("Subir una foto no la agrega a la ficha.");
  expect(html).toContain("Cómo pedir permiso");
  expect(html).toContain("Revisar sin fotos");
  expect(html).not.toMatch(/<button[^>]*>Agregar a la ficha<\/button>/);
  expect(html).not.toContain("Portada de");
  expect(html).not.toContain("data-orden");
});

test("la portada se toma de la primera elegida y el archivo sin agregar sigue disponible", () => {
  const html = renderToStaticMarkup(<Fotos destino={destino} campos={campos}
    archivos={[foto, { ...foto, id: "f2" }]} fotos={["f2"]} encargada />);
  expect(html).toContain('data-orden="f2"');
  expect(html).toContain('src="/panel/sur/fotos/f2" alt="Portada de');
  expect(html).toMatch(/<button[^>]*>Agregar a la ficha<\/button>/);
  expect(html).toContain("Guardar y revisar");
  expect(html).toContain("Guardada en la ficha");
  expect(html).toContain("1 foto en la ficha");
  expect(html).toContain("Ya podés agregarla. Todavía no está en la ficha.");
});

test("sin mapa se puede seguir y el vendedor sabe quién confirma el lote", () => {
  const html = renderToStaticMarkup(<Ubicacion {...destino} campos={campos} perfil="vendedor" publicada={false}
    paraje="Las Acacias" lugar={{ precision: "zona", confirmar_entrada: false, permitir_llegada: false }}
    lote={{ ofrecida: "1200", loteo: undefined, numero: undefined }} />);
  expect(html).toContain("Seguir sin mapa");
  expect(html).toContain("Datos privados del equipo");
  expect(html).toContain("Fracción del lote · Obligatoria para enviar");
  expect(html).toContain("La confirma el encargado");
  expect(html).not.toContain("Confirmo que se vende");
});

test("el selector no recibe archivos antes de que el panel pueda procesarlos", () => {
  const html = renderToStaticMarkup(<Fotos destino={destino} campos={campos} archivos={[]}
    fotos={[]} encargada={false} />);
  expect(html.match(/<input[^>]*id="elegir-archivos"[^>]*>/)?.[0]).toContain("disabled");
});

test("solo lectura y tope de fotos no invitan a agregar una imagen", () => {
  const archivos = Array.from({ length: 31 }, (_, i) => ({ ...foto, id: String(i) }));
  const llena = renderToStaticMarkup(<Fotos destino={destino} campos={campos} archivos={archivos}
    fotos={archivos.slice(0, 30).map((a) => a.id)} encargada={false} />);
  const cerrada = renderToStaticMarkup(<Fotos destino={{ ...destino, cerrada: true }} campos={campos}
    archivos={[foto]} fotos={[]} encargada={false} />);
  for (const html of [llena, cerrada]) {
    expect(html).not.toContain("Ya podés agregarla");
    expect(html).not.toContain("elegí «Agregar a la ficha»");
  }
  expect(cerrada).not.toContain("Revisar sin fotos");
  expect(llena).toContain("Alcanzaste el máximo");
});

test("la persona encargada recibe instrucciones propias al autorizar", () => {
  const html = renderToStaticMarkup(<Fotos destino={destino} campos={campos}
    archivos={[{ ...foto, estado: "listo" }]} fotos={[]} encargada />);
  expect(html).toContain("constancia del propietario");
  expect(html).not.toContain("Cómo pedir permiso");
  expect(html).toContain(">Autorizar<");
});
