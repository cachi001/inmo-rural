# Plan de 14 sprints · R14-S6

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

**1.514 h · USD 45.865 de equipo + USD 743,99 de entorno = USD 46.608,99.** Se conserva la estimación S1 como presupuesto objetivo, con 966 h de desarrollo a USD 35, 329 h de QA a USD 20 y 219 h de producto a USD 25. Entorno a USD 124 mensuales, trece períodos redondeados a USD 57,23 desde R02. Los cambios se asignan a tareas existentes. La absorción de las pruebas y del ajuste técnico debe confirmarse al estimar. No se ha medido un ahorro ni contratado capacidad adicional.

| Sprint | Semanas | Objetivo | Orden | Decisiones | Dev / QA / P | Horas | USD |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | 1–2 | Cartera, precio y acceso | B01, B02, B03, B04, B05, B08 | D01, D02 | 70 / 22 / 20 | 112 | 3.390,00 |
| R02 | 3–4 | Cerrar críticos y preparar base | B06, B07, B09, B10, B12 | D02 | 66 / 22 / 13 | 101 | 3.132,23 |
| R03 | 5–6 | API, roles, CI/CD y trazas | B11, B13, B83, B84, B85 | D03, D06, D02 | 76 / 26 / 18 | 120 | 3.687,23 |
| R04 | 7–8 | Clerk, aislamiento y alta | B14, B15, B16, B17, B18 | D03, D04 | 76 / 25 / 16 | 117 | 3.617,23 |
| R05 | 9–10 | Precio, edición, mapa y lotes | B20, B21, B22, B23, B24, B25 | D04 | 80 / 27 / 19 | 126 | 3.872,23 |
| R06 | 11–12 | ZEN y cola transaccional | B75, B76, B77, B78, B87 | D02, D04 | 74 / 25 / 15 | 114 | 3.522,23 |
| R07 | 13–14 | Objetos y fotos privadas | B86, B88, B26, B27 | D02, D04 | 72 / 23 / 11 | 106 | 3.312,23 |
| R08 | 15–16 | Revisión y disponibilidad | B28, B29, B30, B31, B32 | D04, D05 | 74 / 25 / 20 | 119 | 3.647,23 |
| R09 | 17–18 | Catálogo y QR por referencia | B33, B34, B35, B36, B89 | D05 | 70 / 24 / 14 | 108 | 3.337,23 |
| R10 | 19–20 | PostGIS, cupos y respuesta | B90, B91, B37, B38 | D05 | 74 / 24 / 13 | 111 | 3.452,23 |
| R11 | 21–22 | Prueba comercial y restauración | B39, B81, B82, B48, B54, B60a | D08, D07 | 70 / 24 / 16 | 110 | 3.387,23 |
| R12 | 23–24 | Fallas, alertas y recuperación | B55, B92, B93, B94 | D08, D02 | 72 / 26 / 13 | 111 | 3.422,23 |
| R13 | 25–26 | Transición, regresión y permiso | B56, B60b, B57, B59, B61 | D07, D08, D12, D10, D17 | 72 / 25 / 19 | 116 | 3.552,23 |
| R14 | 27–28 | Prueba con Romero | B63, B64 | D10 | 20 / 11 / 12 | 43 | 1.277,23 |

## Agenda de las cadenas críticas

En R04 y R13 reservar por adelantado los bloques siguientes en el orden indicado. La duración de cada bloque permite repartir las horas entre los perfiles en paralelo, hasta ocho horas diarias por persona. Se mantienen 80, 28 y 20 h máximas por sprint. La disponibilidad es variable por día. R04 concentra 4 h de producto en 1,5 días para B14. R13 concentra 5 h en 2 días para B61. Ambas cadenas suman diez días. Reservar las reuniones de firma antes de publicar fechas. Sin disponibilidad o si una puerta sigue abierta, desplazar el inicio sin omitir controles.

