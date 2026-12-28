/** Une clases de estilo y saltea las que no corresponden. */
export function clases(...nombres: (string | false | undefined)[]): string {
  return nombres.filter(Boolean).join(" ");
}
