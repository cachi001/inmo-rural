# P01 a P08 · Respuestas comerciales

[Volver al índice](../UX-01.md) · [Probar los estados de Responder consultas](https://cortezalberto.github.io/inmorural-maquetas/respuestas/index.html) · [Verificaciones por tamaño](../../../openspec/changes/p01-p08-respuestas-comerciales/mockups/verify/README.md)

**Registro del 31 de diciembre de 2026.** Se documentaron las correcciones de P04 a P08 en el laboratorio. La versión que debe revisar el equipo está en el [PR 69](https://github.com/cachi001/inmo-rural/pull/69) (`4121e4c`). Esta guía se puede leer sobre la base actual, aunque para reproducir el comportamiento corregido hace falta la versión del panel que lo incorpora.

## P01 a P03 · Condiciones pendientes

- Identificar las versiones instaladas y quién autoriza o detiene la apertura. El identificador local cubre archivos, mientras la instalación requiere evidencia propia.
- Demostrar que el entorno de ensayo y el destino de recuperación son independientes. Una restauración sobre el mismo equipo no cubre la pérdida física del servidor.
- Confirmar accesos, guardia, costos y proveedores. Mantener el ejercicio con identidades inventadas.

## P04 y P05 · Preparación

Usá la maqueta para reconocer los estados. Una vez disponible la versión de ensayo, elegí dos referencias ficticias y observá el panel como vendedor y encargado. Simulá espera, falta de red y denegación. No envíes textos a destinatarios reales.

## P06 a P08 · Casos de regresión

| Caso | Acción | Resultado esperado |
|---|---|---|
| P06 · Vigencia | Intentar copiar dos veces después de un cambio de disponibilidad. | Cada intento exige una comprobación actual. Si falla, el texto no sale. |
| P07 · Selección | Con CA-014 elegida, intentar pasar a CA-015 mientras la copia sigue en curso. | Se mantiene fija la selección hasta que termina la operación del navegador. |
| P08 · Superficie | Comparar la medida mostrada y la compartida, incluidas fracciones de hectárea. | Se conserva la precisión de la superficie. En el ensayo coincidieron las nueve medidas cotejadas. |

[Consultar los requisitos](../../../openspec/changes/p01-p08-respuestas-comerciales/specs/respuesta-copiable/spec.md) · [Plan de producción de DOC-01](https://github.com/cachi001/inmo-rural/blob/58875d265dfb37ec1077db5d3a0e352faac14f0d/docs/actualizacion/produccion.md)