R14 corresponde a las semanas 27 y 28 de observación. El análisis B64 pertenece al presupuesto del sprint 14 y se programa tras el corte. Si el corte es al final del día 10, reservar el día hábil siguiente con 8 h de desarrollo, 4 de QA y 6 de producto. Con sólo 2 h diarias de producto harán falta tres días. La jornada posterior no crea un sprint 15. La fecha comercial puede exceder la semana 28. Los USD 510 de B64 están incluidos. Si el entorno sigue contratado más tiempo, estimar el incremento por separado.

| Sprint | Trabajo | Días de bloque | Dev h | QA h | Prod. h | Condición |
| --- | --- | --- | --- | --- | --- | --- |
| R04 | B14 | 1,50 | 12 | 4 | 4 | Inicio del sprint. Concentrar producto en la definición de agencias. |
| R04 | B15 | 2,50 | 20 | 6 | 3 | D03, alta y agencia de prueba listas. |
| R04 | B16 | 2,25 | 18 | 6 | 3 | Bloque de permisos y verbos. |
| R04 | B17 | 1,25 | 6 | 3 | 2 | QA y lectura con conexión reutilizada. Usar recurso de prueba aislado. Repetir al integrar B18. |
| R04 | B18 | 2,50 | 20 | 6 | 4 | Cerrar el alta y repetir la lectura real de inventario de PR34 y AC4. |
| R13 | B56 | 2,00 | 16 | 5 | 4 | Conciliar referencias y canales. |
| R13 | B60b | 1,00 | 8 | 2 | 2 | Ensayar retorno y guardar evidencia para AC3. |
| R13 | B57 | 2,50 | 18 | 7 | 4 | Bloque para regresión sobre la única candidata. |
| R13 | B59 | 2,50 | 20 | 7 | 4 | Aceptar versión y lotes. Confirmar D08 y D12. |
| R13 | B61 | 2,00 | 10 | 4 | 5 | Reservar 5 h de producto. Tras B59 y D10 obtener dos firmas D17 antes de verificar salida. |
| R14 | B63 | 10,00 | 12 | 7 | 6 | Diez días hábiles completos, cuatro pares de cada tipo. |
| R14 | B64 | 1,00 | 8 | 4 | 6 | Después del corte. Reservar una jornada completa de desarrollo y bloques de QA y producto. |


## Condiciones de salida

