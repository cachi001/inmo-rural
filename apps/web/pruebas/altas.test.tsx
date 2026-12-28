import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { contiene } from "../comun/parecido";
import { aprobar, direccionOcupada, rechazar } from "../administracion/resolver";
import { armarRenglones, type Solicitud } from "../administracion/tipos";
import { armarAlta, armarCambio, armarSolicitud } from "../alta/datos";
import { enviarSolicitud } from "../alta/enviarSolicitud";
import { Solicitud as PantallaDeSolicitud } from "../alta/Solicitud";
import { diaYHora } from "../comun/fechas";
import { crearIntentos, intentar } from "../comun/intento";
import { buscarEnPaginas, leerPrimeras, leerTodo } from "../comun/paginas";
import { Inmobiliarias } from "../administracion/Inmobiliarias";
import { crearApi, falloDe, type Resultado } from "../comun/resultado";
import { controlar, erroresDeCampos, errorDeMotivo, leerFormulario } from "../comun/validar";
import { Equipo } from "../panel/Equipo";
import { accionesPosibles, textoDeClave } from "../panel/Integrante";
import { encargadosActivos, type Miembro, nombreCorto } from "../panel/perfiles";

const FORMULARIO = {
  nombre: " Campos del Valle ",
  provincia_id: "14",
  localidad_id: "14119010",
  matricula: "",
  direccion: "",
  whatsapp: "351 555 0110",
  correo: "consultas@camposdelvalle.example",
  slug: "campos-del-valle",
  "encargado.nombre": "Diego",
  "encargado.apellido": "Sosa",
  "encargado.correo": "diego.sosa@example.com",
};
const CAMPOS = Object.keys(FORMULARIO);

const SOLICITUD: Solicitud = {
  id: "5d0c6a5e-0000-4000-8000-000000000001",
  estado: "pendiente",
  version: 3,
  nombre: "Campos del Valle",
  provincia_id: "14",
  localidad_id: "14119010",
  whatsapp: "351 555 0110",
  correo: "consultas@camposdelvalle.example",
  slug: "campos-del-valle",
  encargado: { nombre: "Diego Sosa", correo: "diego.sosa@example.com" },
  creada_en: "2026-12-27T21:40:00Z",
};

function leer(cambios: Record<string, string> = {}) {
  const formulario = new FormData();
  for (const [campo, valor] of Object.entries({ ...FORMULARIO, ...cambios })) {
    formulario.set(campo, valor);
  }
  return leerFormulario(formulario);
}

/** Una API de mentira que anota cada pedido. */
function apiQueResponde(...respuestas: [status: number, cuerpo?: unknown][]) {
  const pedidos: Request[] = [];
  const api = crearApi(
    async () => "token-de-prueba",
    "https://api.test",
    async (pedido) => {
      pedidos.push(pedido);
      const [status, cuerpo] = respuestas[pedidos.length - 1] ?? [503, {}];
      return cuerpo === undefined
        ? new Response(null, { status, headers: { "Content-Length": "0" } })
        : Response.json(cuerpo, { status });
    },
  );
  return { api, pedidos };
}

test("la solicitud une nombre y apellido, y no manda los opcionales vacíos", () => {
  expect(controlar(leer(), CAMPOS)).toEqual({});
  const cuerpo = armarSolicitud(leer());
  expect(cuerpo).toEqual({
    nombre: "Campos del Valle",
    provincia_id: "14",
    localidad_id: "14119010",
    whatsapp: "351 555 0110",
    correo: "consultas@camposdelvalle.example",
    slug: "campos-del-valle",
    encargado: { nombre: "Diego Sosa", correo: "diego.sosa@example.com" },
  });
  expect(armarAlta(leer({ direccion: "San Martín 120" }))).toMatchObject({ direccion: "San Martín 120" });
  expect(armarCambio(leer({ zona_horaria: "America/Argentina/Buenos_Aires" }))).not.toHaveProperty("slug");
});

test("cada dato mal escrito se señala en su campo", () => {
  const errores = controlar(
    leer({ "encargado.correo": "diego.sosa@", slug: "Campos del Valle", whatsapp: "", localidad_id: "" }),
    CAMPOS,
  );
  expect(Object.keys(errores).sort()).toEqual(["encargado.correo", "localidad_id", "slug", "whatsapp"]);
  expect(errores["encargado.correo"]).toContain("nombre@ejemplo.com");
  expect(controlar(leer({ "encargado.apellido": "a".repeat(80) }), CAMPOS)).toHaveProperty(["encargado.nombre"]);
  expect(erroresDeCampos(["localidad_id", "desconocido"], CAMPOS)).toEqual({ localidad_id: "Elegí la localidad." });
  expect(errorDeMotivo("  ...  ")).toBe("Escribí el motivo.");
  expect(errorDeMotivo("Sin respuesta")).toBeUndefined();
});

