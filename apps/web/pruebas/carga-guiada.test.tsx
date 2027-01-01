import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";
import { Cartera, cantidadDeResultados } from "../cartera/Cartera";
import { Editor } from "../cartera/Editor";
import { armarEdicion, CAMPOS_VACIOS, type Campos, datosDe, extrasDe, filaDe, type Oferta } from "../cartera/ficha";
import { lecturaDe } from "../cartera/VistaPrevia";

vi.mock("next/navigation", () => ({ useRouter: () => ({}) }));
vi.mock("../cartera/acciones", () => ({}));

const borrador: Oferta = {
  id: "b", inmueble_id: "i", referencia: "ca-014", operacion: "venta", version: 2,
  disponibilidad: "disponible", visibilidad: "borrador", version_comercial: 1,
  resumen: { tipo: "campo", estado: "borrador", precio: { modo: "pendiente" } },
};
const campos = { ...CAMPOS_VACIOS, referencia: "CA-014" };
const extras = extrasDe(undefined);
const editar = (valores: Partial<Campos> = {}) => renderToStaticMarkup(
  <Editor slug="sur" inicial={{ ...campos, ...valores }} extras={extras} oferta={borrador} />,
);

test("alta mínima con los pasos bloqueados y sin pedir medidas, precio ni nombre", () => {
  const alta = renderToStaticMarkup(<Editor slug="sur" inicial={CAMPOS_VACIOS} extras={extras} />);
  expect(alta).toContain("Obligatorio para guardar");
  expect(alta).toContain("Crear borrador y seguir");
  expect(alta).toContain("Guardar y salir");
  expect(alta).toContain("quedan fijos");
  expect(alta.match(/aria-disabled="true"/g)).toHaveLength(3);
  for (const id of ["nombre", "ofrecida", "importe", "descripcion"]) {
    expect(alta).not.toContain('id="' + id + '"');
  }
  expect(armarEdicion(campos, extras)).toEqual({ edicion: { precio: { modo: "pendiente" }, pendientes: [] } });
});

test("los datos fijos no se vuelven a pedir y los opcionales quedan en Más detalles", () => {
  const html = editar();
  expect(html).toContain("Obligatorio para enviar");
  expect(html).toContain("Más detalles");
  expect(html).toContain("Opcional");
  expect(html).toContain("Guardar y continuar");
  expect(html).toContain("Precio pendiente");
  expect(html).not.toContain('id="referencia"');
  expect(html).not.toContain('name="tipo"');
  expect(html).not.toContain('name="operacion"');
  expect(html).not.toContain("Guardado en esta sesión");
  for (const ruta of ["ubicacion", "fotos", "revision"]) {
    expect(html).toContain('href="/panel/sur/propiedad/ca-014/' + ruta + '"');
  }
});

test("RN32 omite el total subcentavo antes de redondear y conserva el precio por hectárea", () => {
  const entrada: Campos = { ...campos, modo: "informado", base: "ha", ofrecida: "0,0001", importe: "50" };
  expect(lecturaDe(entrada)).toMatchObject({ valor: "USD 50", total: null });
  const html = editar({ ...entrada, nombre: "La Aurora", paraje: "Las Acacias" });
  expect(html).toContain("El total es menor a un centavo. Se muestra solo el precio por hectárea.");
  expect(html).toContain("Datos comerciales completos");
  expect(html).toContain("<b>USD 50 por ha</b>");
  expect(html).not.toContain("Precio pendiente");
  expect(html).not.toContain("Falta la superficie");
  expect(html).not.toContain("USD 0,01");
  const precio = { modo: "informado", base: "ha", moneda: "USD", importe: "50.00" } as const;
  const contenido = { precio, ofrecida_m2: "1.0000", pendientes: [] };
  const ficha = datosDe(borrador, "campo", contenido);
  expect(ficha).toContainEqual(["Precio por hectárea", "USD 50"]);
  expect(ficha.some(([campo]) => campo === "Precio total")).toBe(false);
  expect(datosDe(borrador, "campo", { ...contenido, ofrecida_m2: "2.0000" }))
    .toContainEqual(["Precio total", "USD 0,01"]);
  expect(filaDe({ ...borrador, resumen: { tipo: "campo", estado: "borrador", ...contenido } }).precio).toBe("USD 50 por ha");
});

test("RN32 muestra un centavo exacto y redondea las mitades a partir del umbral", () => {
  const c: Campos = { ...campos, modo: "informado", base: "ha", ofrecida: "0,0002", importe: "50" };
  expect(lecturaDe(c).total).toBe("USD 0,01");
  expect(editar(c)).toContain("USD 0,01 en total");
  expect(editar(c)).not.toContain("menor a un centavo");
  expect(lecturaDe({ ...c, ofrecida: "0,0003" }).total).toBe("USD 0,02");
  expect(lecturaDe({ ...c, ofrecida: "0,00019999" }).total).toBeNull();
  expect(editar({ ...c, ofrecida: "0,00019999" })).toContain("menor a un centavo");
});

test("un precio por hectárea sin superficie pide solo el dato que falta", () => {
  const c: Campos = { ...campos, nombre: "La Aurora", paraje: "Las Acacias", modo: "informado", base: "ha", importe: "50" };
  const html = editar(c);
  expect(html).toContain("Falta la superficie para calcular el total");
  expect(html).toContain("Por completar · superficie<");
  expect(html).not.toContain("menor a un centavo");
  expect(html).not.toContain("Precio pendiente");
  const sinPrecio = editar({ ...c, importe: "", ofrecida: "0,0001" });
  expect(sinPrecio).toContain("Precio pendiente");
  expect(sinPrecio).toContain("Por completar · precio<");
  expect(sinPrecio).not.toContain("menor a un centavo");
});

