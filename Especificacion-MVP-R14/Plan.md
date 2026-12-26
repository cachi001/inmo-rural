# Plan del piloto de 14 sprints · versión revisada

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

| ID | Responsable | Primera ventana | Qué acordar |
| --- | --- | --- | --- |
| D01 | Producto y Romero | R01 | Vigencia de cada referencia, formato monetario, reservas, permisos de cierre y cambio de operación. |
| D02 | Responsable técnico | R01 | Entorno aislado, copia sintética, muestra geográfica, restauración y autorización técnica de cambios sensibles. |
| D03 | Romero y Coevo | R03 | Roles y permisos aprobados, marca, canal, agencia de ensayo, configuración de Clerk y autorización de implementación de acceso. |
| D06 | Romero y Coevo | R03 | Autorizar la muestra anonimizada, su uso y custodia. Sin datos de compradores ni recontacto. Se admiten las identidades del equipo de ensayo. La parte de CRM queda pendiente. |
| D04 | Romero y producto | R04 | Campos mínimos por tipo, superficie comparable, moneda, límites, derechos de fotos, precisión pública y quién aprueba. |
| D05 | Responsable comercial | R08 | Qué se ve al reservar, cuándo liberar, cierres directos admitidos, impresión y texto de respuesta por estado. |
| D07 | Operación de Coevo | R11 | Identificar responsable, comprobante y plazo por canal en la planilla actual. Bloquear cada canal sin responsable. |
| D08 | Responsable del servicio | R11 | Acordar copias, objetos, soporte y criterio de retorno antes del ensayo de restauración. No afirmar recuperación sin medición. |
| D10 | Producto y Romero | R13 | Antes de D17 acordar muestra, método y reemplazos, meta de tiempo, criterio de fallos y decisión de pago. Incluir precio, zona, vigencia y tiempos de ambos equipos. |
| D12 | Producto, Romero y técnica | R13 | Aceptar únicamente el lote RN08, evidencia por agencia, reversión y límites. RN31 y RN33 inactivos. |
| D17 | Romero y titular del servicio | R13 | Romero y titular autorizan sólo la prueba acotada tras B59 y B60b, con evidencia D08, D10 y D12. B61 comprueba el permiso. Sin firma, sólo ensayos internos. |

## Guía de medición para D10

1. Definir doce casos anónimos y un resultado correcto esperado por caso antes de medir. Cuatro campos, cuatro casas y cuatro lotes individuales de un loteo. No emplear mensajes, nombres o teléfonos de compradores. Los tres ejemplos de demostración de B39 no se contabilizan automáticamente entre los doce.
2. Repetir cada consulta en el mismo teléfono con la planilla y Coevo. Alternar el orden por caso. Medir segundos desde la lectura hasta que el texto y el enlace correctos estén listos para copiar. Proponer incluir la corrección en el tiempo hasta el primer resultado correcto y registrar cada error. No enviar ni abrir un canal externo.
3. En el libro, anotar por separado los intentos necesarios. Consolidar manualmente los totales por caso con una referencia de evidencia. Los intentos no se suman de nuevo de forma automática. Si se supera la capacidad de la hoja de intentos, conservar el anexo de registros con la referencia de cada caso. Inspeccionar el anexo y evitar doble conteo.
4. Los pares correctos usan los mismos doce casos en ambos métodos. Conservar exclusiones y sus motivos. Si un caso no se completa, ampliar la prueba con un equivalente de la misma categoría acordado previamente. Mantener el registro de fallos, aunque el reemplazo sea satisfactorio. No concluir con una muestra incompleta.
5. Comparar medianas mediante 1 menos la mediana de Coevo dividida por la de la planilla. Con base cero, comparar segundos absolutos y elevar a revisión humana. Discutir 30 % de reducción en D10. Registrar minutos activos de los dos equipos por alta, cambio y consulta una sola vez. Si hay más fallos o no se reduce el trabajo total, revisar antes de continuar.
6. Un precio incorrecto, exposición privada, mezcla de agencias u oferta retirada presentada como vigente detiene la prueba. No borrar el incidente. Conservar el libro de la ejecución interrumpida y abrir una nueva medición versionada tras corregir y verificar. El estado de tiempo aislado no habilita continuidad.
7. B64 requiere el corte completo y el resultado comercial de alta, abono y asistencia por separado. Documentar evidencia y decisión de avanzar, ajustar o detener. Completar B64 el último día sólo si hay tiempo posterior al corte. Si se prolonga, registrar días, horas y entorno adicionales. D18 y la validación distribuida siguen fuera de alcance.

## Disponibilidad necesaria para cerrar R14

B63 ocupa diez días de observación y 25 h de equipo. B64 depende de su resultado y requiere otras 18 h, presupuestadas en USD 510. En el supuesto de una persona por perfil y una jornada de ocho horas, desarrollo necesita una jornada completa después del último caso. Si el corte es al fin del décimo día, el cierre pasa como mínimo al siguiente día hábil aunque los tres perfiles trabajen en paralelo. Antes de comprometer la semana 28, acordar la agenda del corte y el análisis en D10. No acortar la muestra para sostener la fecha. Reprogramar B64 conserva sus horas presupuestadas. Cualquier extensión del entorno o dedicación adicional se calcula aparte.

## Uso del libro

En Tarifas completar los supuestos y las referencias de control de la candidata. En Trabajo, Críticos, Pruebas y Acuerdos identificar resultados y evidencias. Conservar en Trabajo la evidencia inicial de B09 y en Críticos la repetición de los ocho controles con la última versión. El resumen revisa las tareas B09, B60b, B57, B59 y B61 y las 37 comprobaciones de la versión elegida. El cruce mecánico de referencias no comprueba firmas, suficiencia de evidencias ni ejecución. Registrar esas validaciones en las actas.

En Intentos conservar los registros sin información personal. En Casos consolidar el par definitivo y los errores y minutos acumulados. Completar las doce referencias en la columna S antes de revisar B64. El resumen muestra por separado tiempo, calidad y esfuerzo. Sólo corresponde evaluar con Romero si hay evidencia y no quedan condiciones pendientes. La fecha de carga de una planilla no equivale a la autorización.
