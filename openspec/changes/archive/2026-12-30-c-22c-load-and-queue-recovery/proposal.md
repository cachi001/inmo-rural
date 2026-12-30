# C-22c: una inmobiliaria saturada no frena a otra

## Why

La ficha pide ensayar la cola saturada y su recuperación. Al leer el código apareció que hoy **no cumple su resultado**: las fotos de todas las inmobiliarias se procesan por antigüedad y de a una. Si A acumula 300, las de B esperan a que terminen todas. C-05 dejó ese reparto para C-18, y C-18c lo hizo solo para los pedidos a la API.

## What Changes

- **Turnos en la cola.** El trabajador alterna entre las inmobiliarias con tareas listas. Dentro de cada una sigue la más antigua primero.
- **Pruebas que faltan**, con PostgreSQL y el almacén reales y dos inmobiliarias: el almacén guarda pero su respuesta se pierde, y una foto se revoca mientras un intento vencido termina de escribirla.
- **Un ensayo de carga que se corre a mano**, con la API, el trabajador, la base y el almacén reales. Mide la saturación de A, el trabajador congelado, la recuperación de la cola y la respuesta incierta.
- **La ficha de carga D02 con números concretos**, que aprueba `m7` antes de medir. Están en [design.md](design.md#ficha-de-carga-d02).

## Capabilities

### New Capabilities

- `ensayo-de-carga`: medir con límites aprobados que una inmobiliaria saturada no frena a otra y que la cola se recupera.

### Modified Capabilities

- `cola-de-trabajos`: suma los turnos entre inmobiliarias.
- `fotos-privadas`: suma qué pasa cuando la respuesta del almacén se pierde.

## Impact

- **Fuera de la zona de la ficha (`pruebas/carga/`), a aprobar:**
  - Base: una migración que agrega una función de búsqueda. No cambia tablas ni datos. Lleva el primer número libre al programar; quedó la `0023`, porque C-24a usó la `0022`.
  - Trabajador: `apps/worker/inmorural_worker/cola/` y `__main__.py`.
- **Pruebas y ensayo:** en `apps/api/pruebas/carga/` y no en la raíz, porque los controles de estilo, tipos y pruebas solo alcanzan `apps/` y `packages/`.
- **Documentos:** `infra/README.md`, `infra/alertas/ficha-carga-D02.csv` y la fila D02 de `CHANGES.md`.
- API, contrato y web: sin cambios. No suma servicios ni dependencias.
- **Fuera de alcance:** la carga con fallas parciales (C-23), los números de los cupos, NGINX y los umbrales de las alertas (C-22b), y el servidor definitivo.