| Sprint | Supuestos | Criterios de salida |
| --- | --- | --- |
| R01 | D01, D02, D06, D05, D04 | Verificar once referencias y bloquear dudas. Comprobar importes, cálculo por hectárea, cierre compatible y separación de acceso en datos de prueba. Registrar custodia y supuestos D04 antes de aprobar ejemplos. Ratificar flujo de respaldo y referencia de agencia. Mantener separados acceso y difusión. Definir cómo reconocer un folio válido. Acordar el formato de referencia para los ensayos. |
| R02 | D01, D05, D02, D08 | B09 comprueba los ocho críticos antes de B10. Sin autorización técnica y copia de ensayo no ejecutar cambios sensibles. Revisar además identificación y esfuerzos completos del plan. Verificar el origen del archivo y preparar datos válidos de PR36. Incluir permiso_precision, su ámbito y restitución en B12. Ensayar relevo y unicidad de revisión abierta. Comprobar reconstrucción de recibos de relevo. |
| R03 | D02, D03, D06, D12, D08 | Acordar matriz R, O y S y uso anónimo. Dejar constancia de acceso, exclusiones, límites y reversión. Hasta entonces sólo muestra sintética interna. Acordar perfil y RN28 sin habilitar CRM. Delimitar plataforma y clave de conciliación por agencia y autor. Validar Resultado y VistaAgencia. Validar catálogo de comandos, texto significativo y respuesta de relevo. |
| R04 | D03, D05, D06, D04 | Probar dos agencias, Clerk, último responsable y roles. Permitir borrador manual incompleto sin difusión. Reservar los cinco bloques de Agenda. Verificar AC4 y AC5. AC5 y PR02 incluyen degradación de R. B17 requiere custodia. AC4 exige reactivar con control previo y sin cartera. Probar motivos en blanco. Probar vista según perfil e identidad E01_01. AC4 bloquea avisos pendientes durante suspensión con datos simulados. |
| R05 | D04, D01, D02 | Comparar medidas equivalentes y moneda compatible. Confirmar acceso exacto sólo con permiso. Cargar cada lote por separado. Separar baja de ubicación de una edición. Preparar umbrales de precisión decimal. Ensayar precios de casa y matriz E03_02. Ejecutar OP-P y validación de precisión contra el primario antes del PUT. Simular nueva entrada y límite de total. Probar conciliación privada de OP_P_ALTA. |
| R06 | D02, D12, D03, D04, D08 | Ensayar RN08 por tipo y agencia con reversión y cola transaccional. La prueba técnica no equivale a la aprobación D12. Ejecutar contrato RN08-S2.1 y verificar cinco controles adicionales. Simular caída con oferta oculta para mostrar. Confirmar que RN08 sólo recibe hechos del tipo. Permisos y fechas quedan fuera del motor. Mantener el relevo y la protección independientes de ZEN. Contrastar RN08 contra el esquema y el código literal. |
| R07 | D02, D04, D08 | Usar originales privados y derivados revocables. Una ficha textual autorizada no necesita portada. AC8 y PR36. Diferir sólo la validación pública hasta R09. PR36 usa una aprobada y un único borrador. No crear dos abiertos. Probar evidencia de blancos y origen de foto. No exigir la integración editorial todavía. Separar imagen de respuesta preparada. Conservar origen al probar asociaciones reemplazadas. |
| R08 | D04, D12, D03, D01, D05, D07 | Demostrar mínimos, aprobación exclusiva de R, reserva no automática, liberación con motivo y cierre compatible documentado con o sin reserva. Probar AC6 y AC9, denegación de la revisión previa y rectificación de venta. PR21, PR22 y AC9 integran las revisiones, orígenes y descarte. B30 y B31 verifican dominio. B28 habilita B29. B29 completa PR21. B32 completa PR22, PR05 y AC9. Verificar PR06 en B30. AC6 releva borrador. PR22 protege con sucesora. AC9 concilia por sesión. Probar OP_P_BAJA, 422 de aprobación y relevo tras v4. |
| R09 | D03, D04, D05 | Comprobar visibilidad por estado, filtros y QR. Mantener referencia sin redirigir una baja ni emitir nueva impresión comercial. Cerrar lecturas públicas de B27, B29 y B32 en PR03/04/08/14/39/40. B33 y B89 cierran PR03, PR04, PR08, PR14, PR39 y PR40, incluidos B30 y B31. Probar baja y expiración del permiso preciso, QR y aislamiento tras suspensión. PR08 verifica sólo entrega pública. PR11 prueba límite monetario. PR03 valida reapertura tras baja. PR11 prueba mostrar con exceso. |
| R10 | D04, D02, D08, D06, D05, D10 | Demostrar mapa, límites y vigencia entre dos dispositivos. Copiar o cancelar sin destinatario ni canal externo. AC7, texto y enlace obligatorios. Cronometrar hasta E04_06 sin enviar. Revalidar después de habilitar y comprobar paridad con casas. PR10 comprueba la versión comercial, cambios privados y caducidad al copiar. PR10 distingue baja, expiración y reintento del alta. PR10 compara el texto habilitado y los límites. AC7 prepara los dos estados. |
| R11 | D05, D10, D08, D12, D04, D07 | Probar tres ejemplos, comparar RN08 en sombra, medir restauración y preparar guía por canal. No atribuir resultados a la muestra final. Comparar lotes de las 18 filas con candidata y agencia. Preparar bitácora y protocolo de retorno sin sustituir D10. Revalidar canal, precisión y respuestas al pasar al circuito manual. Preparar restauración anterior a baja y descarte. Preparar las pruebas de restauración con los registros posteriores. |
| R12 | D08, D02, D06, D07, D12 | Recuperar datos, objetos, trabajos, permisos y reglas. Si faltan objetivos D08 ratificados o hay divergencia no aceptar B94. B92 precede a B93. Adjuntar ficha D02 y resultados D08. PR46 sólo mide recuperación. Asociar B94 a la versión revisada. B94 concilia permisos revocados, expirados y respaldos de descarte antes de reabrir. PR46 exige OP-D con folio, comando y actividad. PR46 repite AC7 tras recuperar y documenta la denegación de copias. |
| R13 | D01, D07, D08, D17, D12, D10 | B56, B60b, B57 y B59 en orden. Verificar D08 y D12 para B59. Acordar D10 antes de las dos firmas D17. B61 confirma el permiso real. Exigir 43 pruebas de la misma candidata y dos conformidades D17. Exigir Actas por versión y ambos lotes. Ratificar turnos y D10. No inferir firmas. B57 filtra por ambas participaciones y repite los casos ampliados. D10 fija la cronología antes de D17. Repetir los controles S5 y cotejar D17 sin referencias invisibles. B57 coteja S6, RN08 y PR46. Antes de B61 comprobar folios distinguibles. |
| R14 | D06, D05, D10, D17, D07 | Sólo tras B61. Comparar doce pares en diez días hábiles y evaluar B64 tras el corte. Si faltan pares, documentar y extender o interrumpir. Conservar el décimo día completo y analizar B64 después del corte. Verificar jornadas y tiempos antes de B64. Sin respaldo ampliar o interrumpir. Validar todos los fines previos por caso. Si hay inversión o solape, corregir antes de B64. Cotejar claves normalizadas y motivos antes de evaluar. Verificar evidencia visible, jornadas y motivación de cada repetición. |

