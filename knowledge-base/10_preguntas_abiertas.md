# Preguntas abiertas

## Cómo leer la lista de pendientes

Separar decisiones del equipo, evidencia operativa y antecedentes históricos. Para autorizar una apertura hace falta identificar la versión, el responsable de detenerla y el resultado de la recuperación y del control de accesos en el entorno que se va a utilizar.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

## Contradicciones con R14-S6

| ID | R14-S6 dice | Se decidió | Cuál manda |
|---|---|---|---|
| IN-01 | RN24 y D05-06: no abrir canales | M4: compartir desde el teléfono | El cambio |
| IN-02 | RN08 en ZEN en API y trabajador | Función en Python en el piloto | El cambio |
| IN-03 | 1.514 h | Se agregan mejoras sin estimar | Pendiente de reestimar |

## Preguntas

| Prioridad | Pregunta | Bloquea | Quién decide |
|---|---|---|---|
| Alta | Confirmar los puntos aún abiertos de D01 con el [registro de decisiones](09_decisiones_y_supuestos.md). D02 y D03 constan aprobadas | Alcance | Equipo |
| Alta | ¿Qué plan y recursos tiene la instalación documentada en Hostinger? | Despliegue, respaldos y costo | Equipo |
| Alta | ¿Qué disponibilidad y suplencias tienen los siete perfiles registrados? | Roadmap y equipo | Equipo |
| Media | ¿Qué hacer con señal débil, según la medición? | Diseño de la respuesta | Equipo |
| Media | Revisar D06, D10 y D17 frente a las actas. Comprobar D08 en destino | Sprints posteriores | Según [decisiones](../Definitiva/09-Decisiones-pendientes.md) |
| Media | Revalidar el aislamiento de plataforma y trabajador en la versión de salida | B12 | Responsable técnico |
| Media | ¿Qué condiciones rigen para el mapa, el relieve y las imágenes? Validar los créditos del catálogo y los permisos por oferta. | Difusión pública | Equipo |
| Media | Ley 25.326 y retención de datos | Datos reales | Profesional |
| Alta | ¿Quién verifica una restauración y el acuse de las alertas con una segunda persona? | Recuperación y guardia | Operación |
| Alta | ¿Quién confirma el segundo factor para perfiles críticos y el procedimiento de recuperación? | Acceso a datos reales | Equipo y responsable de acceso |
| Alta | ¿Qué versión se probará con los cambios de catálogo y de carga? | Integración | Responsable de versión |
| Alta | ¿Se autoriza pasar las comprobaciones del trabajador a modo activo tras probar revocaciones y reintentos? | Fotos y tareas pendientes | Operación |
| Alta | ¿Quién integra la guardia, cubre suplencias y decide detener o reabrir el servicio? | Salida | Equipo |

Para registrar los resultados, seguí el [plan P01 a P30](../docs/actualizacion/produccion.md) y la [guía de soporte](../docs/actualizacion/soporte.md). Las decisiones D02 y D03 constan aprobadas. El cuadro original sirve para rastrear las preguntas que se reformularon.

<details>
<summary>Preguntas del plan inicial, conservadas como antecedente</summary>

| Prioridad | Pregunta | Bloquea | Quién decide |
|---|---|---|---|
| Alta | D01 a D03: [decisiones pendientes](../Definitiva/09-Decisiones-pendientes.md). D04 y D05 ya están aprobadas ([M17, M18 y M20](11_cambios_sobre_r14s6.md)) | R01–R04 | Equipo |
| Alta | ¿Qué proveedor de VPS? | Despliegue, respaldos y costo | Equipo |
| Alta | ¿Cuántas personas desarrollan? | Roadmap y equipo | Equipo |
| Media | ¿Qué hacer con señal débil, según la medición? | Diseño de la respuesta | Equipo |
| Media | D06, D08, D10 y D17 | Sprints posteriores | Según [decisiones](../Definitiva/09-Decisiones-pendientes.md) |
| Media | Políticas de seguridad por fila para plataforma y trabajador | B12 | Responsable técnico |
| Media | Condiciones comerciales del mapa del IGN | Producción | Equipo |
| Media | Ley 25.326 y retención de datos | Datos reales | Profesional |
| Baja | Agente de envío de logs y herramienta de respaldo | M9 e infraestructura | Equipo |

</details>

## Riesgos

| Riesgo | Efecto | Mitigación |
|---|---|---|
| Decisiones sin ratificar | Se construye sobre hipótesis | Confirmar los puntos pendientes de D01 y registrar cualquier cambio en las actas |
| Mejoras sin horas estimadas | El plan de 1.514 h queda corto | Reestimar en el roadmap |
| Primera prueba con usuarios tardía | Se descubre tarde que no sirve | M1 y M2 |
| Señal débil en el campo | No se puede responder | Medir en R01 (M3) |
| Una sola instalación | Una caída detiene todo | Respaldos externos y procedimiento manual |
| Mapa sin condiciones escritas | Cambio forzado de proveedor | Proveedor configurable |
| Versiones sin probar juntas | Demora al armar | Fijarlas en el primer cambio |
