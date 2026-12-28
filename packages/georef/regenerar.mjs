// Baja provincias y localidades de Georef y reescribe datos.json. Si algo no cierra, no escribe.
import { writeFileSync } from "node:fs";

const API = "https://apis.datos.gob.ar/georef/api/v2.0";
const MAXIMO = 5000;

function exigir(condicion, mensaje) {
  if (!condicion) throw new Error(mensaje);
}

async function bajar(recurso, campos) {
  const filas = [];
  let total;
  do {
    const consulta = new URLSearchParams({ campos, max: MAXIMO, inicio: filas.length });
    const respuesta = await fetch(`${API}/${recurso}?${consulta}`);
    exigir(respuesta.ok, `Georef respondió ${respuesta.status} al pedir ${recurso}`);
    const pagina = await respuesta.json();
    exigir(pagina[recurso].length > 0, `Georef cortó la lista de ${recurso}`);
    filas.push(...pagina[recurso]);
    total = pagina.total;
  } while (filas.length < total);
  exigir(new Set(filas.map((fila) => fila.id)).size === total, `Hay ${recurso} repetidas`);
  return filas;
}

const clave = (nombre) => nombre.toLocaleLowerCase("es");
const porNombre = (a, b) => a.nombre.localeCompare(b.nombre, "es") || (a.id < b.id ? -1 : 1);

function repetidos(lugares) {
  const vistos = Map.groupBy(lugares, (lugar) => clave(lugar.nombre));
  return new Set([...vistos].filter(([, grupo]) => grupo.length > 1).map(([nombre]) => nombre));
}

const provincias = await bajar("provincias", "id,nombre");
const todas = await bajar("localidades", "id,nombre,provincia.id,departamento.nombre");

const ids = new Set(provincias.map((provincia) => provincia.id));
exigir(ids.size === 24, `Se esperaban 24 provincias y vinieron ${ids.size}`);
for (const { id, provincia } of todas) {
  exigir(/^[0-9]{8,11}$/.test(id), `Identificador con otro formato: ${id}`);
  exigir(ids.has(provincia.id) && id.startsWith(provincia.id), `${id} no es de su provincia`);
}

// Georef repite algunas localidades como «entidad» de sí mismas (Merlo dentro de Merlo).
// Queda la localidad: la entidad tiene su mismo nombre y su identificador empieza igual.
const porId = new Map(todas.map((localidad) => [localidad.id, localidad]));
const localidades = todas.filter(({ id, nombre }) => {
  const madre = id.length > 8 ? porId.get(id.slice(0, 8)) : undefined;
  return madre === undefined || clave(madre.nombre) !== clave(nombre);
});

const datos = provincias.sort(porNombre).map(({ id, nombre }) => {
  const propias = localidades.filter((localidad) => localidad.provincia.id === id);
  const ambiguos = repetidos(propias);
  const lugares = propias
    .map((localidad) => ({
      id: localidad.id,
      nombre: ambiguos.has(clave(localidad.nombre))
        ? `${localidad.nombre} (${localidad.departamento.nombre})`
        : localidad.nombre,
    }))
    .sort(porNombre);
  exigir(repetidos(lugares).size === 0, `Quedan nombres iguales en ${nombre}`);
  return { id, nombre, localidades: lugares };
});

// Una localidad por línea, para que una actualización se pueda revisar.
const texto = datos
  .map(({ id, nombre, localidades: lugares }) => {
    const lineas = lugares.map((lugar) => JSON.stringify(lugar)).join(",\n");
    return `{"id":"${id}","nombre":${JSON.stringify(nombre)},"localidades":[\n${lineas}\n]}`;
  })
  .join(",\n");
writeFileSync(new URL("datos.json", import.meta.url), `[\n${texto}\n]\n`);
console.log(
  `${datos.length} provincias y ${localidades.length} localidades;` +
    ` ${todas.length - localidades.length} entidades repetidas quedaron afuera`,
);