test("el lote con 1 m² conserva la tarifa y no marca el precio como pendiente", () => {
  const html = editar({ tipo: "lote", modo: "informado", base: "ha", importe: "50", ofrecida: "1" });
  expect(html).toContain("<b>USD 50 por ha</b>");
  expect(html).toContain("menor a un centavo");
  expect(html).not.toContain("Precio pendiente");
});

test("la vista previa de campo coincide con la edición y distingue valor unitario del total", () => {
  const entrada: Campos = { ...campos, modo: "informado", base: "ha", ofrecida: "36,1", importe: "2500" };
  expect(lecturaDe(entrada)).toMatchObject({ valor: "USD 2.500", total: "USD 90.250", area: "361000.0000" });
  const html = editar(entrada);
  expect(html).toContain("361.000 m²");
  expect(html).toContain("USD 90.250 en total");
  expect(html).toContain("USD 2.500 por ha");
  expect(lecturaDe({ ...entrada, ofrecida: "" }).total).toBeNull();
  expect(lecturaDe({ ...entrada, modo: "consultar" }).total).toBeNull();
  expect(editar({ ...entrada, modo: "consultar" })).not.toContain("USD 90.250");
});

test("el precio por hectárea de un lote usa los metros cuadrados convertidos", () => {
  const entrada: Campos = { ...campos, tipo: "lote", modo: "informado", base: "ha", ofrecida: "2.500", importe: "1000" };
  expect(lecturaDe(entrada)).toMatchObject({ superficie: "2.500 m²", total: "USD 250" });
  expect(editar(entrada)).toContain("0,25 ha × USD 1.000");
});

test("una casa distingue superficie cubierta de terreno y solo ofrece precio total", () => {
  const html = editar({ tipo: "casa", cubierta: "130", terreno: "450", modo: "informado", importe: "35000" });
  expect(html).toContain("Superficie cubierta (m²)");
  expect(html).toContain("130 m² cubiertos");
  expect(html).toContain("Superficie del terreno (m²)");
  expect(html).not.toContain("Por hectárea");
  expect(html).toContain("USD 35.000 en total");
});

test("la cartera enlaza a la referencia aunque todavía no haya título", () => {
  const fila = filaDe(borrador);
  expect(fila.nombre).toBe("Campo en venta");
  expect(fila.pendientesDeCarga).toEqual(["Nombre", "Paraje", "Superficie", "Precio"]);
  const html = renderToStaticMarkup(<Cartera slug="sur" filas={[fila]} />);
  expect(html).toContain('href="/panel/sur/propiedad/ca-014"');
  expect(html).toContain('href="/panel/sur/propiedad/ca-014/editar"');
  expect(html).toContain("Continuar CA-014");
  const enviada = filaDe({ ...borrador, resumen: { tipo: "campo", estado: "en_revision" } });
  expect(renderToStaticMarkup(<Cartera slug="sur" filas={[enviada]} />)).not.toContain("/editar");
});

test("dos borradores similares muestran referencias únicas en el enlace y una sola vez en la fila", () => {
  const filas = [filaDe(borrador), filaDe({ ...borrador, referencia: "campo-1" })];
  const html = renderToStaticMarkup(<Cartera slug="sur" filas={filas} />);
  for (const codigo of ["CA-014", "CAMPO-1"]) {
    expect(html).toContain(`<b>${codigo} · Campo en venta</b>`);
    expect(html.replace(/<[^>]+>/g, "").split(codigo)).toHaveLength(2);
    expect(html).toContain(`aria-label="Continuar ${codigo}"`);
  }
});

test("el título del borrador conserva el nombre, el paraje y la presentación de una revisión enviada", () => {
  const resumen = { tipo: "campo" as const, titulo: "Los Aromos", zona: "Las Acacias" };
  const ficha = (estado: "borrador" | "en_revision") => renderToStaticMarkup(
    <Cartera slug="sur" filas={[filaDe({ ...borrador, resumen: { ...resumen, estado } })]} />,
  );
  expect(ficha("borrador")).toContain("<b>CA-014 · Los Aromos</b>");
  expect(ficha("borrador")).toContain("Las Acacias");
  expect(ficha("en_revision")).toContain("<b>Los Aromos</b>");
  expect(ficha("en_revision")).toContain("CA-014 · Las Acacias");
});

test("el recuento distingue coincidencias y total del estado elegido", () => {
  expect(cantidadDeResultados(1, 2, "borrador")).toBe("1 de 2 borradores");
  expect(cantidadDeResultados(0, 1, "borrador")).toBe("0 de 1 borrador");
  expect(cantidadDeResultados(0, 0, "en_revision")).toBe("0 en revisión");
  expect(cantidadDeResultados(1, 1, "disponible")).toBe("1 disponible");
  expect(cantidadDeResultados(2, 3, undefined)).toBe("2 de 3 en total");
});

test("el buscador y los filtros esperan a que se active la cartera", () => {
  const html = renderToStaticMarkup(<Cartera slug="sur" filas={[filaDe(borrador)]} />);
  expect(html).toMatch(/<input[^>]*type="search"[^>]*disabled/);
  expect(html).toMatch(/<select[^>]*disabled/);
  expect(html).toMatch(/<button[^>]*disabled[^>]*>Borradores<\/button>/);
});
