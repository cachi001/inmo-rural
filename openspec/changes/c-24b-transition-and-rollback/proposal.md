# Proposal

> Escrita el 2026-12-30 con `develop` en `a211f9c`, después de unir C-24a. Aprobada por `m4` ese día. D07 se usa como está propuesta en el PR 52.

## Why

La guía y las planillas de C-24a dicen cómo bajar avisos, pasar a la planilla y volver, pero nadie las siguió de punta a punta. Antes de la versión candidata hay que ensayarlo y guardar la evidencia que pide AC3: once referencias, dos canales, y una vuelta que no reactive ofertas.

## What Changes

- **Inventario de ensayo:** once referencias inventadas de una inmobiliaria, cada una con fuente, precio, permiso, estado y responsable, y en qué canal está anunciada.
- **Ensayo manual:** una persona sigue la guía y repite alta, cambio y baja en dos canales simulados, pasa a la planilla con el sistema apagado y vuelve. Se anota la hora de cada paso.
- **Acta:** resultado y constancia de cada baja, tiempos, y lo que la guía no dejó claro.
- **Guía y planillas:** se corrige lo que el ensayo muestre.
- **Prueba automática de la vuelta:** al cargar las bajas anotadas, ninguna queda ofrecida y la que no tiene constancia sigue pendiente.

Fuera de alcance: conectarse a portales, importar la planilla, controlar cambios de precio en los canales, restaurar copias (C-21 y C-23), volver a una versión anterior del programa y usar datos reales.

## Capabilities

### New Capabilities

- `transicion-manual`: paso a la planilla, vuelta al sistema y su evidencia.

### Modified Capabilities

Ninguna.

## Impact

- **Documentación:** `docs/operacion/`.
- **Ensayo:** `pruebas/transicion/` (inventario, pasos y acta).
- **Fuera de la zona:** una prueba en `apps/api/pruebas/db/`, porque ahí están la base real y los controles que ya corren.
- **Sin cambios** de base, API ni pantallas.
- **Gobernanza MEDIO.** **Bloqueo de cierre:** D07 sin acordar ([PR 52](https://github.com/cachi001/inmo-rural/pull/52)).