## Dependencias de aprobación


[Mermaid editable](diagramas/Piloto.mmd) · [Gráfico](diagramas/Piloto.svg)

```mermaid
flowchart TB
 A["R01 y R02 · Evidencia de los ocho críticos B09"] --> B["R02–R07 · Servicios, acceso, reglas y fotos"]
 B --> C["R08–R10 · Aprobar, buscar y preparar sin envío"]
 C --> D["R11 · Demostración, guía B60a y restauración"]
 D --> E["R12 · B92 y D02 antes de B93 y B94"]
 E --> F["R13 · B56 concilia el inventario"]
 F --> G["B60b prueba la guía y el retorno"]
 G --> H["B57 · 43 pruebas con AC3 y 8 críticos"]
 H --> I["B59 acepta la versión con D08 y D12"]
 I --> J{"D17 firmado para esta versión y protocolo D10"}
 J -->|Pendiente| K["Mantener sólo ensayos internos"]
 J -->|Sí| L["B61 comprueba permiso y soporte"]
 L --> M["R14 · B63 compara doce casos"]
 M --> N{"Muestra completa y segura"}
 N -->|Sí| O["B64 tras el corte · decidir continuidad"]
 N -->|No| P["Documentar, corregir o ampliar la prueba"]
```



## Contención y regresión

Repetir los [ocho críticos](trazabilidad/Criticos-8.csv) antes de B10 en B09 y con la candidata en B57. Exigir los criterios aplicables de [A01–A10](Criterios.md), los [43 casos](trazabilidad/Aceptacion-43.csv) y los [18 escenarios](zen/Casos-18.json). B56 → B60b → B57 → B59 → D17 → B61. D10 antecede a D17. D07 y AC3 conservan la baja manual de cada canal. Una decisión pendiente no se transforma en aceptación por aparecer en una tarea.



## Disponibilidad y verificación

AC3 verifica once referencias, dos canales y retorno manual. PR46 acredita recuperación. S05 se comprueba en Actas y Simulaciones. S06 se prueba con Jornadas, Intentos y Casos. S08 requiere Agenda y disponibilidad humana ratificada. Una evidencia parcial no acredita los demás controles. Completar [reservas de agenda](control/Disponibilidad.csv) por perfil, horario, sustituto y constancia. Las horas son una referencia de S2. B57 tiene siete horas de QA, cuya suficiencia debe demostrarse antes de comprometer el cierre. Si falta capacidad, reestimar y mover las fechas sin omitir controles.

