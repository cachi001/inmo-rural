# C-13: tiempo y consumo

Sesión `e6198856-4d66-4973-aa70-7f162bcf42a5`. Fuente: transcripción local de Claude Code (`timestamp` y `message.usage`, sin repetir `message.id`), incluidos los subagentes. Horas en UTC, 2026-12-29.

| Fase | Modelo | Inicio | Fin | Tiempo | Pedidos | Entrada | Salida | Lectura de caché | Escritura de caché |
|---|---|---|---|---|---|---|---|---|---|
| Propuesta | `claude-opus-5-6` | 18:24:20 | 18:27:38 | 3 min 18 s | 8 | 18 | 28.974 | 1.933.632 | 313.536 |
| Maqueta y correcciones | `claude-opus-5-6` | 18:28:31 | 18:33:42 | 5 min 11 s | 14 | 32 | 28.834 | 3.503.013 | 253.341 |
| Implementación | `claude-opus-5-6` | 18:35:06 | 18:59:37 | 24 min 31 s | 33 | 66 | 95.342 | 8.125.736 | 598.317 |
| Verificación y unión con C-15, C-16 y C-17 | `claude-opus-5-6` | 19:00:09 | 20:46:54 | 106 min 45 s | 100 | 236 | 87.276 | 26.647.892 | 662.418 |
| **Total hasta acá** | | | | **139 min 45 s** | **155** | **352** | **240.426** | **40.210.273** | **1.827.612** |

La implementación incluye sus pruebas; la verificación empieza con el primer recorrido en el navegador. El tiempo va de la primera a la última respuesta de cada fase, con las esperas de los controles. No incluye el commit, el PR ni la revisión. Cada fila llega hasta antes de anotarla en este archivo.

Aparte de la tabla, las consultas al modelo revisor (2) usaron 521.112 tokens de entrada, 14.431 de salida, 0 de lectura de caché y 0 de escritura de caché.
