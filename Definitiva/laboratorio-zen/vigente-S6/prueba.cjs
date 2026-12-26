// Ejecuta la RN08 vigente (R14-S6) contra sus 18 casos. Sólo lee archivos locales.
const fs = require('node:fs'), path = require('node:path'), assert = require('node:assert/strict');
const { ZenEngine } = require('@gorules/zen-engine');
const leer = f => fs.readFileSync(path.join(__dirname, f));
(async () => {
  const decision = new ZenEngine().createDecision(leer('RN08.json'));
  const casos = JSON.parse(leer('Casos-18.json'));
  let fallas = 0;
  for (const { agencia, caso, entrada, esperado } of casos) {
    const { result } = await decision.evaluate(entrada);
    try { assert.deepEqual(result, esperado); }
    catch { fallas++; console.log('FALLA', agencia, caso, JSON.stringify(result), 'esperado', JSON.stringify(esperado)); }
  }
  console.log(`${casos.length - fallas} de ${casos.length} casos correctos`);
  process.exitCode = fallas ? 1 : 0;
})().catch(e => { console.error(e); process.exitCode = 1; });
