import { expect, test, vi } from "vitest";
import { conectar } from "../cartera/api";
import { archivosDe, recepcionDe } from "../fotos/api";
import { enviarIntento } from "../fotos/recepcion";

const foto = { id: "02a5e942-d317-4ad2-b31f-586ef2c7ef71", estado: "listo", tipo: "image/jpeg", bytes: 4, version: 2 };
const intento = { archivo: new File(["foto"], "campo.jpg", { type: "image/jpeg" }), clave: "intento" };
const subir = (pedir: typeof fetch, reintento = false) =>
  enviarIntento("sur", "revision", intento, reintento, vi.fn(), pedir);

test("el acuse exige la marca de la API y no usa una galería como comprobante", async () => {
  for (const cuerpo of [{ items: [foto] }, { recepcion_verificada: true, items: [foto, foto] },
    { recepcion_verificada: true, items: [null] },
    { recepcion_verificada: true, items: [{ ...foto, nombre_original: {} }] }]) {
    const api = conectar("https://api.test", "t", "agencia", async () => Response.json(cuerpo));
    await expect(recepcionDe(api, "r", "k")).rejects.toThrow();
  }
});

test("una respuesta paginada no confirma ni descarta un intento individual", async () => {
  for (const items of [[], [foto]]) {
    const api = conectar("https://api.test", "t", "agencia", async () =>
      Response.json({ recepcion_verificada: true, items, siguiente: "otra" }));
    await expect(recepcionDe(api, "r", "k")).rejects.toThrow();
  }
});

test("la galería se detiene si la API devuelve un cursor ya recorrido", async () => {
  const pedir = vi.fn<typeof fetch>().mockResolvedValueOnce(Response.json({ items: [], siguiente: "a" }))
    .mockResolvedValueOnce(Response.json({ items: [], siguiente: "b" }))
    .mockResolvedValueOnce(Response.json({ items: [], siguiente: "a" }))
    .mockResolvedValueOnce(Response.json({ items: [] }));
  await expect(archivosDe(conectar("https://api.test", "t", "agencia", pedir), "o")).rejects.toThrow();
  expect(pedir).toHaveBeenCalledTimes(3);
});

test("consulta la recepción sin poner la clave o la revisión en la URL", async () => {
  const api = conectar("https://api.test", "t", "agencia", async (entrada) => {
    const req = entrada as Request;
    expect(req.method).toBe("GET");
    expect(req.headers.get("Idempotency-Key")).toBe("mi-clave");
    expect(req.headers.get("X-Revision-Id")).toBe("mi-revision");
    expect(req.url).not.toContain("mi-");
    return Response.json({ items: [foto], recepcion_verificada: true });
  });
  expect(await recepcionDe(api, "mi-revision", "mi-clave")).toEqual(foto);
});

test("tras un corte recupera el mismo archivo sin volver a enviar los bytes", async () => {
  const pedir = vi.fn<typeof fetch>().mockRejectedValueOnce(Error("corte"))
    .mockResolvedValueOnce(Response.json({ foto }));
  expect(await subir(pedir)).toEqual({ foto, recuperada: true });
  expect(pedir.mock.calls.map(([, op]) => op?.method)).toEqual(["POST", "GET"]);
  expect(pedir.mock.calls[1]?.[1]?.body).toBeUndefined();
});

test("un reintento primero consulta, solo retransmite tras confirmar ausencia y conserva la clave", async () => {
  const pedir = vi.fn<typeof fetch>().mockResolvedValueOnce(Response.json({ foto: null }))
    .mockResolvedValueOnce(Response.json(foto, { status: 201 }));
  expect(await subir(pedir, true)).toMatchObject({ foto });
  expect(pedir.mock.calls.map(([, op]) => op?.method)).toEqual(["GET", "POST"]);
  for (const [, op] of pedir.mock.calls) {
    expect(new Headers(op?.headers).get("Idempotency-Key")).toBe(intento.clave);
    expect(new Headers(op?.headers).get("X-Revision-Id")).toBe("revision");
  }
});

test("si persiste la caída conserva el estado incierto y no vuelve a transmitir", async () => {
  const pedir = vi.fn<typeof fetch>().mockImplementation(async () => new Response(null, { status: 503 }));
  expect(await subir(pedir)).toEqual({ incierta: true });
  expect(await subir(pedir, true)).toEqual({ incierta: true });
  expect(pedir.mock.calls.map(([, op]) => op?.method)).toEqual(["POST", "GET", "GET"]);
});

test("ante un rechazo de formato ofrece reemplazar solo ese archivo", async () => {
  const pedir = vi.fn<typeof fetch>().mockResolvedValueOnce(Response.json({ mensaje: "Formato" }, { status: 415 }));
  expect(await subir(pedir)).toEqual({ error: "Formato", reemplazar: true });
  expect(pedir).toHaveBeenCalledTimes(1);
});

test("una respuesta incompleta o revocada no confirma la recepción ni habilita una retransmisión", async () => {
  for (const valor of [{ ...foto, estado: "revocado" }, { ...foto, estado: "inexistente" }, { ...foto, bytes: 0 }]) {
    const pedir = vi.fn<typeof fetch>().mockResolvedValueOnce(Response.json({ foto: valor }));
    expect(await subir(pedir, true)).toEqual({ incierta: true });
    expect(pedir).toHaveBeenCalledTimes(1);
  }
});

test.each([{ id: "123" }, { bytes: 5 }, { nombre_original: "x".repeat(256) }])(
  "un acuse inválido no da por recibida la imagen ni repite los bytes (caso %#)", async (cambio) => {
    const invalida = { ...foto, ...cambio };
    const pedir = vi.fn<typeof fetch>().mockResolvedValueOnce(Response.json(invalida, { status: 201 }))
      .mockImplementation(async () => Response.json({ foto: invalida }));
    expect(await subir(pedir)).toEqual({ incierta: true });
    expect(await subir(pedir, true)).toEqual({ incierta: true });
    expect(pedir.mock.calls.map(([, op]) => op?.method)).toEqual(["POST", "GET", "GET"]);
  },
);

test("el nombre viaja solo en el encabezado de la subida y nunca en la URL de consulta", async () => {
  const nombre = "Ñandú 50% + Casa.jpg";
  const archivo = new File(["foto"], nombre, { type: "image/jpeg" });
  const pedir = vi.fn<typeof fetch>().mockRejectedValueOnce(new Error("Corte"))
    .mockResolvedValueOnce(Response.json({ foto: { ...foto, nombre_original: nombre } }));
  const resultado = await enviarIntento("sur", "r", { archivo, clave: "k" }, false, vi.fn(), pedir);
  expect(resultado).toMatchObject({ foto: { nombre_original: nombre }, recuperada: true });
  const [alta, lectura] = pedir.mock.calls;
  expect(new Headers(alta?.[1]?.headers).get("X-Nombre-Archivo")).toBe(encodeURIComponent(nombre));
  expect(new Headers(lectura?.[1]?.headers).has("X-Nombre-Archivo")).toBe(false);
  expect(pedir.mock.calls.map(([url]) => url)).toEqual(["/panel/sur/fotos", "/panel/sur/fotos"]);
});
