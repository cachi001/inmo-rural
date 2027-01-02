# Preparación para producción

**2 de enero de 2027.** Mantener los ensayos con datos ficticios. Los controles del repositorio prueban versiones identificables. El entorno activo, los respaldos externos, la recuperación con personas y la aceptación por agencia requieren evidencia propia.

[Planilla editable con 30 tareas](Seguimiento-P01-P30.csv) · [Resultados por rama](versiones.md) · [Guía de soporte](soporte.md)

Los códigos P01–P30 conservan el orden del plan. Las prioridades, los responsables sugeridos y las horas son del plan inicial. El avance proviene de los registros P01–P08, P09–P20 y T24, contrastados con GitHub. No se verificaron asignaciones en ClickUp ni se recalculó el calendario.

**Revisión del 2 de enero.** Los PR 69, 70 y 71 pasaron ocho controles cada uno. La aceptación del catálogo se registra por separado. P20 sigue bloqueada hasta revisar la versión que se proponga instalar. Ver [orden de integración](versiones.md#orden-de-integración).

## Versión, entorno y circuitos comerciales

| ID y tarea | Situación | Prueba o decisión siguiente |
| --- | --- | --- |
| P01 Fijar la versión y quién decide la salida | Parcial | Inventariar las siete imágenes activas y confirmar responsable y suplente de salida. |
| P02 Separar el ensayo del servicio público | Parcial | Demostrar la equivalencia y el aislamiento de una réplica con los siete servicios. |
| P03 Resolver decisiones y permisos previos | Pendiente externo | Resolver costos, capacidad, derechos de uso y decisiones pendientes. |
| P04 Acordar la respuesta móvil y sus estados | Aprobada | Conservar los nueve estados aprobados al volver a probar en móvil. |
| P05 Preparar dos agencias y casos repetibles | Verificada en laboratorio | Repetir la matriz de agencias y roles en la versión integrada. |
| P06 Impedir que se comparta una oferta ya reservada | Corregida en PR 69 | Reservar la oferta entre dos intentos. El segundo intento debe bloquear el texto anterior. |
| P07 Evitar copiar la respuesta de otra propiedad | Corregida en PR 69 | Cambiar la selección durante la copia y comprobar que se mantiene la respuesta correcta. |
| P08 Unificar las superficies de ficha y mensaje | Corregida en PR 69 | Comparar hectáreas, metros cuadrados, precio unitario y total en la ficha y en el mensaje. |

## Fotos, disponibilidad y acceso

| ID y tarea | Situación | Prueba o decisión siguiente |
| --- | --- | --- |
| P09 Comprobar derechos de imágenes y ubicación | Parcial | Verificar los derechos de los recortes, los créditos de portada y mapas y la precisión autorizada para cada oferta. |
| P10 Probar el ciclo completo de una foto | Parcial | Completar en réplica el circuito de carga, autorización, baja y QR. |
| P11 Guardar copias de la base y las fotos fuera del servidor | Parcial | Probar un destino externo real, la retención y la custodia de claves. |
| P12 Preparar una actualización reversible | Parcial | Medir avance y vuelta con tráfico representativo, sin perder escrituras ni rutas. |
| P13 Exigir el segundo factor en los perfiles críticos | Parcial | Probar activación y recuperación de segundo factor para administrador y encargado. |
| P14 Verificar aislamiento y funciones postergadas | Verificada en local | Repetir AC1 y el aislamiento entre agencias después de la integración. |

## Operación y versión candidata

| ID y tarea | Situación | Prueba o decisión siguiente |
| --- | --- | --- |
| P15 Controlar qué versión se puede publicar | Parcial | Verificar las reglas del repositorio, los controles de la nueva versión y la autorización de salida. |
| P16 Hacer llegar las alertas a la guardia | Parcial | Demostrar recepción y escalamiento con acuse de titular y suplente. |
| P17 Restaurar sin reabrir datos desactualizados | Parcial | Recuperar externamente y conciliar bajas y pedidos inciertos antes de reabrir. |
| P18 Cerrar los riesgos del procesamiento de fotos | Parcial | Confirmar el modo de procesamiento real y repetir una interrupción sin duplicar la foto. |
| P19 Actualizar las guías de uso y soporte | Parcial | Hacer que otra persona siga la guía y confirmar guardia, horarios y responsables. |
| P20 Congelar una versión candidata reproducible | Bloqueada | Obtener la revisión del PR 70, actualizar y validar el PR 69 después de integrar el contrato y revisar el PR 71 por separado. |

## Aceptación antes del piloto

| ID y tarea | Situación | Prueba o decisión siguiente |
| --- | --- | --- |
| P21 Medir carga y saturación de las dos agencias | Pendiente | Medir el escenario de 20 usuarios y cola saturada en réplica equivalente. |
| P22 Probar desde dos teléfonos reales | Pendiente | Medir las tareas en Android y iPhone físicos, incluida la lectura de QR y la copia. |
| P23 Cronometrar una recuperación con personas | Pendiente | Cronometrar con responsables la antigüedad de los datos, el paso a manual y la recuperación. |
| P24 Ensayar fallas parciales y regreso de versión | Parcial | Simular fallas parciales, bajas externas y escrituras en curso. Verificar el regreso. |
| P25 Autorizar el piloto sin información real | Aplazado | Documentar la decisión del piloto con datos ficticios después de P21–P24. |

## Transición y apertura por agencia

| ID y tarea | Situación | Prueba o decisión siguiente |
| --- | --- | --- |
| P26 Comparar la planilla y la aplicación | Posterior | Comparar al menos 12 pares en 10 días hábiles distintos sin mezclar el ensayo de usabilidad. |
| P27 Decidir si se permite la primera agencia real | Posterior | Obtener el acta para una agencia real con alcance, responsable y criterio de parada. |
| P28 Habilitar solo la primera inmobiliaria | Posterior | Observar la primera agencia durante al menos 72 h y registrar incidentes. |
| P29 Incorporar la segunda agencia con control cruzado | Posterior | Tras confirmar estabilidad, observar otras 72 h y probar el aislamiento en ambos sentidos. |
| P30 Entregar la operación y decidir si se amplía | Posterior | Revisar costos, capacidad, guardia y fecha de la próxima recuperación antes de ampliar. |

## Condiciones de parada

Si una agencia ve datos de otra, se difunde una ubicación privada, reaparece una baja o no se puede determinar el resultado de una operación, interrumpir la actividad afectada, conservar la referencia técnica y avisar a quien decide la salida. Conciliar la operación antes de reintentar. El tiempo de recuperación aislado no autoriza la reapertura.

[Volver al índice](../README.md)
