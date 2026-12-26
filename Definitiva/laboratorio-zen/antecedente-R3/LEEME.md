# Laboratorio de ZEN · R3 (antecedente)

**No es la regla vigente.** Esta RN08 usa otras entradas y salidas que la de R14-S6 (ver `../vigente-S6/`). Se conserva por el ejecutor y por los ejemplos RN31 y RN33, de funciones que el piloto no incluye.

Ensayo local con @gorules/zen-engine 2.1.12 y Node.js 24.12.0 sobre Windows x64. El SDK ejecutó 19 evaluaciones con hechos admitidos y el validador del ensayo rechazó cinco entradas antes de invocar el motor. Se compararon los 24 resultados esperados. [Resultados](resultados.json) · [Casos](casos.json) · [Dominios de entrada](contratos.json).

Los archivos [RN08](RN08.json), [RN31](RN31.json) y [RN33](RN33.json) son ejemplos JDM editables. Están sujetos a D04, D06 y D12. Una tabla por sí sola presupone el filtro de entradas del adaptador. No usar como configuración activa. En una copia aislada de esta carpeta se puede reproducir la prueba con Node y npm.

```sh
npm install --no-save --ignore-scripts @gorules/zen-engine@2.1.12
node prueba.cjs
```

El ensayo lee únicamente archivos locales. Cada caso tiene entrada y salida esperada. El proceso falla ante la primera diferencia. No prueba la base, el trabajador real, la portabilidad del binario a Linux, permisos, concurrencia, rendimiento o tolerancia a fallas de la aplicación. [SDK oficial](https://docs.gorules.io/developers/sdks/nodejs).
