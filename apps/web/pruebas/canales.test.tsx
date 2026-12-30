import { renderToStaticMarkup } from "react-dom/server";
import { expect, test, vi } from "vitest";

import { BajasPorCanal } from "../canales/BajasPorCanal";
import { PantallaDeCanales } from "../canales/Canales";
import {
  type Baja,
  type Canal,
  candidatos,
  cuando,
  errorDeConstancia,
  leerCanal,
  lugarLibre,
  motivoDe,
  vencimiento,
} from "../canales/datos";
import { EditarCanal } from "../canales/Editar";
import { ContextoDeApi } from "../comun/api";
import type { Api } from "../comun/resultado";
import type { Miembro } from "../panel/perfiles";

vi.mock("next/navigation", () => ({ useRouter: () => ({ refresh: () => undefined }) }));

const AHORA = "2026-12-30T15:00:00Z"; // 12:00 en Argentina
const id = (n: number) => `00000000-0000-4000-8000-${String(n).padStart(12, "0")}`;
const LUCIA = { membresia_id: id(1), nombre: "Lucía Ferreyra", activo: true };
const MARTIN = { membresia_id: id(2), nombre: "Martín Ojeda", activo: true };
const CANAL: Canal = {
  id: id(10),
  numero: 1,
  nombre: "Portal de ensayo",
  titular: LUCIA,
  suplente: MARTIN,
  plazo_horas: 24,
  listo: true,
  version: 3,
};
const BAJA: Baja = {
  oferta_id: id(20),
  referencia: "la-014",
  titulo: "Campo La Aurora",
  visibilidad: "publicada",
  disponibilidad: "vendida",
  canal_id: CANAL.id,
  canal: CANAL.nombre,
  titular: LUCIA,
  suplente: MARTIN,
  desde: "2026-12-28T19:05:00Z",
  vence_en: "2026-12-29T19:05:00Z",
  estado: "vencida",
  puede_confirmar: true,
};
const CONFIRMADA: Baja = {
  ...BAJA,
  estado: "confirmada",
  puede_confirmar: false,
  resultado: "retirada",
  constancia: "El portal dice «no disponible».",
  confirmada_por: "Lucía Ferreyra",
  confirmada_en: "2026-12-30T13:42:00Z",
};
const sinRed: Api = async () => ({ bien: false, fallo: { estado: 503, campos: [] } });
const pantalla = (canales: Canal[], bajas: Baja[], administra = true, total = bajas.length) =>
  renderToStaticMarkup(
    <ContextoDeApi value={sinRed}>
      <PantallaDeCanales
        agencia={{ id: id(30), slug: "ensayo-1" }}
        datos={{ canales, bajas, total_de_bajas: total }}
        administra={administra}
        ahora={AHORA}
      />
    </ContextoDeApi>,
  );

test("el vencimiento se dice en hora argentina, también al cruzar la medianoche", () => {
  expect(vencimiento(BAJA, AHORA)).toBe("Venció ayer a las 16:05");
  expect(vencimiento({ estado: "pendiente", vence_en: "2026-12-31T02:30:00Z" }, AHORA)).toBe("Vence hoy a las 23:30");
  expect(cuando("2026-12-31T03:10:00Z", AHORA)).toBe("mañana a las 00:10");
  expect(cuando("2026-12-27T21:40:00Z", AHORA)).toBe("el 27 de diciembre a las 18:40");
});

test("dice por qué dejó de ofrecerse", () => {
  const motivo = (visibilidad: Baja["visibilidad"], disponibilidad: Baja["disponibilidad"]) =>
    motivoDe({ visibilidad, disponibilidad }).texto;
  expect(motivo("publicada", "reservada")).toBe("Reservada");
  expect(motivo("oculta", "reservada")).toBe("Reservada");
  expect(motivo("oculta", "disponible")).toBe("No se ve");
  expect(motivo("retirada", "disponible")).toBe("Retirada");
  expect(motivo("publicada", "alquilada")).toBe("Alquilada");
});

test("solo encargados y vendedores activos pueden hacerse cargo", () => {
  const miembro = (n: number, nombre: string, perfil: Miembro["perfil"], estado: Miembro["estado"]): Miembro => ({
    id: id(n),
    persona_id: id(n + 50),
    nombre,
    perfil,
    estado,
    version: 1,
  });
  const equipo = [
    miembro(1, "Martín", "vendedor", "activa"),
    miembro(2, "Ángela", "encargado", "activa"),
    miembro(3, "Rocío", "colaborador", "activa"),
    miembro(4, "Diego", "vendedor", "suspendida"),
  ];
  expect(candidatos(equipo).map((m) => m.nombre)).toEqual(["Ángela", "Martín"]);
  expect(lugarLibre([])).toBe(1);
  expect(lugarLibre([{ ...CANAL, numero: 2 }])).toBe(1);
  expect(lugarLibre([CANAL, { ...CANAL, numero: 2 }])).toBeUndefined();
});

