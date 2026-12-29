import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { clavePublicable, origenDeClerk } from "../comun/clerk";
import { politicaDeContenido } from "../comun/csp";
import { ORIGEN_DEL_MAPA } from "../ubicacion/mapaBase";
import { esPrivada } from "../comun/rutas";
import { consultarSesion } from "../ingreso/consultarSesion";
import { Panel } from "../ingreso/Panel";

const CLAVE = `pk_test_${Buffer.from("ejemplo.clerk.accounts.dev$").toString("base64")}`;
const ACCESO = {
  agencia_id: "a",
  slug: "algarrobos",
  nombre: "Los Algarrobos",
  membresia_id: "m",
  perfil: "encargado" as const,
};

const pedidoQueResponde = (cuerpo: unknown, status = 200) =>
  vi.fn<typeof fetch>(async () => Response.json(cuerpo, { status }));

test("solo las rutas privadas admiten la dirección de Clerk, sin estilos en línea", () => {
  expect(["/ingresar", "/ingresar/factor-one", "/panel", "/administracion/registrar"].every(esPrivada)).toBe(true);
  expect(["/", "/registrar", "/panelistas", "/p/panel"].some(esPrivada)).toBe(false);
  const privada = politicaDeContenido("abc", { clerk: origenDeClerk(CLAVE), mapa: ORIGEN_DEL_MAPA });
  expect(privada).toContain("connect-src 'self' https://ejemplo.clerk.accounts.dev");
  expect(privada).not.toContain("unsafe");
  expect(privada).toContain("script-src 'self' 'nonce-abc' 'strict-dynamic';");
  expect(privada).toMatch(/img-src [^;]*https:\/\/wms\.ign\.gob\.ar/);
  expect(privada).toMatch(/connect-src [^;]*https:\/\/wms\.ign\.gob\.ar/);
  // Las páginas públicas no habilitan ni la sesión ni el mapa.
  expect(politicaDeContenido("abc")).not.toMatch(/clerk|ign\.gob/);
});

test("sin clave publicable se detiene y dice cuál falta", () => {
  expect(() => clavePublicable({ NODE_ENV: "test" })).toThrow("CLERK_PUBLISHABLE_KEY");
});

test("manda el token a la API y devuelve los accesos", async () => {
  const pedido = pedidoQueResponde({ persona_id: "p", es_administrador: false, accesos: [ACCESO] });
  const sesion = await consultarSesion("https://api.test", "token-de-prueba", pedido);
  expect(sesion).toEqual({ tipo: "accesos", accesos: [ACCESO], administra: false, persona: "p" });
  const enviado = pedido.mock.calls[0]?.[0] as Request;
  expect(enviado.headers.get("authorization")).toBe("Bearer token-de-prueba");
});

test("sin vínculos o con 403 no hay acceso, y un error no se toma como acceso", async () => {
  for (const [cuerpo, status, tipo] of [
    [{ persona_id: "p", es_administrador: false, accesos: [] }, 200, "sin-acceso"],
    [{ persona_id: "p", es_administrador: true, accesos: [] }, 200, "accesos"],
    [{}, 403, "sin-acceso"],
    [{}, 500, "falla"],
  ] as const) {
    const sesion = await consultarSesion("https://api.test", "t", pedidoQueResponde(cuerpo, status));
    expect(sesion.tipo).toBe(tipo);
  }
});

test("el panel lista cada inmobiliaria con su perfil y siempre deja salir", () => {
  const html = renderToStaticMarkup(
    <Panel sesion={{ tipo: "accesos", accesos: [ACCESO], administra: false, persona: "p" }} salir={<button>Salir</button>} />,
  );
  expect(html).toContain('href="/panel/algarrobos"');
  expect(html).toContain("Encargado");
  expect(html).toContain("Salir");
});

test("la administración sin inmobiliarias ve su entrada y no un «sin acceso»", () => {
  const html = renderToStaticMarkup(
    <Panel sesion={{ tipo: "accesos", accesos: [], administra: true, persona: "p" }} salir={<button>Salir</button>} />,
  );
  expect(html).toContain("Administración de InmoRural");
  expect(html).toContain('href="/administracion"');
  expect(html).toContain("Salir");
});
