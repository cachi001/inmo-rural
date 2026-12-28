// Falla si el cliente guardado no es el que genera el contrato vigente.
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const carpeta = mkdtempSync(join(tmpdir(), "cliente-"));
const nuevo = join(carpeta, "contrato.ts");
const leer = (ruta) => readFileSync(ruta, "utf8").replaceAll("\r\n", "\n");
try {
  // Con node y no con node_modules/.bin, que en Windows no es ejecutable.
  execFileSync(
    process.execPath,
    ["node_modules/openapi-typescript/bin/cli.js", "../../Definitiva/anexos/openapi.json", "-o", nuevo],
    { stdio: "pipe" },
  );
  if (leer(nuevo) !== leer("src/contrato.ts")) {
    console.error(
      "El cliente no coincide con el contrato. Regeneralo con: sh infra/generar-cliente.sh",
    );
    process.exitCode = 1;
  }
} finally {
  rmSync(carpeta, { recursive: true });
}
