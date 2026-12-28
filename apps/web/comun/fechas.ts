/** Con zona fija, el servidor y el navegador escriben lo mismo. */
const ZONA = "America/Argentina/Buenos_Aires";
const DIA = new Intl.DateTimeFormat("es-AR", { day: "numeric", month: "long", timeZone: ZONA });
const HORA = new Intl.DateTimeFormat("es-AR", {
  hour: "2-digit",
  minute: "2-digit",
  hourCycle: "h23",
  timeZone: ZONA,
});

/** «4 de enero» */
export function dia(fecha: string): string {
  return DIA.format(new Date(fecha));
}

/** «27 de diciembre, 18:40» */
export function diaYHora(fecha: string): string {
  const momento = new Date(fecha);
  return `${DIA.format(momento)}, ${HORA.format(momento)}`;
}
