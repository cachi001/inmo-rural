/** Cada módulo exporta `menu` desde su `menu.ts`; no hay una lista central. */
export type EntradaDeMenu = {
  texto: string;
  href: `/${string}`;
  orden: number;
};

export function ordenarMenu(entradas: readonly EntradaDeMenu[]): EntradaDeMenu[] {
  return entradas.toSorted(
    (a, b) => a.orden - b.orden || a.href.localeCompare(b.href, "es"),
  );
}