test("la solicitud pública va sin sesión y distingue lo que responde la API", async () => {
  const pedir = vi.fn<(pedido: Request) => Promise<Response>>(async () =>
    Response.json({ estado: "recibida" }, { status: 202 }),
  );
  expect((await enviarSolicitud(armarSolicitud(leer()), "https://api.test", pedir)).bien).toBe(true);
  const pedido = pedir.mock.calls[0]?.[0];
  expect(pedido?.url).toBe("https://api.test/api/v1/solicitudes");
  expect(pedido?.headers.has("authorization")).toBe(false);

  const responder = (status: number, cuerpo: unknown) =>
    enviarSolicitud(armarSolicitud(leer()), "https://api.test", async () => Response.json(cuerpo, { status }));
  expect(await responder(400, { campos: ["localidad_id"] })).toEqual({
    bien: false,
    fallo: { estado: 400, campos: ["localidad_id"] },
  });
  expect(await responder(429, {})).toMatchObject({ fallo: { estado: 429 } });
  // La entrada puede cortar con una página que no es JSON, y la red puede fallar.
  const html = await enviarSolicitud(armarSolicitud(leer()), "https://api.test", async () => new Response("<html>", { status: 502 }));
  expect(html).toMatchObject({ fallo: { estado: 503 } });
  const corte = await enviarSolicitud(armarSolicitud(leer()), "https://api.test", async () => {
    throw new TypeError("sin red");
  });
  expect(corte).toMatchObject({ fallo: { estado: 503 } });
});

test("el formulario público no puede dejar los datos en la dirección", () => {
  const html = renderToStaticMarkup(<PantallaDeSolicitud provincias={[]} encabezado={null} />);
  expect(html).toMatch(/<form [^>]*method="post"/);
  expect(html).not.toContain(" style=");
});

test("los reintentos repiten la clave y el identificador hasta tener una respuesta", async () => {
  let numero = 0;
  const intentos = crearIntentos(() => `n${++numero}`);
  const usados: string[] = [];
  const mandar = (cuerpo: string, resultado: Resultado<unknown>) =>
    intentar(intentos, cuerpo, async (_, intento) => {
      usados.push(`${intento.clave}/${intento.id}`);
      return resultado;
    });
  const falla = (estado: number) => ({ bien: false, fallo: falloDe(estado) }) as const;
  await mandar("a", falla(503));
  await mandar("a", falla(429));
  await mandar("a", falla(401));
  await mandar("a", falla(409));
  await mandar("a", falla(503));
  await mandar("b", { bien: true, datos: undefined });
  await mandar("b", { bien: true, datos: undefined });
  expect(usados).toEqual(["n1/n2", "n1/n2", "n1/n2", "n1/n2", "n3/n4", "n5/n6", "n7/n8"]);
});

test("aprobar manda versión, clave, identificador propuesto y dirección; rechazar, solo el motivo", async () => {
  const { api, pedidos } = apiQueResponde([200, { solicitud: SOLICITUD }], [200, { solicitud: SOLICITUD }]);
  const intento = { clave: "clave-1", id: "agencia-1" };
  await aprobar(api, SOLICITUD, "otra-direccion", intento);
  await rechazar(api, SOLICITUD, "Sin respuesta", intento);
  const [uno, dos] = pedidos;
  expect(uno?.url).toBe(`https://api.test/api/v1/solicitudes/${SOLICITUD.id}/resolucion`);
  expect(uno?.headers.get("idempotency-key")).toBe("clave-1");
  expect(uno?.headers.get("x-version-esperada")).toBe("3");
  expect(uno?.headers.get("authorization")).toBe("Bearer token-de-prueba");
  expect(await uno?.json()).toEqual({ decision: "aprobar", agencia_id: "agencia-1", slug: "otra-direccion" });
  expect(await dos?.json()).toEqual({ decision: "rechazar", motivo: "Sin respuesta" });
});

test("un 409 se atribuye a la dirección solo si la API la nombra", () => {
  expect(direccionOcupada(falloDe(409, { campos: ["slug"] }))).toBe(true);
  expect(direccionOcupada(falloDe(409))).toBe(false);
  expect(direccionOcupada(falloDe(400, { campos: ["slug"] }))).toBe(false);
});

test("sin sesión no se manda nada a la API", async () => {
  const pedir = vi.fn(async () => Response.json({}));
  const api = crearApi(async () => null, "https://api.test", pedir);
  expect(await rechazar(api, SOLICITUD, "x", { clave: "c", id: "i" })).toMatchObject({ fallo: { estado: 401 } });
  expect(pedir).not.toHaveBeenCalled();
});

test("una lista larga se junta entera, y si falla una página falla toda", async () => {
  const paginas = async ({ cursor }: { cursor?: string }) =>
    ({ bien: true, datos: cursor ? { items: [2] } : { items: [1], siguiente: "b" } }) as const;
  expect(await leerTodo<number>(async (c) => paginas(c) as Promise<Resultado<{ items: number[]; siguiente?: string }>>)).toEqual({ bien: true, datos: [1, 2] });
  const cortada = await leerTodo<number>(async ({ cursor }) =>
    cursor ? { bien: false, fallo: falloDe(503) } : { bien: true, datos: { items: [1], siguiente: "b" } },
  );
  expect(cortada.bien).toBe(false);
});

