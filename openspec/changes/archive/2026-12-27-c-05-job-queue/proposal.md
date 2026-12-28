# Proposal

## Why

Preparar la copia de una foto tarda y puede fallar. No conviene hacerlo mientras la persona espera, pero tampoco puede perderse ni hacerse dos veces. C-05 agrega una cola en PostgreSQL y el trabajador que la atiende. C-11 la usa para las fotos y C-08 y C-20 dependen de ella. Cubre B87.

## What Changes

- La tabla `trabajo`, igual a la del modelo aprobado, separada por agencia.
- Una función para que la API agregue una tarea **en la misma transacción** que el cambio de negocio: se guardan los dos o ninguno.
- El trabajador toma una tarea por un tiempo limitado. Si se cae, otro la retoma, y el primero ya no puede confirmar.
- Reintentos con espera creciente y un máximo. Al agotarlos, la tarea queda en `revision` a la vista, sin informar éxito.
- Una agencia suspendida no procesa tareas.

**Fuera de alcance:** preparar fotos (C-11), recuperar tareas en `revision` desde la aplicación (C-20), medir la cola y avisar (C-22), y cualquier tarea de CRM, portales o mensajes.

## Capabilities

### New Capabilities

- `cola-de-trabajos`: guardar, tomar y confirmar una tarea una sola vez.
- `reintentos-acotados`: qué pasa cuando una tarea falla, se vence o se agota.

### Modified Capabilities

Ninguna en `openspec/specs/`: las de C-01 a C-03 todavía no se archivaron.

## Impact

- **Código:** `apps/api/inmorural_api/trabajos/` y `apps/worker/inmorural_worker/cola/`, zona de la ficha. También una migración nueva y los permisos del trabajador.
- **Pruebas:** la integral simula una versión nueva con una migración `0002`. Al existir una `0002` real, hay que correr esa numeración.
- **API:** el contrato no cambia. La cola es interna.
- **Dependencias:** ninguna nueva.
- **Equipo:** frena a C-08, C-11 y C-20.
- **Rama:** parte de C-03 en `6ff5078`, todavía sin unir. C-05 no se une antes que C-03.
- **Pendiente:** el responsable técnico tiene que aprobar la única función que mira varias agencias (decisión 2 de `design.md`). D02 y D08 pueden cambiar los tiempos.
