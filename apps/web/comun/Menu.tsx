import { type EntradaDeMenu, ordenarMenu } from "./entradas";

export function Menu({
  entradas,
  actual,
  dibujos,
}: {
  entradas: readonly EntradaDeMenu[];
  actual?: string | undefined;
  /** El dibujo de cada dirección, para el menú del teléfono. */
  dibujos?: Record<string, string>;
}) {
  if (entradas.length === 0) return null;
  return (
    <nav aria-label="Principal">
      {ordenarMenu(entradas).map((entrada) => (
        <a key={entrada.href} href={entrada.href} aria-current={entrada.href === actual ? "page" : undefined}>
          {dibujos?.[entrada.href] && (
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <path d={dibujos[entrada.href]} />
            </svg>
          )}
          {entrada.texto}
        </a>
      ))}
    </nav>
  );
}