## Medición D10

1. Antes de D17 ratificar en D10 doce consignas anónimas con resultado esperado. C01 a C04 son campos, C05 a C08 casas y C09 a C12 lotes. Son consultas sobre once referencias, sin alta de inmuebles ficticios.

2. Alternar el primer método, planilla en los códigos impares y Coevo en los pares. Usar el mismo dispositivo para cada par. Desde la lectura hasta la primera respuesta correcta lista para copiar. En Coevo exigir texto y enlace vigentes tras E04_06. No contactar compradores.

3. Acreditar diez jornadas hábiles completas y distintas como mínimo. Conservar fecha, inicio, fin, segundos, aciertos, fallos, minutos de ambos equipos, versión e incidentes. Tratar un cero de esfuerzo distinto de un dato ausente.

4. Mantener la ronda fallida. Repetir ambos lados con motivo. Si cambia la consigna, documentar equivalencia de categoría y reemplazar el par entero. Mantener el mismo código y sumar todos los segundos, minutos y errores sin duplicar alta o soporte.

5. Comparar medianas acumuladas de los mismos doce pares válidos. Reducción = 1 menos la mediana Coevo dividida por la mediana de planilla. D10 propone al menos 30 %, sin aumento de fallos y menor esfuerzo conjunto. Sin muestra válida ampliar con autorización.

6. Ante precio incorrecto, exposición de datos, cruce entre agencias o retirada visible, detener y conservar evidencia. Reconciliar y repetir aceptación. Exigir autorización nueva antes de otra campaña. No borrar intentos ni incidentes.

7. B64 se analiza tras el corte. Separar alta, abono y soporte con importe, moneda, periodicidad, decisor y evidencia. Aun sin alcanzar la meta se puede detener o ajustar con acta. La continuidad requiere decisión humana y otra etapa para producción.

## Libro de control

[Libro de la candidata](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Control-R14-S6.xlsx) · [Instructivo](Control.md) · [Evidencia de S05, S06 y S08](control/Evidencias.csv)

En una copia por candidata, registrar en Actas las referencias externas de D12 A y B, B59, D17 Romero y D17 titular con la versión y los lotes que cada acta acepta. Comparar contra Candidata y las 18 observaciones de RN08. Las referencias de las dos firmas deben ser distintas tras normalizar. Un cambio de versión o lote exige nueva copia, repetir evidencia y renovar actas antes de B61. El libro orienta la revisión humana.

[Fuente Mermaid](diagramas/Jornadas.mmd) · [Gráfico](diagramas/Jornadas.svg)

```mermaid
flowchart TD
  A["Caso y consigna acordada"] --> B["Dos métodos en el orden previsto"]
  B --> C["Registrar fecha, inicio, fin y esfuerzo"]
  C --> D{"Incidente crítico"}
  D -->|Sí| E["Detener y preservar evidencia"]
  D -->|No| N{"Inicio posterior o igual al último fin del caso"}
  N -->|No| O["Corregir datos y conservar evidencia"]
  N -->|Sí| F{"Ambos resultados correctos"}
  F -->|No| G["Conservar la ronda y justificar repetición"]
  G --> B
  F -->|Sí| H["Acumular tiempos, fallos y minutos"]
  H --> I{"12 pares y 10 jornadas verificadas como mínimo"}
  I -->|No| J["Completar o ampliar con autorización"]
  I -->|Sí| K["B64 · decisión humana posterior al corte"]
```

## Controles agregados en R14-S6

La unidad de comparación es el código de caso, no la propiedad. La ronda conserva sus dos filas contiguas y respeta el orden asignado. Los dos métodos se ejecutan el mismo día, sin solape. La primera hora de cualquier ronda posterior debe ser igual o posterior al último fin registrado para el mismo código. Comparar fecha y hora local, incluso con casos intercalados. Se permite pasar al día hábil siguiente. Registrar horas a resolución de un segundo. Ante una ambigüedad de horario, cotejar la bitácora con Romero antes de validar.

