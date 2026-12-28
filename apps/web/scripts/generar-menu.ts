// Reúne los `menu.ts` de cada módulo en un índice que no se versiona.
import { existsSync, mkdirSync, readdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

/** `raiz` es la carpeta de la web. */
export function generarIndice(raiz: string): string {
  const modulos = readdirSync(raiz, { withFileTypes: true })
    // `generado` queda afuera: el índice se llama igual y se importaría a sí mismo.
    .filter((e) => e.isDirectory() && e.name !== "generado" && existsSync(join(raiz, e.name, "menu.ts")))
    .map((e) => e.name)
    .sort();
  const importaciones = modulos.map(
    (m, i) => `import { menu as m${i} } from "../${m}/menu";\n`,
  );
  const lista = modulos.map((_, i) => `...m${i}`).join(", ");
  return `// Generado por scripts/generar-menu.ts. No editar.
import type { EntradaDeMenu } from "../comun/entradas";
${importaciones.join("")}
export const entradas: readonly EntradaDeMenu[] = [${lista}];
`;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const raiz = join(import.meta.dirname, "..");
  mkdirSync(join(raiz, "generado"), { recursive: true });
  writeFileSync(join(raiz, "generado/menu.ts"), generarIndice(raiz));
}
