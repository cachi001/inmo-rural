/** Cómo se consulta por una propiedad. Sin red: se prueba solo. No pide ni guarda datos del visitante. */
import type { Ficha } from "./api";

/**
 * El número para `wa.me`, o nada si no se entiende. Con `+` vale el país que diga. Sin `+` es un celular
 * argentino: se quitan el 54, el 9, el 0 y el 15, y tienen que quedar los diez dígitos con código de área.
 */
export function numeroDeWhatsApp(cargado: string): string | undefined {
  let n = cargado.replace(/\D/g, "");
  const deOtroPais = cargado.trim().startsWith("+") && !n.startsWith("54");
  if (deOtroPais) return /^[1-9]\d{7,14}$/.test(n) ? n : undefined;
  if (n.startsWith("54") && n.length > 11) n = n.slice(2);
  if (n.startsWith("9") && n.length > 10) n = n.slice(1);
  n = n.replace(/^0/, "");
  // El 15 va después del código de área: 11, de tres cifras o de cuatro.
  if (n.length === 12) n = n.replace(/^(11|[23]\d{2}|[23]\d{3})15/, "$1");
  return /^(11|[23]\d)\d{8}$/.test(n) ? `549${n}` : undefined;
}

export type Consulta = { texto: string; enlace: string };

type Datos = Pick<Ficha, "titulo" | "referencia" | "url" | "whatsapp" | "correo">;

/** WhatsApp si el número sirve; si no, el correo. Sin ninguno, se muestra el contacto como texto. */
export function consultaDe({ titulo, referencia, url, whatsapp, correo }: Datos): Consulta | undefined {
  const propiedad = `${titulo} (ref. ${referencia})`;
  const mensaje = mensajeDe({ titulo, referencia, url });
  const numero = whatsapp && numeroDeWhatsApp(whatsapp);
  if (numero) {
    return { texto: "Consultar por WhatsApp", enlace: `https://wa.me/${numero}?text=${encodeURIComponent(mensaje)}` };
  }
  if (!correo) return undefined;
  const destino = encodeURIComponent(correo).replace("%40", "@");
  const asunto = encodeURIComponent(`Consulta por ${propiedad}`);
  return { texto: "Consultar por correo", enlace: `mailto:${destino}?subject=${asunto}&body=${encodeURIComponent(mensaje)}` };
}

const NEXOS = new Set(["de", "del", "la", "las", "los", "el", "y", "e"]);

/** Dos letras para la marca de la inmobiliaria: «Los Algarrobos» es LA y «Campos del Valle», CV. */
export function iniciales(nombre: string): string {
  const palabras = nombre.split(/\s+/).filter((p, i) => p && (i === 0 || !NEXOS.has(p.toLowerCase())));
  return palabras
    .slice(0, 2)
    .map((p) => (/[\p{L}\p{N}]/u.exec(p)?.[0] ?? "").toUpperCase())
    .join("");
}

/** El contacto para la hoja impresa, donde no hay enlaces. */
export function contactoEscrito({ whatsapp, correo, contacto }: Pick<Ficha, "whatsapp" | "correo" | "contacto">): string {
  if (whatsapp) return `WhatsApp ${whatsapp}`;
  return correo ?? contacto;
}

export function mensajeDe({ titulo, referencia, url }: Datos) {
  return `Hola, quiero consultar por ${titulo} (ref. ${referencia}): ${url}`;
}

/** Los enlaces externos se construyen únicamente con una segunda lectura de la misma oferta. */
export function mismaOferta(a: Ficha, b: Ficha): boolean {
  const p = a.precio;
  const q = b.precio;
  return a.url === b.url && a.referencia === b.referencia && a.agencia === b.agencia &&
    a.titulo === b.titulo && a.zona === b.zona && a.tipo === b.tipo && a.operacion === b.operacion &&
    a.ofrecida_m2 === b.ofrecida_m2 && a.cubierta_m2 === b.cubierta_m2 && a.terreno_m2 === b.terreno_m2 &&
    a.contacto === b.contacto && a.whatsapp === b.whatsapp && a.correo === b.correo &&
    a.total === b.total && p.modo === q.modo && (p.modo !== "informado" ||
      (q.modo === "informado" && p.base === q.base && p.moneda === q.moneda && p.importe === q.importe));
}
