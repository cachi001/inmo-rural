# Plan del piloto de 14 sprints · versión revisada · S1

**R14 · S1 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](Supuestos.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Casos de RN08](Publicacion.md)

[Índice](LEEME.md) · [Informe de auditoría](Auditoria.md) · [Calendario](trazabilidad/Calendario-14.csv) · [Backlog detallado](trazabilidad/Backlog-14.csv) · [Decisiones](trazabilidad/Decisiones.csv) · [Registro de pruebas](trazabilidad/Aceptacion-37.csv)

## Qué cubre

La propuesta conserva los 66 identificadores de R3 que integran el piloto acelerado. Hay 67 líneas porque B60 se divide entre B60a y B60b, con 10 y 12 h respectivamente. Los 16 trabajos postergados de la base suman 354 h y USD 10.745 de equipo. Tres de video, doce de distribución y cuatro opciones técnicas ya estaban fuera del presupuesto hasta Romero.

| Sprint | Semanas | Objetivo | Secuencia de trabajo | Decisiones | Dev / QA / Producto | Horas | USD total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | 1–2 | Cartera, precio y acceso | B01, B02, B03, B04, B05, B08 | D01, D02 | 70 / 22 / 20 | 112 | 3.390,00 |
| R02 | 3–4 | Cerrar críticos y preparar base | B06, B07, B09, B10, B12 | D02 | 66 / 22 / 13 | 101 | 3.132,23 |
| R03 | 5–6 | API, roles, CI/CD y trazas | B11, B13, B83, B84, B85 | D02, D03, D06 | 76 / 26 / 18 | 120 | 3.687,23 |
| R04 | 7–8 | Clerk, aislamiento y alta | B14, B15, B16, B17, B18 | D03, D04 | 76 / 25 / 16 | 117 | 3.617,23 |
| R05 | 9–10 | Precio, edición, mapa y lotes | B20, B21, B22, B23, B24, B25 | D04 | 80 / 27 / 19 | 126 | 3.872,23 |
| R06 | 11–12 | ZEN y cola transaccional | B75, B76, B77, B78, B87 | D02, D04 | 74 / 25 / 15 | 114 | 3.522,23 |
| R07 | 13–14 | Objetos y fotos privadas | B86, B88, B26, B27 | D02, D04 | 72 / 23 / 11 | 106 | 3.312,23 |
| R08 | 15–16 | Revisión y disponibilidad | B28, B29, B30, B31, B32 | D04, D05 | 74 / 25 / 20 | 119 | 3.647,23 |
| R09 | 17–18 | Catálogo y QR por referencia | B33, B34, B35, B36, B89 | D05 | 70 / 24 / 14 | 108 | 3.337,23 |
| R10 | 19–20 | PostGIS, cupos y respuesta | B90, B91, B37, B38 | D05 | 74 / 24 / 13 | 111 | 3.452,23 |
| R11 | 21–22 | Prueba comercial y restauración | B39, B81, B82, B48, B54, B60a | D07, D08 | 70 / 24 / 16 | 110 | 3.387,23 |
| R12 | 23–24 | Fallas, alertas y recuperación | B55, B92, B93, B94 | D08 | 72 / 26 / 13 | 111 | 3.422,23 |
| R13 | 25–26 | Transición, regresión y permiso | B56, B60b, B57, B59, B61 | D07, D08, D10, D12, D17 | 72 / 25 / 19 | 116 | 3.552,23 |
| R14 | 27–28 | Prueba con Romero | B63, B64 | D10 | 20 / 11 / 12 | 43 | 1.277,23 |

**Costos de referencia.** 966 h de desarrollo a USD 35, 329 h de calidad a USD 20 y 219 h de producto a USD 25. El equipo suma USD 45.865. El entorno de ensayo se estima a USD 124 mensuales, prorrateados y redondeados por período de dos semanas desde R02. Son 13 cargos de USD 57,23 y USD 743,99 en total. La inversión hasta R14 suma USD 46.608,99. Confirmar disponibilidad de 80, 28 y 20 horas por perfil y sprint. Las cifras excluyen horas de Romero, impuestos, cambios de tarifa, contratación adicional, consumo extraordinario y salida distribuida.

