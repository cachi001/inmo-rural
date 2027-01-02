import type { EntradaDeMenu } from "../comun/entradas";

/** El menú de las páginas públicas, como en las maquetas de C-04. */
export const menu: readonly EntradaDeMenu[] = [
  { texto: "Todas las propiedades", href: "/propiedades", orden: 1 },
  { texto: "Campos", href: "/propiedades?tipo=campo", orden: 2 },
  { texto: "Casas", href: "/propiedades?tipo=casa", orden: 3 },
  { texto: "Lotes", href: "/propiedades?tipo=lote", orden: 4 },
  { texto: "Nosotros", href: "/nosotros", orden: 5 },
  { texto: "Para inmobiliarias", href: "/sumar", orden: 6 },
];
