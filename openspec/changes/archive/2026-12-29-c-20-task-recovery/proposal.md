# C-20 · Recuperar tareas sin repetir efectos

Estado: propuesta y sus cinco decisiones aprobadas por `m6` el 2026-12-29, como se recomiendan. Autonomía ALTA: el diseño se aprueba antes del código.

## Why

La cola de C-05 ya retoma una tarea cortada y evita que dos intentos confirmen. Quedan tres huecos:

- Una tarea que agota sus intentos queda en `revision` y nadie puede resolverla. Si era una foto, el archivo queda `pendiente` para siempre.
- Al confirmar no se mira si la persona que pidió la tarea sigue teniendo acceso.
- Un trabajador caído no avisa (C-22a lo dejó anotado).

## What Changes

- **Recuperar (B48):** un comando de operación para listar las tareas en `revision` de una agencia y reintentar una. No es una pantalla.
- **Reintentar sin repetir efectos:** el número de intento nunca vuelve a cero. Si volviera, un intento viejo y trabado podría coincidir con el nuevo y confirmar. Se agrega a `trabajo` un tope de intentos por tarea, que el reintento amplía.
- **Revalidar (B81):** antes de confirmar se comprueba también el acceso de quien pidió la tarea.
- **Modo sombra:** esa comprobación nueva arranca solo anotando lo que habría frenado. Se activa después, con una variable.
- **Fotos:** listar los archivos `fallido` y los objetos huérfanos.
- **Medidas:** latido del trabajador y alerta si falta, y tareas en `revision` en el tablero de C-22a.
- **Pruebas:** corte del trabajador y del almacén en cada paso, con PostgreSQL real y en la integral.

**Fuera de alcance:** pantallas, borrar huérfanos, mensajes automáticos, `ET_01` y el motor ZEN.

## Decisiones aprobadas

| # | Decisión | Recomendación | Alternativa |
|---|---|---|---|
| 1 | Cómo se resuelve una tarea en `revision` | Un comando de operación. La ficha no pide pantalla, aunque los diseños de C-05 y C-11a la nombran | Una pantalla para el encargado: suma API, maquetas y horas |
| 2 | Tope de intentos por tarea | Una columna nueva en `trabajo`, que no está en el modelo aprobado | Volver el contador a cero: permite un efecto repetido |
| 3 | Qué hacer si quien pidió la tarea perdió el acceso | Medirlo en modo sombra y decidir con datos. Una foto es de la agencia: frenarla porque se fue quien la subió puede ser un error | Frenar desde el primer día |
| 4 | Comparar RN08 en sombra (B82) | Dejarlo para cuando vuelva ZEN. Hoy hay un solo motor y solo lo usa la API: se compararía consigo mismo | Llevar RN08 al trabajador solo para comparar |
| 5 | Huérfanos | Solo listarlos. Borrar no tiene vuelta atrás y todavía no hay respaldos (C-21) | Borrarlos con una confirmación |

## Capabilities

### New Capabilities

- `recuperacion-de-tareas`: resolver tareas en `revision` y ver los archivos que quedaron a medias.

### Modified Capabilities

- `cola-de-trabajos`: tope por tarea, revalidación al confirmar y modo sombra.

`alertas-operativas` y `metricas-operativas` llegan con el PR 44. Sus cambios se escriben después de esa unión.

## Impact

- **Código:** `apps/worker/inmorural_worker/recuperacion/` y `cola/`.
- **Base:** una migración que solo agrega: la columna y permisos de lectura del trabajador sobre `comando` y `membresia`. El PR 42 ya usa la `0016`; acá va la siguiente.
- **Fuera de la zona, a avisar:** la migración, `infra/alertas/`, `infra/telemetria/` y las pruebas de la cola.
- **Equipo:** frena a C-21, C-24a, C-22b y C-22c.
- **Riesgo principal:** cambiar cómo se confirma puede perder o repetir trabajo. Por eso cada protección se prueba también quitándola.
