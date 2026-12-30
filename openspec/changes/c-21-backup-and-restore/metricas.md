# C-21: tiempo y consumo

Sesión `0ea94daa-2566-4873-b4e9-27a059fe8010`. Fuente: transcripción local de Claude Code (`timestamp` y `message.usage`, sin repetir `message.id`). Sin subagentes. Horas en UTC, 2026-12-30 (29 en hora local).

| Fase | Modelo | Inicio | Fin | Pedidos | Entrada | Salida | Lectura de caché | Escritura de caché |
|---|---|---|---|---|---|---|---|---|
| Actualizar el repositorio (previo) | claude-sonnet-5-6 | 00:35:51 | 00:36:04 | 2 | 4 | 1.216 | 136.048 | 35.724 |
| Propuesta | claude-sonnet-5-6 | 00:36:34 | 00:43:25 | 17 | 42 | 12.102 | 2.036.235 | 77.960 |
| Implementación y verificación | claude-sonnet-5-6 | 00:43:30 | 01:32:04 | 52 | 122 | 71.992 | 13.063.214 | 121.309 |
| Revisión del PR 50 (`m7`) | claude-opus-5-6 | 02:54:41 | 03:03:22 | 8 | 18 | 19.012 | 1.591.252 | 230.052 |
| Corrección de la revisión (`m7`) | claude-opus-5-6 | 03:13:38 | 03:31:29 | 8 | 20 | 13.315 | 2.213.036 | 25.978 |
| **Total** | | | | **87** | **206** | **117.637** | **19.039.785** | **491.023** |

El tiempo incluye las esperas de Docker: el ensayo (unos 11 minutos por corrida, repetido por fallas propias) y la integral. La cifra llega hasta antes de escribir este archivo: no incluye el cierre, el commit ni el PR.

La revisión y su corrección las hizo `m7` en otra sesión, `e6198856-4d66-4973-aa70-7f162bcf42a5`, con la misma fuente. Es una sesión larga: su lectura de caché incluye la conversación previa. Llega hasta antes de anotarla.