Se adelanta la prueba 18 semanas frente a las semanas 45–46 de R3. La inversión inicial se reduce en USD 11.202,84. No prometer ese ahorro como definitivo. Si se recupera todo lo aplazado, el estudio previo proyecta cinco sprints y USD 13.256,15 adicionales, con 75 h nuevas para integración y pruebas. El acumulado sería USD 59.865,14 en 38 semanas, sujeto a nueva estimación.

## Criterios de salida por sprint

| Sprint | Supuestos aplicados | Comprobación de salida |
| --- | --- | --- |
| R01 | D01, D02, D06, D04, D05 | Verificar once referencias y bloquear dudas. Comprobar importes, cálculo por hectárea, cierre compatible y separación de acceso en datos de prueba. |
| R02 | D01, D02, D05, D08 | B09 comprueba los ocho críticos antes de B10. Sin autorización técnica y copia de ensayo no ejecutar cambios sensibles. |
| R03 | D02, D03, D06, D08, D12 | Acordar matriz R, O y S y uso anónimo. Dejar constancia de acceso, exclusiones, límites y reversión. Hasta entonces sólo muestra sintética interna. |
| R04 | D03, D06, D04, D05 | Probar dos agencias, Clerk, último responsable y roles. Permitir borrador manual incompleto sin difusión. |
| R05 | D01, D02, D04 | Comparar medidas equivalentes y moneda compatible. Confirmar acceso exacto sólo con permiso. Cargar cada lote por separado. |
| R06 | D02, D03, D04, D08, D12 | Ensayar RN08 por tipo y agencia con reversión y cola transaccional. La prueba técnica no equivale a la aprobación D12. |
| R07 | D02, D04, D08 | Usar originales privados y derivados revocables. Una ficha textual autorizada no necesita portada. |
| R08 | D01, D03, D04, D05, D07, D12 | Demostrar mínimos, aprobación exclusiva de R, reserva no automática, liberación con motivo y cierre compatible documentado con o sin reserva. |
| R09 | D03, D04, D05 | Comprobar visibilidad por estado, filtros y QR. Mantener referencia sin redirigir una baja ni emitir nueva impresión comercial. |
| R10 | D02, D06, D04, D05, D08, D10 | Demostrar mapa, límites y vigencia entre dos dispositivos. Copiar o cancelar sin destinatario ni canal externo. |
| R11 | D04, D05, D07, D08, D10, D12 | Probar tres ejemplos, comparar RN08 en sombra, medir restauración y preparar guía por canal. No atribuir resultados a la muestra final. |
| R12 | D02, D06, D07, D08, D12 | Recuperar datos, objetos, trabajos, permisos y reglas. Si faltan objetivos D08 ratificados o hay divergencia no aceptar B94. |
| R13 | D01, D07, D08, D10, D12, D17 | B56, B60b, B57 y B59 en orden. Verificar D08 y D12 para B59. Acordar D10 antes de las dos firmas D17. B61 confirma el permiso real. |
| R14 | D06, D05, D07, D10, D17 | Sólo tras B61. Comparar doce pares en diez días hábiles y evaluar B64 tras el corte. Si faltan pares, documentar y extender o interrumpir. |

## Secuencia crítica revisada


[Mermaid editable](diagramas/Piloto.mmd) · [Diagrama vectorial](diagramas/Piloto.svg)

