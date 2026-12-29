# C-12: tiempo y consumo

Sesión `e6198856-4d66-4973-aa70-7f162bcf42a5`. Fuente: transcripción local de Claude Code (`timestamp` y `message.usage`, sin repetir `message.id`), incluidos los subagentes. Horas en UTC, 2026-12-28.

| Fase | Modelo | Inicio | Fin | Tiempo | Pedidos | Entrada | Salida | Lectura de caché | Escritura de caché |
|---|---|---|---|---|---|---|---|---|---|
| Propuesta | `claude-sonnet-5-6` | 22:37:08 | 22:39:09 | 2 min 1 s | 11 | 26 | 15.808 | 3.366.483 | 64.409 |
| Maqueta | `claude-opus-5-6` | 22:50:17 | 22:54:31 | 4 min 14 s | 13 | 26 | 26.221 | 2.572.932 | 552.885 |
| Maqueta: colores | `claude-opus-5-6` | 23:07:37 | 23:08:22 | 44 s | 3 | 8 | 3.915 | 834.832 | 9.230 |
| Implementación | `claude-opus-5-6` | 23:08:58 | 23:31:52 | 22 min 53 s | 33 | 68 | 99.934 | 8.454.292 | 618.691 |
| Verificación | `claude-opus-5-6` | 23:32:00 | 23:55:21 | 23 min 21 s | 28 | 64 | 32.871 | 7.331.686 | 285.897 |
| Revisión del PR 29 | `claude-opus-5-6` | 00:17:36 (29/12) | 00:21:33 | 3 min 57 s | 16 | 42 | 19.937 | 4.028.159 | 264.330 |
| Correcciones y verificación | `claude-opus-5-6` | 00:39:19 (29/12) | 00:57:09 | 17 min 49 s | 18 | 44 | 21.902 | 5.743.155 | 50.680 |
| **Total** | | | | **1 h 14 min 59 s** | **122** | **278** | **220.588** | **32.331.539** | **1.846.122** |

La verificación incluye unos 12 minutos de espera de la última `integral.sh`, y las correcciones, otros 13 en paralelo con el resto del trabajo. El corte entre implementación y verificación se fijó a las 23:32:00, cuando empezó la comparación con la maqueta.

Cada fila llega hasta antes de anotarla en este archivo: no incluye esa escritura ni la respuesta final. Entre la propuesta y la maqueta quedaron afuera el aviso al celular y el túnel para leer la propuesta. No incluye la revisión de C-08 ni las consultas anteriores a la ficha. La lectura de caché es alta porque la sesión arrastraba el historial de esas tareas.

Aparte de la tabla, las consultas al modelo revisor en estas fases (1) usaron 246.732 tokens de entrada, 6.336 de salida, 0 de lectura de caché y 0 de escritura de caché.
