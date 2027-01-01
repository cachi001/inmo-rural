import { renderToStaticMarkup } from "react-dom/server";
import { beforeEach, expect, test, vi } from "vitest";
import { Editor } from "../cartera/Editor";
import { CAMPOS_VACIOS, extrasDe } from "../cartera/ficha";

const { navegar, guardarBorrador, cargarPropiedad } = vi.hoisted(() => ({
  navegar: vi.fn(),
  guardarBorrador: vi.fn(),
  cargarPropiedad: vi.fn(),
}));

// Usar el manejador real del formulario sin depender del DOM ni de una sesión.
let guardar: (ruta?: string) => void;
vi.mock("../cartera/SalidaDelEditor", () => ({
  SalidaDelEditor: (props: { guardar: typeof guardar }) => {
    guardar = props.guardar;
    return null;
  },
}));
vi.mock("next/navigation", () => ({ useRouter: () => ({ push: navegar, replace: navegar }) }));
vi.mock("../cartera/acciones", () => ({ guardarBorrador, cargarPropiedad }));
vi.mock("react", async (original) => ({
  ...await original<typeof import("react")>(),
  useTransition: () => [false, (accion: () => Promise<void>) => accion()],
}));

const inicial = { ...CAMPOS_VACIOS, referencia: "CA-014", nombre: "Campo Norte" };
const datos = { slug: "sur", inicial, extras: extrasDe(undefined) };
const oferta = { id: "oferta", version: 4 };
const base = "/panel/sur/propiedad/ca-014";

beforeEach(() => {
  vi.clearAllMocks();
  guardarBorrador.mockResolvedValue({ tipo: "guardado", referencia: "ca-014" });
  cargarPropiedad.mockResolvedValue({ tipo: "guardado", referencia: "ca-014" });
});

test.each([
  [undefined, undefined, base + "/ubicacion"],
  ["nombre", undefined, base + "/revision"],
  [undefined, "/panel/sur", "/panel/sur"],
])("un borrador intacto conserva la versión del pedido de difusión al navegar (caso %#)", (corregir, ruta, destino) => {
  renderToStaticMarkup(<Editor {...datos} oferta={oferta} esBorrador corregir={corregir} />);
  guardar(ruta);
  expect(guardarBorrador).not.toHaveBeenCalled();
  expect(cargarPropiedad).not.toHaveBeenCalled();
  expect(navegar).toHaveBeenCalledWith(destino);
});

test("si la oferta aún no tiene borrador, hay que crearlo aunque los campos coincidan", () => {
  renderToStaticMarkup(<Editor {...datos} oferta={oferta} esBorrador={false} />);
  guardar();
  expect(guardarBorrador).toHaveBeenCalledTimes(1);
});

test("en un alta se crea la propiedad antes de avanzar", () => {
  renderToStaticMarkup(<Editor {...datos} />);
  guardar();
  expect(cargarPropiedad).toHaveBeenCalledTimes(1);
});
