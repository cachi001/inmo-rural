/** Para buscar sin que importen mayúsculas ni tildes. */
const llano = (texto: string) => texto.normalize("NFD").replace(/\p{M}/gu, "").toLocaleLowerCase("es");

export function contiene(busqueda: string, ...textos: string[]): boolean {
  const buscado = llano(busqueda.trim());
  return textos.some((texto) => llano(texto).includes(buscado));
}
