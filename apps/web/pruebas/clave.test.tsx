import { readdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";

import type { ReactElement, ReactNode } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { afterEach, expect, test, vi } from "vitest";

import { cambiarClave, errorDeClave } from "../acceso/cambiarClave";
import { correoConfirmado } from "../acceso/correoConfirmado";
import { ElegirClave } from "../acceso/ElegirClave";
import { Entrega } from "../acceso/Entrega";
import { alDejarLaPagina, YA_ENTREGADA } from "../acceso/olvidar";
import { ContextoDeApi } from "../comun/api";
import { type Api, crearApi } from "../comun/resultado";
import { avisoDeIngreso } from "../ingreso/avisos";

const CLAVE = "Hq7m-Xw3R-tK9f-Np4d-Vc6y";
const ACCESO = { tipo: "clave_temporal", clave: CLAVE, vence_en: "2027-01-04T15:00:00Z" } as const;

const correo = vi.hoisted(() => ({
  verificacion: { status: "verified", strategy: "email_code" } as { status: string; strategy: string },
}));

vi.mock("@clerk/nextjs/server", () => ({
  auth: Object.assign(async () => ({ userId: "u" }), {
    protect: async () => ({ getToken: async () => "token-de-prueba" }),
  }),
}));
vi.mock("@clerk/nextjs", () => ({
  useAuth: () => ({ getToken: async () => "token-de-prueba" }),
  useClerk: () => ({ signOut: async () => undefined }),
  useSignIn: () => ({ signIn: {}, fetchStatus: "idle" }),
  useUser: () => ({ isLoaded: true, user: { primaryEmailAddress: { verification: correo.verificacion } } }),
  SignOutButton: ({ children }: { children: ReactNode }) => children,
}));
vi.mock("next/navigation", () => ({
  redirect: (destino: string) => {
    throw new Error(`redirige a ${destino}`);
  },
  notFound: () => {
    throw new Error("no existe");
  },
}));

afterEach(() => vi.unstubAllGlobals());

const SIN_USAR: Api = async () => ({ bien: false, fallo: { estado: 503, campos: [] } });
const conApi = (pantalla: ReactElement) =>
  renderToStaticMarkup(<ContextoDeApi value={SIN_USAR}>{pantalla}</ContextoDeApi>);

/** Todos los archivos propios de la web, sin las pruebas. */
const FUENTES = readdirSync(".", { recursive: true, withFileTypes: true })
  .map((e) => ({ ruta: join(e.parentPath, e.name).replaceAll("\\", "/"), archivo: e.isFile() }))
  .filter(({ ruta, archivo }) => archivo && /\.tsx?$/.test(ruta))
  .map(({ ruta }) => ruta)
  .filter((ruta) => !/^(node_modules|\.next|pruebas|scripts|generado)\//.test(ruta));

const PAGINAS = FUENTES.filter((r) => r.startsWith("app/(privado)/") && r.endsWith("/page.tsx"));

type Pagina = (datos: {
  params: Promise<Record<string, string>>;
  searchParams: Promise<Record<string, string>>;
}) => Promise<ReactElement>;

async function abrir(ruta: string, sesion: unknown) {
  const pedidos: string[] = [];
  vi.stubGlobal("fetch", async (pedido: Request) => {
    pedidos.push(new URL(pedido.url).pathname);
    return pedido.url.endsWith("/me") ? Response.json(sesion) : Response.json({}, { status: 403 });
  });
  const { default: pagina } = (await import(/* @vite-ignore */ `../${ruta}`)) as { default: Pagina };
  const params = Promise.resolve({ slug: "algarrobos", id: "x", miembroId: "m" });
  const abierta = pagina({ params, searchParams: Promise.resolve({}) });
  return { pedidos, abierta };
}

const TEMPORAL = {
  persona_id: "p",
  es_administrador: true,
  accesos: [
    { agencia_id: "a", slug: "algarrobos", nombre: "Los Algarrobos", membresia_id: "m", perfil: "encargado" },
  ],
};

test("con la contraseña temporal pendiente ninguna otra página privada se muestra", async () => {
  const demas = PAGINAS.filter((r) => !r.includes("/ingresar/") && r !== "app/(privado)/panel/page.tsx");
  expect(demas.length).toBeGreaterThanOrEqual(10);
  for (const estado of ["vigente", "vencida"]) {
    for (const ruta of demas) {
      const { pedidos, abierta } = await abrir(ruta, { ...TEMPORAL, clave_temporal: estado });
      await expect(abierta, ruta).rejects.toThrow("redirige a /panel");
      expect(pedidos, ruta).toEqual(["/api/v1/me"]);
    }
  }
});

test("el panel muestra el cambio, o el aviso de vencida, y nada de la inmobiliaria", async () => {
  const vigente = await abrir("app/(privado)/panel/page.tsx", { ...TEMPORAL, clave_temporal: "vigente" });
  const cambio = conApi(await vigente.abierta);
  expect(cambio).toContain("Elegí tu contraseña");
  expect(cambio).not.toContain("Los Algarrobos");
  const vencida = await abrir("app/(privado)/panel/page.tsx", { ...TEMPORAL, clave_temporal: "vencida" });
  const aviso = conApi(await vencida.abierta);
  expect(aviso).toContain("Tu contraseña temporal venció");
  expect(aviso).toContain("Cerrar sesión");
  expect(aviso).not.toContain("<form");
});

test("sin confirmar el correo se pide el código antes de elegir la contraseña", async () => {
  correo.verificacion = { status: "unverified", strategy: "email_code" };
  try {
    const vigente = await abrir("app/(privado)/panel/page.tsx", { ...TEMPORAL, clave_temporal: "vigente" });
    const html = conApi(await vigente.abierta);
    expect(html).toContain("Revisá tu correo");
    expect(html.match(/aria-label="Dígito /g)).toHaveLength(6);
    expect(html).not.toContain('type="password"');
  } finally {
    correo.verificacion = { status: "verified", strategy: "email_code" };
  }
  expect(correoConfirmado({ status: "verified", strategy: "email_code" })).toBe(true);
  // Cargado por la API: no prueba que la persona reciba ese correo.
  expect(correoConfirmado({ status: "verified", strategy: "admin" })).toBe(false);
  expect(correoConfirmado(null)).toBe(false);
});

test("los campos de contraseña usan el autocompletado de una nueva y nunca van en la dirección", () => {
  const html = conApi(<ElegirClave alSalir={() => undefined} alMirar={() => undefined} />);
  expect(html.match(/type="password"/g)).toHaveLength(2);
  expect(html.match(/autoComplete="new-password"/gi)).toHaveLength(2);
  expect(html).toMatch(/<form [^>]*method="post"/);
  const ingreso = readFileSync("ingreso/Ingreso.tsx", "utf8");
  expect(ingreso).toContain('<form method="post"');
  expect(ingreso).toContain('autoComplete: "current-password"');
});

test("el cambio de contraseña distingue cada respuesta y ante la duda consulta la sesión", async () => {
  const probar = async (...estados: [number, unknown?][]) => {
    const pedidos: Request[] = [];
    const api = crearApi(async () => "t", "https://api.test", async (pedido) => {
      pedidos.push(pedido);
      const [status, cuerpo] = estados[pedidos.length - 1] ?? [500];
      return status === 204 ? new Response(null, { status }) : Response.json(cuerpo ?? {}, { status });
    });
    const cambio = await cambiarClave(api, "una frase bien larga");
    expect(pedidos.every((p) => !p.url.includes("frase"))).toBe(true);
    return cambio.tipo;
  };
  expect(await probar([204])).toBe("cambiada");
  expect(await probar([422])).toBe("no-admitida");
  expect(await probar([400, { campos: ["clave"] }])).toBe("no-admitida");
  expect(await probar([403])).toBe("volver-a-mirar");
  expect(await probar([409])).toBe("volver-a-mirar");
  expect(await probar([429])).toBe("reintentar");
  expect(await probar([503], [200, { ...TEMPORAL, clave_temporal: "vigente" }])).toBe("reintentar");
  expect(await probar([503], [200, TEMPORAL])).toBe("cambiada");
  expect(await probar([503], [401])).toBe("sin-confirmar");
  expect(errorDeClave("corta", "corta")).toHaveProperty("clave");
  expect(errorDeClave("una frase bien larga", "otra frase bien larga")).toHaveProperty("repetida");
  expect(avisoDeIngreso("cambiada")).toContain("Ingresá con la nueva");
  expect(avisoDeIngreso("<script>")).toBeUndefined();
});

test("la contraseña temporal aparece una vez, como texto y nunca en un enlace o atributo", () => {
  const html = renderToStaticMarkup(
    <Entrega persona="Julián Acosta" correo="julian@example.com" acceso={ACCESO} listo="/panel/a/usuarios" />,
  );
  expect(html.split(CLAVE)).toHaveLength(2);
  expect(html).toContain(`<code translate="no">${CLAVE}</code>`);
  expect(html).toContain("vence el 4 de enero");
});

test("un reintento o una cuenta existente no muestran ninguna contraseña", () => {
  const mostrar = (acceso: typeof YA_ENTREGADA) =>
    renderToStaticMarkup(<Entrega persona="Ana" acceso={acceso} listo="/panel" />);
  expect(mostrar(YA_ENTREGADA)).toContain("no se puede volver a ver");
  expect(mostrar({ tipo: "cuenta_existente" })).toContain("la contraseña que ya usa");
  expect(mostrar(YA_ENTREGADA)).not.toContain("<code");
});

test("al dejar la página se olvida la contraseña", () => {
  const ventana = new EventTarget();
  const olvidar = vi.fn();
  const dejarDeEscuchar = alDejarLaPagina(olvidar, ventana);
  ventana.dispatchEvent(new Event("pagehide"));
  expect(olvidar).toHaveBeenCalledOnce();
  dejarDeEscuchar();
  ventana.dispatchEvent(new Event("pagehide"));
  expect(olvidar).toHaveBeenCalledOnce();
});

test("ningún módulo escribe en el almacenamiento, las cookies o el historial del navegador", () => {
  const prohibido =
    /localStorage|sessionStorage|indexedDB|document\.cookie|cookieStore|pushState|replaceState|history\./;
  expect(FUENTES.filter((ruta) => prohibido.test(readFileSync(ruta, "utf8")))).toEqual([]);
});

/** Lo que llega al navegador: los módulos con «use client» y todo lo que importan. */
function delNavegador(): Map<string, string> {
  const vistos = new Map<string, string>();
  const seguir = (ruta: string) => {
    if (vistos.has(ruta)) return;
    const texto = readFileSync(ruta, "utf8");
    // Una acción de servidor no viaja: el navegador solo recibe la referencia.
    if (texto.startsWith('"use server"')) return;
    vistos.set(ruta, texto);
    for (const [, tipo, destino] of texto.matchAll(/^(?:import|export|\}) ?(type )?[^;]*?from "(\.[^"]+)"/gms)) {
      if (tipo || !destino) continue;
      const base = join(dirname(ruta), destino).replaceAll("\\", "/");
      const archivo = [`${base}.ts`, `${base}.tsx`].find((r) => FUENTES.includes(r));
      if (archivo) seguir(archivo);
    }
  };
  for (const ruta of FUENTES) {
    if (readFileSync(ruta, "utf8").startsWith('"use client"')) seguir(ruta);
  }
  return vistos;
}

test("al navegador no llegan la lista de localidades, los registros ni la telemetría", () => {
  const modulos = delNavegador();
  expect(modulos.has("acceso/Entrega.tsx")).toBe(true);
  expect(modulos.has("comun/resultado.ts")).toBe(true);
  for (const [ruta, texto] of modulos) {
    expect(texto, ruta).not.toMatch(/from "@inmorural\/georef"|from "pino"|@opentelemetry|console\./);
    expect(ruta).not.toMatch(/comun\/(registro|telemetria)/);
  }
});

test("ninguna pantalla usa estilos en línea, que la política de contenido bloquea", () => {
  expect(FUENTES.filter((ruta) => /\sstyle=/.test(readFileSync(ruta, "utf8")))).toEqual([]);
});

test("del primer ingreso se sale cerrando la sesión", () => {
  const html = conApi(
    <ElegirClave salir={() => undefined} alSalir={() => undefined} alMirar={() => undefined} />,
  );
  expect(html).toContain("Cerrar sesión");
});
