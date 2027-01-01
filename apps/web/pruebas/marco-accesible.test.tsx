import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";
import { Marco } from "../cartera/Marco";
import type { Acceso } from "../ingreso/consultarSesion";

vi.mock("next/navigation", () => ({
  useSelectedLayoutSegment: () => null,
  useSelectedLayoutSegments: () => [],
}));
vi.mock("@clerk/nextjs", () => ({ SignOutButton: () => null }));

const acceso: Acceso = {
  agencia_id: "a", membresia_id: "m", slug: "sur", nombre: "Inmobiliaria Sur", perfil: "vendedor",
};

test.each(["Ana", "Tu cuenta"])("los menús incluyen el texto visible en su nombre accesible para %s", (persona) => {
  const html = renderToStaticMarkup(
    <Marco acceso={acceso} accesos={[acceso]} persona={persona}>Cartera</Marco>,
  );
  const nombres = Array.from(html.matchAll(/<summary aria-label="([^"]+)">([\s\S]*?)<\/summary>/g),
    ([, etiqueta, contenido]) => ({ etiqueta, texto: contenido?.replace(/<[^>]*>/g, "").trim() }));
  for (const texto of ["Inmobiliaria Sur", persona + " Vendedor"]) {
    const menu = nombres.find((m) => m.texto === texto);
    expect(menu?.etiqueta).toContain(texto);
  }
});
