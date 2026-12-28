/** Avisos junto a cada campo. La API vuelve a controlar todo. */
export type Errores = Readonly<Record<string, string>>;

const FALTA = "Completá este dato.";
const CORREO = "Escribí un correo completo, como nombre@ejemplo.com.";
const NO_VALIDO = "Revisá este dato: no es válido.";

const AVISOS: Errores = {
  provincia_id: "Elegí la provincia.",
  localidad_id: "Elegí la localidad.",
  whatsapp: "Escribí el número con su código de área, solo con números, espacios y guiones.",
  correo: CORREO,
  slug: "Usá minúsculas sin acentos, números y guiones, como campos-del-valle.",
  "encargado.correo": CORREO,
};

const FORMAS: Readonly<Record<string, RegExp>> = {
  correo: /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/,
  "encargado.correo": /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/,
  whatsapp: /^[+(]?[0-9][0-9 ()-]{5,29}$/,
  slug: /^[a-z0-9]+(-[a-z0-9]+)*$/,
  matricula: /[A-Za-z0-9]/,
  direccion: /[A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ]/,
};

const LARGOS: Readonly<Record<string, number>> = {
  nombre: 80,
  correo: 254,
  "encargado.correo": 254,
  slug: 40,
  matricula: 40,
  direccion: 150,
  motivo: 500,
};

const OPCIONALES: ReadonlySet<string> = new Set(["matricula", "direccion"]);

export type Datos = Readonly<Record<string, string>>;

/** Pasa el formulario a textos sin espacios de más. */
export function leerFormulario(formulario: FormData): Datos {
  const datos: Record<string, string> = {};
  for (const [campo, valor] of formulario) {
    if (typeof valor === "string") datos[campo] = valor.trim();
  }
  return datos;
}

export function controlar(datos: Datos, campos: readonly string[]): Errores {
  const errores: Record<string, string> = {};
  for (const campo of campos) {
    const valor = datos[campo] ?? "";
    const largo = LARGOS[campo];
    if (!valor) {
      if (!OPCIONALES.has(campo)) errores[campo] = campo.endsWith("_id") ? (AVISOS[campo] ?? FALTA) : FALTA;
    } else if (largo && valor.length > largo) {
      errores[campo] = `Usá ${largo} caracteres como máximo.`;
    } else if (FORMAS[campo]?.test(valor) === false) {
      errores[campo] = AVISOS[campo] ?? NO_VALIDO;
    }
  }
  // El contrato tiene un solo nombre: los dos juntos no pueden pasar de 80.
  if (campos.includes("encargado.apellido") && unirNombre(datos).length > 80) {
    errores["encargado.nombre"] ??= "El nombre y el apellido juntos no pueden pasar de 80 caracteres.";
  }
  return errores;
}

/** Lleva los campos que nombró la API a los del formulario. */
export function erroresDeCampos(campos: readonly string[], conocidos: readonly string[]): Errores {
  const errores: Record<string, string> = {};
  for (const campo of campos) {
    if (conocidos.includes(campo)) errores[campo] = AVISOS[campo] ?? NO_VALIDO;
  }
  return errores;
}

export function unirNombre(datos: Datos): string {
  return `${datos["encargado.nombre"] ?? ""} ${datos["encargado.apellido"] ?? ""}`.trim();
}

/** El contrato rechaza un motivo sin letras ni números. */
export function errorDeMotivo(motivo: string): string | undefined {
  if (!/[A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ]/.test(motivo)) return "Escribí el motivo.";
  return motivo.length > 500 ? "Usá 500 caracteres como máximo." : undefined;
}