```mermaid
flowchart TB
 A["R01 y R02 · Evidencia de los ocho críticos B09"] --> B["R02–R07 · Servicios, acceso, reglas y fotos"]
 B --> C["R08–R10 · Aprobar, buscar y preparar sin envío"]
 C --> D["R11 · Demostración, guía B60a y restauración"]
 D --> E["R12 · Alertas, saturación y recuperación"]
 E --> F["R13 · B56 concilia el inventario"]
 F --> G["B60b prueba la guía y el retorno"]
 G --> H["B57 repite la regresión con AC3"]
 H --> I["B59 acepta la versión con D08 y D12"]
 I --> J{"D17 firmado para esta versión y protocolo D10"}
 J -->|Pendiente| K["Mantener sólo ensayos internos"]
 J -->|Sí| L["B61 comprueba permiso y soporte"]
 L --> M["R14 · B63 compara doce casos"]
 M --> N{"Muestra completa y segura"}
 N -->|Sí| O["B64 decide continuar, ajustar o parar"]
 N -->|No| P["Documentar, corregir o ampliar la prueba"]
```


La autorización se divide en criterios y firma. Acordar la muestra D10 antes de D17. En R13 B60b deja constancia de la guía probada antes de B57. B59 verifica la versión. Sólo después se solicita D17 y B61 controla que corresponda al alcance vigente. Se mantiene el presupuesto del sprint. La asignación diaria de recursos todavía debe comprobarse.

## Ocho controles de entrada

| Hallazgo | Trabajo | Acción | Sprint |
| --- | --- | --- | --- |
| H33 | B01 | Decidir las once referencias | R01 |
| H29 | B02 | Aislar las muestras | R01 |
| H01 | B03 | Interpretar importes argentinos | R01 |
| H07 | B04 | Impedir cierres incompatibles | R01 |
| H02 | B05 | Distinguir total y precio por hectárea | R01 |
| H05 | B06 | Bloquear fichas ocultas | R02 |
| H06 | B07 | Frenar ofertas cerradas | R02 |
| H25 | B08 | Proteger el destino de llegada | R01 |

Exigir versión y evidencia en B09 antes de B10, incluso cuando ambos caen en R02. Repetir los críticos con la candidata. Una prueba negativa debe demostrar aislamiento efectivo de la ruta afectada.

## Alcance de la regresión B57

Consultar los [15 criterios de R3 revisados para el ensayo](Criterios.md) junto con las [37 pruebas](trazabilidad/Aceptacion-37.csv). A01–A10 se verifican con los límites de esa matriz. No otorgar aceptación completa a A11–A15. Conservar el acta inicial de B09 y registrar en B57 la repetición con la candidata.

## Decisiones humanas

Todos los acuerdos continúan pendientes. La tabla distingue el comportamiento esperado de las condiciones reales por confirmar.

