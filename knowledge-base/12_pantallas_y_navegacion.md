# Pantallas y navegación

Derivada de los recorridos de [03 Módulos](../Definitiva/03-Modulos.md). Las pantallas definitivas son las [maquetas de C-04](../openspec/changes/archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html); el mapa de navegación está en el [sistema de diseño](../design-system/README.md).

| Pantalla | Quién | Operaciones | Sprint S6 |
|---|---|---|---|
| Ingreso y elección de agencia | R, O, C | E01_01 | R04 |
| Pedir el alta | V | E01_14 | R04 |
| Elegir la contraseña propia | U | E01_20 | R04 |
| Equipo | R | E01_11–E01_13, E01_18, E01_19 | R04 |
| Datos de la inmobiliaria | R | E01_04, E01_05 | R04 |
| Inmobiliarias: solicitudes, alta y estado | P | E01_02–E01_04, E01_15–E01_17, E01_21 | R04 |
| Cartera: inmuebles y ofertas | R, O, C | E02_01–E02_06 | R04 |
| Editor de borrador | R, O, C | E02_08, E02_09 | R05 |
| Ubicación y contorno | R, O, C | E03_01–E03_03 | R05 |
| Fotos | R, O, C | E07_01–E07_05 | R07 |
| Revisión y publicación | R aprueba | E02_10–E02_14 | R08 |
| Reserva, cierre y reoferta | R, O | E05_01–E05_08 | R08 |
| Catálogo, ficha y QR | V | E04_01–E04_03 | R09 |
| Respuesta: copiar o compartir | R, O | E04_04–E04_06 | R10 |

**Entrada propuesta para R y O en el teléfono:** la cartera, con buscador por referencia, porque la tarea central es responder.

Los sprints son los de R14-S6; el recorrido mínimo temprano (M1) los va a reordenar en el roadmap.

## Dispositivos y accesibilidad

- Se diseña y prueba primero en teléfono: Chrome en Android y Safari en iOS, en sus dos últimas versiones mayores.
- En escritorio: Chrome, Edge, Firefox y Safari actuales.
- Objetivo de accesibilidad: WCAG 2.2, nivel AA.

## Buscadores

El catálogo del piloto **no se indexa** (`noindex`). Se vuelve a decidir antes de producción.
