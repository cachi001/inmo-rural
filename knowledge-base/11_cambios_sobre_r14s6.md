# Cambios aprobados sobre R14-S6

Aprobados por el usuario el 26 de diciembre de 2026. **Donde difieran de `Definitiva`, mandan estos.** Horas sin estimar.

| ID | Cambio | Alcance | Estado |
|---|---|---|---|
| M1 | Recorrido mínimo temprano: cargar, aprobar, copiar | Reordenar el backlog respetando dependencias | Aprobado |
| M2 | En R01 medir el método actual y la señal; mostrar maquetas | R01 y diseño | Aprobado |
| M3 | Señal débil: solo medir y decidir después | R01 | Aprobado |
| M4 | Compartir texto y enlace a WhatsApp u otra app, sin destinatario | RN24, D05-06, E04_06 y P08 | Aprobado |
| M5 | Decidir qué se reutiliza de la aplicación actual | Antes del roadmap | Decidido: construir de nuevo ([15](15_desarrollo_y_pruebas.md)) |
| M6 | RN08 como función en Python; ZEN fuera solo del piloto | Ver abajo | Aprobado |
| M7 | Probar ZEN con su librería de Python | Al reincorporar ZEN | Pospuesto |
| M8 | Seguridad P0 | S01, S03, S04, S06, S09 | Aprobado |
| M9 | Observabilidad propuesta | B85, B92 y envío de logs | Aprobado |
| M10 | Difundir campos, lotes y casas; departamento y local quedan en registro privado. Hasta el 28 de diciembre eran solo campos y lotes | RN09 y visión | Revisado y aprobado el 28 de diciembre de 2026 |
| M11 | La plataforma registra cada inmobiliaria con su primer usuario; los usuarios entran con una contraseña temporal que cambian en el primer ingreso, sin invitación por correo | Alta y equipo (C-14); reemplaza el envío de invitación de [07](07_flujos_principales.md) | Aprobado el 27 de diciembre de 2026 |
| M12 | La inmobiliaria envía una solicitud de alta sin elegir contraseña; la plataforma la aprueba o la rechaza con motivo. Al aprobar se genera la contraseña temporal. Estados: pendiente, habilitada, suspendida y rechazada | Alta (C-14); necesita migración: hoy la base solo admite activa y suspendida. La plataforma también puede registrarla a mano (M11) | Aprobado el 27 de diciembre de 2026 |
| M13 | Perfiles de agencia dueño, vendedor y colaborador (asistente); reemplazan responsable, operador y soporte | [03](03_actores_y_roles.md), migración 0004 | Aprobado el 28 de diciembre de 2026 |
| M14 | La cuenta de administración se crea sola al arrancar | [infra](../infra/README.md) | Aprobado el 28 de diciembre de 2026 |
| M15 | Es un software para usar con inmobiliarias y datos reales: no depende de una autorización externa de piloto. Reemplaza lo que `Definitiva` diga sobre ensayo, autorización y aprobaciones de terceros | Todo el proyecto | Aprobado el 28 de diciembre de 2026 |
| M16 | El perfil que administra la inmobiliaria se llama encargado, no dueño (corrige el nombre de M13) | [03](03_actores_y_roles.md), migración 0005 | Aprobado el 28 de diciembre de 2026 |
| M19 | La edición suma uso actual, acceso, agua y mejoras, y cada oferta listada trae un resumen (tipo, nombre, zona, medida y precio), para mostrar las maquetas | Contrato de la API, migración 0006 | Aprobado el 28 de diciembre de 2026 |

## M6 en detalle

La función recibe `tipo`, `medidaApta` y `fraccionConfirmada`, y devuelve `decision` y `faltantes` como hoy: [esquemas y 18 casos](../Definitiva/laboratorio-zen/vigente-S6/). Si falla o devuelve algo incoherente, la acción dependiente responde 503.

Los laboratorios se conservan. Falta revisar, tarea por tarea, qué se posterga y qué igual hace falta:

| Afectado | A revisar |
|---|---|
| B75, B76, B77, B78 | Empaquetado, versiones por agencia, modelado y reversión |
| B81, B82 | Revalidación ante cambios de versión y modo sombra |
| PR20, PR30, PR32, PR33 | Pruebas que dependen del motor |
| D12 | Qué se acepta si no hay lotes de reglas |
