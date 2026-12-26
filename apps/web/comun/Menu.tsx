import { type EntradaDeMenu, ordenarMenu } from "./entradas";

export function Menu({ entradas }: { entradas: readonly EntradaDeMenu[] }) {
  if (entradas.length === 0) return null;
  return (
    <nav aria-label="Principal">
      {ordenarMenu(entradas).map((entrada) => (
        <a key={entrada.href} href={entrada.href}>
          {entrada.texto}
        </a>
      ))}
    </nav>
  );
}