| ID | Primera necesidad | Responsable | Supuesto S1 | Pendiente |
| --- | --- | --- | --- | --- |
| D01 | R01 | Producto y Romero | Revisar las once referencias una por una. Si faltan fuente, vigencia o permiso, mantener oculta la oferta. Confirmar importes argentinos. R u O reservan y sólo R cierra. Reofertar crea una referencia nueva. | Verificar las once fichas, en especial la de 188 ha, el evento de reserva, los responsables y el respaldo de cierre. No se supone que las fichas estén vigentes. |
| D02 | R01 | Responsable técnico | Trabajar en aislamiento con datos sintéticos y dos puntos geográficos distintos. Exigir contención y recuperación verificables, versiones compatibles, cupos, trazas y reversión probada. | Responsable técnico debe identificar recursos, aprobar cambios sensibles y adjuntar las pruebas de aislamiento y recuperación. No se presume acceso ni entorno listo. |
| D03 | R03 | Romero y Coevo | Dos agencias de ensayo con marca y canal institucional autorizados. Clerk identifica. La API requiere membresía activa por agencia. R administra y aprueba, O prepara y reserva, S sólo ayuda donde se lo asignó. | Completar canal, nombre, identificadores, matriz por persona, suplente y autorización técnica de acceso. Comprobar revocación y protección del último R. |
| D06 | R03 | Romero y Coevo | Reconstruir consultas sin datos de compradores para comparar métodos. Acceso por función. Definir custodia y retiro por conjunto. Excluir pedidos guardados, captación y recontacto. | Acordar finalidad, campos, custodio, repositorio, acceso, fecha de retiro y comprobación sobre copias. Hasta entonces sólo casos sintéticos internos. |
| D04 | R04 | Romero y producto | Campo con superficie ofrecida confirmada. Casa con cubierta, terreno separado opcional. Un lote por oferta con fracción y medida confirmadas. Precio confirmado o consulta expresa, precisión aproximada salvo permiso y ficha textual autorizada sin fotos. Sólo R aprueba cada versión. | Romero y Producto deben ratificar mínimos, etiquetas, monedas y bases, derechos, precisión y ejemplos por tipo. No inferir autorización sobre ninguna ficha individual. |
| D05 | R08 | Responsable comercial | Reserva bloqueante sin liberación automática. Sólo R libera con motivo o registra un cierre directo documentado. Mantener el QR, respetar la baja y revalidar antes de copiar o cancelar sin abrir un canal. | Validar texto por estado, hechos y respaldo de cierre directo, rol, liberación, impresión y límite de salida. Un supuesto de diseño no autoriza cierres reales. |
| D07 | R11 | Operación de Coevo | Conciliar ante diferencias, mantener la baja, asignar titular y suplente por canal y exigir constancia propia. Probar el retorno a la planilla sin reactivar retiradas. | Operaciones confirma con Romero la fuente, dos canales de ensayo, responsables, suplencias, plazos y comprobantes. Canal sin dueño o sin verificación queda pendiente. |
| D08 | R11 | Responsable del servicio | Definir pérdida tolerable, tiempo hasta volver a manual y plazo máximo de recuperación. Restaurar SQL, objetos, permisos, trabajos y RN08 juntos. Conciliar resultados inciertos sin repetir el efecto. | Faltan los tres umbrales, horario, contacto de soporte, suplente, escalamiento, mediciones y aceptación del servicio. Sin límites ratificados no se declara cumplimiento. |
| D10 | R13 | Producto y Romero | Comparar doce pares en diez días hábiles hasta la primera respuesta correcta. Alternar métodos. Meta propuesta de 30 % con fallos no crecientes, menos minutos combinados y evaluación de pago por separado. Reservar cierre posterior al corte. | Acordar casos, sustituciones, orden, criterio de error, meta, agenda y decisor económico. Los importes, las mediciones y la voluntad de pago siguen desconocidos. |
| D12 | R13 | Producto, Romero y técnica | Evaluar sólo faltantes de RN08 con tres tipos y tres variantes por agencia. Comparar versiones y discrepancias en sombra sin efectos. Ante fallo bloquear lo dependiente y volver al lote sano. RN31 y RN33 quedan inactivos. | Faltan lote y versión por agencia, cotejo de casos, prueba de retorno y conformidad de Producto, Romero y técnica. B59 requiere aceptación real del lote. |
| D17 | R13 | Romero y titular del servicio | Exigir candidata vigente, ocho críticos y 37 pruebas con evidencia. Tras B59 y B60b, exigir autorización expresa de Romero y titular del servicio, acotada por fecha, versión, soporte y participantes. B61 la comprueba antes de B63. | No hay firmas ni permiso de inicio en esta edición. Faltan actas de D08, D10 y D12, alcance, fechas, suplentes, autoridad de detención y dos conformidades. Sólo ensayos internos autorizados. |


## Guía de medición para D10