En Intentos, L valida el par y comprueba por código si hay una fecha previa mayor o un fin posterior al inicio en la misma fecha. Se usan todos los registros anteriores del código. R verifica segundos. Una anomalía marca Revisar y bloquea el conjunto de Casos para que la comparación no descarte silenciosamente intentos. Control C24 indica Corregir datos. Detener prevalece ante un incidente crítico. Corregir sólo con respaldo y conservar la versión anterior. Un cambio de consigna exige justificar y repetir ambos métodos. No alterar la historia para alcanzar la meta.

R08 mantiene el orden B28, B29, B30, B31 y B32. B28 entrega la previa con pruebas de forma y faltantes. Con ella B29 ejecuta PR21 completo y acredita la reutilización de foto. B29 no exige PR22 para entregar. B30 prueba la carrera y PR06, y B31 comprueba el cierre y la reoferta internamente. B32 integra E02_13 y completa PR22, PR05 y AC9 al final del sprint. B31 prepara el escenario de cierre de AC9. B32 depende de B31 y acredita AC9 completo. El cierre de R08 exige ambas partes. PR39 y PR40 quedan en R09. B57 repite la integración con la candidata en R13.

Mantener Módulos como unión de responsabilidad funcional y unidades que aportan operaciones. La primera se conserva del caso de origen. La segunda se deriva por ID de Matriz-80. En la hoja Pruebas filtrar E para regresión, Q para función o R para API. La columna Integración prevista manda sobre el sprint de la tarea de referencia cuando son diferentes. AC1 conserva su prueba de exclusión aunque no invoque una ruta habilitada. Repetir los 43 casos en B57 y guardar versión, responsable, resultado y evidencia de la misma candidata.

La suma original es una referencia de planificación. Reestimar en particular B12, B22, B23, B32, B57 y B94 por la constancia adicional, los procedimientos y la regresión ampliada. Confirmar que la capacidad de cada perfil alcanza antes de comprometer las fechas. El cierre B64 se agenda después del décimo día hábil de observación.


## Verificaciones de S6 por sprint

| Sprint | Correcciones directas | Tareas de referencia |
| --- | --- | --- |
| R01 | — | — |
| R02 | F04 | B12 |
| R03 | F03, F07 | B11 |
| R04 | F02 | B16 |
| R05 | F03, F04 | B21, B22 |
| R06 | F01 | B76 |
| R07 | — | — |
| R08 | F02, F03, F04, F05, F07 | B29, B32 |
| R09 | F02, F05 | B33, B34 |
| R10 | F06, F08 | B37, B38 |
| R11 | — | — |
| R12 | F03, F06 | B94 |
| R13 | N06, S5-A01, F01, F02, F04, F06, F08, F09 | B57, B59, B61 |
| R14 | N06, S5-A01 | B63, B64 |

Los hitos sin corrección directa conservan sus criterios de sprint. La absorción del trabajo adicional requiere reestimación antes de comprometer capacidad. La prueba de recuperación en R12 precede al cierre B57 en R13. La ventana de R14 mantiene el día de análisis después de la observación.

```mermaid
flowchart TD
 A["B57 con versión y lotes de ambas agencias"] --> B{"JSON válido y transcripción literal"}
 B -->|No| C["Bloquear y cotejar el original"]
 C --> D["Diferencia real implica detener"]
 B -->|Sí| E["B59 y D10 antes de las firmas D17"]
 E --> F{"Cinco folios válidos y distintos"}
 F -->|No| G["C15 pendiente"]
 F -->|Sí| H["B61 verifica autoridad y vigencia"]
 H --> I["Con permiso real iniciar B63"]
 I --> J["Diez jornadas y doce pares válidos antes de B64"]
```

[Mermaid editable](diagramas/Cotejo.mmd) · [Gráfico](diagramas/Cotejo.svg)
