# Cambios aprobados sobre R14-S6

Aprobados por el usuario el 26 de diciembre de 2026. **Donde difieran de `Definitiva`, mandan estos.** Horas sin estimar. No autorizan el piloto.

| ID | Cambio | Alcance | Estado |
|---|---|---|---|
| M1 | Recorrido mínimo temprano: cargar, aprobar, copiar | Reordenar el backlog respetando dependencias | Aprobado |
| M2 | En R01 medir el método actual y la señal; mostrar maquetas a Romero | R01 y diseño | Aprobado |
| M3 | Señal débil: solo medir y decidir después | R01 | Aprobado |
| M4 | Compartir texto y enlace a WhatsApp u otra app, sin destinatario | RN24, D05-06, E04_06 y P08 | Aprobado; falta Romero |
| M5 | Decidir qué se reutiliza de la aplicación actual | Antes del roadmap | Decidido: construir de nuevo ([15](15_desarrollo_y_pruebas.md)) |
| M6 | RN08 como función en Python; ZEN fuera solo del piloto | Ver abajo | Aprobado |
| M7 | Probar ZEN con su librería de Python | Al reincorporar ZEN | Pospuesto |
| M8 | Seguridad P0 | S01, S03, S04, S06, S09 | Aprobado |
| M9 | Observabilidad propuesta | B85, B92 y envío de logs | Aprobado |

## M6 en detalle

La función recibe `tipo`, `medidaApta` y `fraccionConfirmada`, y devuelve `decision` y `faltantes` como hoy: [esquemas y 18 casos](../Definitiva/laboratorio-zen/vigente-S6/). Si falla o devuelve algo incoherente, la acción dependiente responde 503.

Los laboratorios se conservan. Falta revisar, tarea por tarea, qué se posterga y qué igual hace falta:

| Afectado | A revisar |
|---|---|
| B75, B76, B77, B78 | Empaquetado, versiones por agencia, modelado y reversión |
| B81, B82 | Revalidación ante cambios de versión y modo sombra |
| PR20, PR30, PR32, PR33 | Pruebas que dependen del motor |
| D12 | Qué se acepta si no hay lotes de reglas |