1. Definir doce casos anónimos y un resultado correcto esperado por caso antes de medir. Cuatro campos, cuatro casas y cuatro lotes individuales de un loteo. No emplear mensajes, nombres o teléfonos de compradores. Los tres ejemplos de demostración de B39 no se contabilizan automáticamente entre los doce.
2. Repetir cada consulta en el mismo teléfono con la planilla y Coevo. Alternar el orden por caso. Medir segundos desde la lectura hasta que el texto y el enlace correctos estén listos para copiar. Incluir la corrección en el tiempo hasta el primer resultado correcto y registrar cada error. No enviar ni abrir un canal externo.
3. En el libro, anotar por separado los intentos necesarios. Consolidar manualmente los totales por caso con una referencia de evidencia. Los intentos no se suman de nuevo de forma automática. Si se supera la capacidad de la hoja de intentos, conservar el anexo de registros con la referencia de cada caso. Inspeccionar el anexo y evitar doble conteo.
4. Los pares correctos usan los mismos doce casos en ambos métodos. Conservar exclusiones y sus motivos. Si un caso no se completa, ampliar la prueba con un equivalente de la misma categoría acordado previamente. Mantener el registro de fallos, aunque el reemplazo sea satisfactorio. No concluir con una muestra incompleta.
5. Comparar medianas mediante 1 menos la mediana de Coevo dividida por la de la planilla. Con base cero, comparar segundos absolutos y elevar a revisión humana. Usar provisionalmente una reducción de al menos 30 % y ratificarla en D10. Registrar minutos activos de los dos equipos por alta, cambio y consulta una sola vez. Si hay más fallos o no se reduce el trabajo total, revisar antes de continuar.
6. Un precio incorrecto, exposición privada, mezcla de agencias u oferta retirada presentada como vigente detiene la prueba. No borrar el incidente. Conservar el libro de la ejecución interrumpida y abrir una nueva medición versionada tras corregir y verificar. El estado de tiempo aislado no habilita continuidad.
7. B64 requiere el corte completo y el resultado comercial de alta, abono y asistencia por separado. Documentar evidencia y decisión de avanzar, ajustar o detener. Completar B64 el último día sólo si hay tiempo posterior al corte. Si se prolonga, registrar días, horas y entorno adicionales. D18 y la validación distribuida siguen fuera de alcance.

## Disponibilidad necesaria para cerrar R14

B63 ocupa diez días de observación y 25 h de equipo. B64 depende de su resultado y requiere otras 18 h, presupuestadas en USD 510. En el supuesto de una persona por perfil y una jornada de ocho horas, desarrollo necesita una jornada completa después del último caso. Si el corte es al fin del décimo día, el cierre pasa como mínimo al siguiente día hábil aunque los tres perfiles trabajen en paralelo. Antes de comprometer la semana 28, acordar la agenda del corte y el análisis en D10. No acortar la muestra para sostener la fecha. Reprogramar B64 conserva sus horas presupuestadas. Cualquier extensión del entorno o dedicación adicional se calcula aparte.

## Uso del libro

Usar [Control de S1](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Control-R14-S1.xlsx). Supuestos, Preguntas y Reglas reflejan la hipótesis inicial. Acuerdos registra únicamente evidencia efectiva. La hoja RN08 trae dieciocho combinaciones propuestas de caso y agencia, sin resultados. En Trabajo, la columna M conserva decisiones exigidas y T a W detallan el impacto. En Tarifas completar los supuestos y las referencias de control de la candidata. En Trabajo, Críticos, Pruebas y Acuerdos identificar resultados y evidencias. Conservar en Trabajo la evidencia inicial de B09 y en Críticos la repetición de los ocho controles con la última versión. El resumen revisa las tareas B09, B60b, B57, B59 y B61 y las 37 comprobaciones de la versión elegida. El cruce mecánico de referencias no comprueba firmas, suficiencia de evidencias ni ejecución. Registrar esas validaciones en las actas.

En Intentos conservar los registros sin información personal. En Casos consolidar el par definitivo y los errores y minutos acumulados. Completar las doce referencias en la columna S antes de revisar B64. El resumen muestra por separado tiempo, calidad y esfuerzo. Sólo corresponde evaluar con Romero si hay evidencia y no quedan condiciones pendientes. La fecha de carga de una planilla no equivale a la autorización.

## Condición para programar el cierre

Reservar desde el inicio una ventana posterior al corte para B64. Si el décimo día termina al cierre de jornada, con una persona por perfil y ocho horas por jornada el análisis termina como mínimo el día hábil siguiente. El objetivo sigue siendo de catorce sprints. No prometer el cierre comercial dentro de la semana 28 si la disponibilidad no lo permite. B64 ya incluye USD 510. No sumar ese importe dos veces. Sólo cotizar una extensión efectiva de entorno o trabajo.
