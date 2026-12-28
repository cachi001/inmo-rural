# Preguntas abiertas

## Contradicciones con R14-S6

| ID | R14-S6 dice | Se decidió | Cuál manda |
|---|---|---|---|
| IN-01 | RN24 y D05-06: no abrir canales | M4: compartir desde el teléfono | El cambio, sujeto a Romero; sin su acuerdo no se habilita |
| IN-02 | RN08 en ZEN en API y trabajador | Función en Python en el piloto | El cambio |
| IN-03 | 1.514 h | Se agregan mejoras sin estimar | Pendiente de reestimar |

## Preguntas

| Prioridad | Pregunta | Bloquea | Quién decide |
|---|---|---|---|
| Alta | D01 a D04: [decisiones pendientes](../Definitiva/09-Decisiones-pendientes.md) | R01–R04 | Romero y InmoRural |
| Alta | ¿Segundo factor obligatorio para P y R con datos reales? **TBD**: depende de pagar el plan de Clerk | Datos reales | Equipo |
| Alta | ¿Qué proveedor de VPS? | Despliegue, respaldos y costo | Equipo |
| Alta | ¿Cuántas personas desarrollan? | Roadmap y equipo | Equipo |
| Media | ¿Romero acepta compartir desde el teléfono? | M4 | Romero |
| Media | ¿Qué hacer con señal débil, según la medición? | Diseño de la respuesta | Equipo y Romero |
| Media | D05 a D08, D10, D12 y D17 | Sprints posteriores | Según [decisiones](../Definitiva/09-Decisiones-pendientes.md) |
| Media | Políticas de seguridad por fila para plataforma y trabajador | B12 | Responsable técnico |
| Media | Condiciones comerciales del mapa del IGN | Producción | Equipo |
| Media | Ley 25.326 y retención de datos | Datos reales | Profesional |
| Baja | Agente de envío de logs y herramienta de respaldo | M9 e infraestructura | Equipo |

## Riesgos

| Riesgo | Efecto | Mitigación |
|---|---|---|
| Once decisiones sin ratificar | Se construye sobre hipótesis | Cerrar D01–D04 antes de lo que dependa de ellas |
| Mejoras sin horas estimadas | El plan de 1.514 h queda corto | Reestimar en el roadmap |
| Primera prueba con Romero tardía | Se descubre tarde que no sirve | M1 y M2 |
| Señal débil en el campo | No se puede responder | Medir en R01 (M3) |
| Una sola instalación | Una caída detiene todo | Respaldos externos y procedimiento manual |
| Mapa sin condiciones escritas | Cambio forzado de proveedor | Proveedor configurable |
| Versiones sin probar juntas | Demora al armar | Fijarlas en el primer cambio |