test("miles de solicitudes no dejan sin panel a la administración", async () => {
  // Cualquiera puede enviarlas: la lista nunca se termina.
  const pedir = vi.fn(async ({ cursor }: { cursor?: string }) => {
    const n = Number(cursor ?? 0);
    return { bien: true as const, datos: { items: [n], siguiente: String(n + 1) } };
  });
  expect(await leerPrimeras<number>(pedir)).toEqual({ bien: true, datos: { items: [0], hayMas: true } });
  expect(pedir).toHaveBeenCalledTimes(1);
  // Una vieja se encuentra igual, sin tope de páginas.
  expect(await buscarEnPaginas<number>(pedir, (n) => n === 80)).toEqual({ bien: true, datos: 80 });
  const repetida = async () => ({ bien: true as const, datos: { items: [1], siguiente: "igual" } });
  expect(await buscarEnPaginas<number>(repetida, (n) => n === 2)).toEqual({ bien: true, datos: undefined });
});

test("si fallan las solicitudes se ven igual las inmobiliarias", () => {
  const renglon = { id: "a", nombre: "Los Algarrobos", lugar: "", encargado: "", situacion: "habilitada" } as const;
  const pagina = renderToStaticMarkup(<Inmobiliarias renglones={[renglon]} faltan hayMas />);
  expect(pagina).toContain("Los Algarrobos");
  expect(pagina).toContain("No pudimos cargar todas las solicitudes");
  expect(pagina).toContain("Hay más solicitudes");
  // No afirma cantidades que no conoce.
  expect(pagina).not.toContain("No hay solicitudes por responder");
  // Los filtros no llevan números: con muchas inmobiliarias no entrarían.
  expect(pagina).not.toMatch(/(Pendientes|Habilitadas|Rechazadas|Todas) \d/);
  expect(pagina).toContain('aria-label="Acciones de Los Algarrobos"');
  const vacia = renderToStaticMarkup(<Inmobiliarias renglones={[]} faltan />);
  expect(vacia).not.toContain("Todavía no hay inmobiliarias");
});

test("la lista de la plataforma no repite una solicitud aprobada", () => {
  const renglones = armarRenglones(
    [{ id: "a", slug: "a", nombre: "A", estado: "suspendida", version: 1 }],
    [
      SOLICITUD,
      { ...SOLICITUD, id: "2", estado: "aprobada", agencia_id: "a" },
      { ...SOLICITUD, id: "3", estado: "rechazada" },
    ],
    () => "Oncativo, Córdoba",
  );
  expect(renglones.map((r) => r.situacion)).toEqual(["suspendida", "pendiente", "rechazada"]);
});

test("cada estado ofrece solo los cambios que admite el contrato", () => {
  const miembro: Miembro = { id: "m", persona_id: "p", nombre: "Ana Zalazar", perfil: "encargado", estado: "activa", version: 1 };
  expect(accionesPosibles(miembro)).toEqual(["perfil", "suspender", "revocar"]);
  expect(accionesPosibles({ ...miembro, clave_temporal: "vigente" })[0]).toBe("revocar");
  const vence = { ...miembro, clave_vence_en: "2027-01-04T15:00:00Z" };
  expect(textoDeClave({ ...vence, clave_temporal: "vigente" })).toContain("Vence el 4 de enero.");
  expect(textoDeClave({ ...vence, clave_temporal: "vencida" })).toBe("Venció sin que la cambie.");
  expect(accionesPosibles({ ...miembro, estado: "suspendida" })).toEqual(["activar", "revocar"]);
  expect(accionesPosibles({ ...miembro, estado: "revocada" })).toEqual([]);
  expect(encargadosActivos([miembro, { ...miembro, estado: "suspendida" }])).toBe(1);
  expect(nombreCorto("Lucía Ferreyra")).toBe("Lucía F.");
  expect(diaYHora("2026-12-27T21:40:00Z")).toBe("27 de diciembre, 18:40");
});

test("el buscador no distingue mayúsculas ni tildes", () => {
  expect(contiene("  lucia ", "Los Algarrobos", "Lucía Ferreyra")).toBe(true);
  expect(contiene("ALGARR", "Los Algarrobos")).toBe(true);
  expect(contiene("", "Los Algarrobos")).toBe(true);
  expect(contiene("sierra", "Los Algarrobos", "")).toBe(false);
});

test("agregar una persona se abre aparte y solo lo ofrece a quien administra", () => {
  const agencia = { id: "a", nombre: "Los Algarrobos", slug: "los-algarrobos" };
  const pantalla = (administra: boolean) =>
    renderToStaticMarkup(<Equipo agencia={agencia} miembros={[]} administra={administra} />);
  expect(pantalla(true)).toContain("+ Agregar persona");
  expect(pantalla(true)).not.toContain("Correo para ingresar");
  expect(pantalla(false)).not.toContain("+ Agregar persona");
});