test("el formulario marca lo que falta y no admite a la misma persona dos veces", () => {
  const leer = (campos: Record<string, string>) => {
    const datos = new FormData();
    for (const [campo, valor] of Object.entries(campos)) datos.set(campo, valor);
    return leerCanal(datos);
  };
  expect(Object.keys(leer({ nombre: " .. ", plazo_horas: "24" }).errores)).toEqual(["nombre", "titular_id", "suplente_id"]);
  const bien = { nombre: " Portal ", titular_id: id(1), suplente_id: id(2), plazo_horas: "48" };
  expect(leer({ ...bien, suplente_id: id(1) }).errores).toEqual({ suplente_id: "Elegí a alguien distinto del titular." });
  expect(leer(bien)).toEqual({
    cuerpo: { nombre: "Portal", titular_id: id(1), suplente_id: id(2), plazo_horas: 48 },
    errores: {},
  });
  expect(errorDeConstancia(" ... ")).toBe("Escribí cómo lo comprobaste.");
  expect(errorDeConstancia("a".repeat(501))).toBeDefined();
  expect(errorDeConstancia("Lo vi")).toBeUndefined();
});

test("cada persona ve el botón solo en las bajas que puede confirmar", () => {
  const html = pantalla([CANAL], [BAJA, { ...BAJA, oferta_id: id(21), puede_confirmar: false }], false);
  expect(html.match(/Confirmar baja/g)).toHaveLength(1);
  expect(html).toContain("La confirma su responsable");
  expect(html).toContain("Venció ayer a las 16:05");
  // El vendedor no cambia los canales.
  expect(html).not.toContain("Editar");
  expect(html).not.toContain("Agregar");
  expect(pantalla([CANAL], [BAJA])).toContain('href="/panel/ensayo-1/canales/2"');
  expect(pantalla([CANAL], [BAJA], true, 140)).toContain("de 140");
});

test("un canal bloqueado dice quién falta y no deja confirmar", () => {
  const suplente = { ...MARTIN, activo: false };
  const bloqueado = { ...CANAL, suplente, listo: false };
  const baja = { ...BAJA, suplente, puede_confirmar: false };
  const html = pantalla([bloqueado], [baja]);
  expect(html).toContain("«Portal de ensayo» está bloqueado");
  expect(html).toContain("Martín Ojeda ya no puede hacerse cargo");
  expect(html).toContain("Falta asignar");
  expect(html).not.toContain("Confirmar baja");
  expect(html).toContain('href="/panel/ensayo-1/canales/1"');
  // Quien no administra no ve un enlace que no puede usar.
  expect(pantalla([bloqueado], [baja], false)).not.toContain("/canales/1");
});

test("sin canales, solo el encargado ve cómo agregar uno", () => {
  expect(pantalla([], [])).toContain("Agregar canal");
  expect(pantalla([], [], false)).not.toContain("Agregar canal");
  expect(pantalla([CANAL], [])).toContain("No hay avisos por bajar");
});

test("al editar no propone a quien ya no puede", () => {
  const html = renderToStaticMarkup(
    <ContextoDeApi value={sinRed}>
      <EditarCanal
        agencia={{ id: id(30), nombre: "Los Algarrobos", slug: "ensayo-1" }}
        numero={1}
        canal={{ ...CANAL, plazo_horas: 36, suplente: { ...MARTIN, activo: false }, listo: false }}
        personas={[{ id: id(1), nombre: "Lucía Ferreyra" }]}
      />
    </ContextoDeApi>,
  );
  expect(html).toContain("Falta el suplente");
  expect(html).toContain("Martín Ojeda ya no puede hacerse cargo");
  expect(html).not.toContain(`value="${id(2)}"`);
  // Conserva un plazo que no está en la lista.
  expect(html).toContain('<option value="36" selected="">36 horas</option>');
});

test("la propiedad muestra la constancia y lo que falta", () => {
  const recuadro = (bajas: Baja[] | "sin_servicio", seOfrece = false) =>
    renderToStaticMarkup(<BajasPorCanal bajas={bajas} seOfrece={seOfrece} slug="ensayo-1" ahora={AHORA} />);
  const html = recuadro([CONFIRMADA, { ...BAJA, canal_id: id(11), canal: "Redes" }]);
  expect(html).toContain("Lucía Ferreyra · hoy a las 10:42");
  expect(html).toContain("El portal dice «no disponible».");
  expect(html).toContain("Venció ayer a las 16:05");
  expect(html).toContain("Ver en Canales");
  expect(recuadro([CONFIRMADA])).not.toContain("Ver en Canales");
  expect(recuadro([{ ...CONFIRMADA, resultado: "no_publicada" }])).toContain("no estaba publicada");
  expect(recuadro([], true)).toContain("Mientras se ofrezca no hay avisos por bajar");
  expect(recuadro([])).toBe("");
  expect(recuadro("sin_servicio")).toContain("No pudimos cargarlas");
});

test("con bajas pendientes el nombre queda fijo y se dice por qué", () => {
  const editar = (conBajas: boolean, canal: Canal | undefined = CANAL) =>
    renderToStaticMarkup(
      <ContextoDeApi value={sinRed}>
        <EditarCanal
          agencia={{ id: id(30), nombre: "Los Algarrobos", slug: "ensayo-1" }}
          numero={1}
          canal={canal}
          conBajas={conBajas}
          personas={[LUCIA, MARTIN].map((m) => ({ id: m.membresia_id, nombre: m.nombre }))}
        />
      </ContextoDeApi>,
    );
  expect(editar(true)).toContain("readOnly");
  expect(editar(true)).toContain("No se puede cambiar mientras tenga bajas pendientes.");
  expect(editar(false)).not.toContain("readOnly");
  expect(editar(false)).toContain("primero bajá los avisos que queden en este");
});
