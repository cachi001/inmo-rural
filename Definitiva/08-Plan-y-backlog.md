# Plan de 14 sprints y backlog

Perfil R14-S6. Las once decisiones siguen pendientes: esto no autoriza el piloto.

## Presupuesto y unidades

**1.514 h · USD 45.865 de equipo + USD 743,99 de entorno = USD 46.608,99.** Se conserva la estimación de partida como presupuesto objetivo, con 966 h de desarrollo a USD 35, 329 h de QA a USD 20 y 219 h de producto a USD 25. Entorno a USD 124 mensuales, trece períodos redondeados a USD 57,23 desde R02. Los cambios se asignan a tareas existentes. La absorción de las pruebas y del ajuste técnico debe confirmarse al estimar. No se ha medido un ahorro ni contratado capacidad adicional.

| Unidad | Alcance | Líneas propias | Horas | USD equipo | API | Tablas |
| --- | --- | --- | --- | --- | --- | --- |
| [E01](03-Modulos.md) | Agencias, usuarios y permisos | 5 | 99 | 2950 | 13 | 4 |
| [E02](03-Modulos.md) | Inventario y publicación | 11 | 242 | 7280 | 13 | 5 |
| [E03](03-Modulos.md) | Ubicación y lotes | 5 | 104 | 3175 | 3 | 2 |
| [E04](03-Modulos.md) | Catálogo y respuesta comercial | 12 | 265 | 7980 | 6 | 1 |
| [E05](03-Modulos.md) | Disponibilidad y operaciones | 4 | 94 | 2875 | 8 | 3 |
| [E06](03-Modulos.md) | Interesados y seguimiento | 0 | 0 | 0 | 0 | 0 |
| [E07](03-Modulos.md) | Contenido y archivos | 4 | 106 | 3255 | 5 | 2 |
| [E08](03-Modulos.md) | Panel de control | 0 | 0 | 0 | 0 | 1 |
| [E09](03-Modulos.md) | Operación asistida y portales | 3 | 40 | 1180 | 0 | 0 |
| [ET](03-Modulos.md) | Servicios transversales | 23 | 564 | 17170 | 1 | 2 |

## Plan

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

### Agenda de las cadenas críticas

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

### Condiciones de salida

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

### Dependencias de aprobación

Mermaid editable · Gráfico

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

### Contención y regresión

Repetir los ocho críticos antes de B10 en B09 y con la candidata en B57. Exigir los criterios aplicables de [A01–A10](10-Pruebas-y-control.md), los 43 casos y los [Casos-18.json](laboratorio-zen/vigente-S6/Casos-18.json). B56 → B60b → B57 → B59 → D17 → B61. D10 antecede a D17. D07 y AC3 conservan la baja manual de cada canal. Una decisión pendiente no se transforma en aceptación por aparecer en una tarea.

### Disponibilidad y verificación

AC3 verifica once referencias, dos canales y retorno manual. PR46 acredita recuperación. S05 se comprueba en Actas y Simulaciones. S06 se prueba con Jornadas, Intentos y Casos. S08 requiere Agenda y disponibilidad humana ratificada. Una evidencia parcial no acredita los demás controles. Completar reservas de agenda por perfil, horario, sustituto y constancia. Las horas son una referencia de S2. B57 tiene siete horas de QA, cuya suficiencia debe demostrarse antes de comprometer el cierre. Si falta capacidad, reestimar y mover las fechas sin omitir controles.

### Medición D10

1. Antes de D17 ratificar en D10 doce consignas anónimas con resultado esperado. C01 a C04 son campos, C05 a C08 casas y C09 a C12 lotes. Son consultas sobre once referencias, sin alta de inmuebles ficticios.

2. Alternar el primer método, planilla en los códigos impares y InmoRural en los pares. Usar el mismo dispositivo para cada par. Desde la lectura hasta la primera respuesta correcta lista para copiar. En InmoRural exigir texto y enlace vigentes tras E04_06. No contactar compradores.

3. Acreditar diez jornadas hábiles completas y distintas como mínimo. Conservar fecha, inicio, fin, segundos, aciertos, fallos, minutos de ambos equipos, versión e incidentes. Tratar un cero de esfuerzo distinto de un dato ausente.

4. Mantener la ronda fallida. Repetir ambos lados con motivo. Si cambia la consigna, documentar equivalencia de categoría y reemplazar el par entero. Mantener el mismo código y sumar todos los segundos, minutos y errores sin duplicar alta o soporte.

5. Comparar medianas acumuladas de los mismos doce pares válidos. Reducción = 1 menos la mediana InmoRural dividida por la mediana de planilla. D10 propone al menos 30 %, sin aumento de fallos y menor esfuerzo conjunto. Sin muestra válida ampliar con autorización.

6. Ante precio incorrecto, exposición de datos, cruce entre agencias o retirada visible, detener y conservar evidencia. Reconciliar y repetir aceptación. Exigir autorización nueva antes de otra campaña. No borrar intentos ni incidentes.

7. B64 se analiza tras el corte. Separar alta, abono y soporte con importe, moneda, periodicidad, decisor y evidencia. Aun sin alcanzar la meta se puede detener o ajustar con acta. La continuidad requiere decisión humana y otra etapa para producción.

### Libro de control

Libro de la candidata · [Instructivo](10-Pruebas-y-control.md) · Evidencia de S05, S06 y S08

Fuente Mermaid · Gráfico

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

### Controles agregados en R14-S6

La unidad de comparación es el código de caso, no la propiedad. La ronda conserva sus dos filas contiguas y respeta el orden asignado. Los dos métodos se ejecutan el mismo día, sin solape. La primera hora de cualquier ronda posterior debe ser igual o posterior al último fin registrado para el mismo código. Comparar fecha y hora local, incluso con casos intercalados. Se permite pasar al día hábil siguiente. Registrar horas a resolución de un segundo. Ante una ambigüedad de horario, cotejar la bitácora con Romero antes de validar.

En Intentos, L valida el par y comprueba por código si hay una fecha previa mayor o un fin posterior al inicio en la misma fecha. Se usan todos los registros anteriores del código. R verifica segundos. Una anomalía marca Revisar y bloquea el conjunto de Casos para que la comparación no descarte silenciosamente intentos. Control C24 indica Corregir datos. Detener prevalece ante un incidente crítico. Corregir sólo con respaldo y conservar la versión anterior. Un cambio de consigna exige justificar y repetir ambos métodos. No alterar la historia para alcanzar la meta.

R08 mantiene el orden B28, B29, B30, B31 y B32. B28 entrega la previa con pruebas de forma y faltantes. Con ella B29 ejecuta PR21 completo y acredita la reutilización de foto. B29 no exige PR22 para entregar. B30 prueba la carrera y PR06, y B31 comprueba el cierre y la reoferta internamente. B32 integra E02_13 y completa PR22, PR05 y AC9 al final del sprint. B31 prepara el escenario de cierre de AC9. B32 depende de B31 y acredita AC9 completo. El cierre de R08 exige ambas partes. PR39 y PR40 quedan en R09. B57 repite la integración con la candidata en R13.

Mantener Módulos como unión de responsabilidad funcional y unidades que aportan operaciones. La primera se conserva del caso de origen. La segunda se deriva por ID de Matriz-80. En la hoja Pruebas filtrar E para regresión, Q para función o R para API. La columna Integración prevista manda sobre el sprint de la tarea de referencia cuando son diferentes. AC1 conserva su prueba de exclusión aunque no invoque una ruta habilitada. Repetir los 43 casos en B57 y guardar versión, responsable, resultado y evidencia de la misma candidata.

La suma original es una referencia de planificación. Reestimar en particular B12, B22, B23, B32, B57 y B94 por la constancia adicional, los procedimientos y la regresión ampliada. Confirmar que la capacidad de cada perfil alcanza antes de comprometer las fechas. El cierre B64 se agenda después del décimo día hábil de observación.

### Verificaciones de S6 por sprint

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

Mermaid editable · Gráfico

## Backlog

[Índice](LEEME.md) · Resolución · [Reglas](02-Reglas-de-negocio.md) · [Backlog](08-Plan-y-backlog.md) · [Plan](08-Plan-y-backlog.md) · Verificación

[Calendario y capacidad](08-Plan-y-backlog.md) · 67 trabajos · 44 historias · Cierre de S6

Las prioridades de tarea se conservan. Para corregir documentación se atiende primero N06, S5-A01 y F01, después F02–F09. La planificación de implementación sigue las dependencias por sprint. Los controles compartidos se presupuestan una vez. Exige designa requisitos y Supuestos indica hipótesis para preparar el trabajo. Los vínculos de contexto se distinguen en Reglas-tareas.

### R01 · Cartera, precio y acceso

Semanas 1–2 · 112 h · USD 3.390,00 con entorno. Verificar once referencias y bloquear dudas. Comprobar importes, cálculo por hectárea, cierre compatible y separación de acceso en datos de prueba. Registrar custodia y supuestos D04 antes de aprobar ejemplos. Ratificar flujo de respaldo y referencia de agencia. Mantener separados acceso y difusión. Definir cómo reconocer un folio válido. Acordar el formato de referencia para los ensayos.

#### B01 · Decidir las once referencias

**P0 · E02 · 17 h · USD 475 de equipo**

Desarrollo 6 h · QA 2 h · Producto 9 h

Como responsable de Romero quiero revisar la cartera inicial para publicar sólo ofertas autorizadas.

- Requiere — · Exige D01
- Supuestos D01 · Reglas RN15, RN16, RN45
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Las once referencias tienen fuente, fecha, responsable, vigencia, precio y permiso o motivo de bloqueo.
2. El campo de 188 ha y cualquier dato contradictorio quedan ocultos hasta confirmación, incluso tras una carga incompleta.
3. Clasificar las once referencias como verificadas para revisión u ocultas con motivo. Exigir fuente y fecha. Las 188 ha siguen ocultas ante duda.

#### B02 · Aislar las muestras

**P0 · E04 · 10 h · USD 295 de equipo**

Desarrollo 6 h · QA 3 h · Producto 1 h

Como agencia quiero separar la demostración para que nadie consulte inventario ficticio.

- Requiere — · Exige D02
- Supuestos D02, D06 · Reglas RN06, RN45
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. En una compilación pública, /romero/lote y /romero/muestra responden 404 con y sin base.
2. El paquete público excluye la geometría de ejemplo. Sin conexión jamás reaparece el catálogo de prueba.
3. Separar ejemplos sintéticos de material de cartera. Sin conexión, las rutas de muestra no reaparecen ni sustituyen al catálogo.

#### B03 · Interpretar importes argentinos

**P0 · E05 · 18 h · USD 550 de equipo**

Desarrollo 12 h · QA 4 h · Producto 2 h

Como vendedor quiero ver el importe interpretado antes de guardar para evitar alterar el valor de una venta.

- Requiere — · Exige D01
- Supuestos D01 · Reglas RN27, RN40
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. USD 12.500,00 se lee igual en el detalle y en el resumen autorizado después de recargar.
2. Se rechazan formatos ambiguos antes de escribir. Los históricos dudosos se listan para cotejo individual.
3. Convertir USD 12.500,00 a 12500.00 con confirmación visible. Una cifra sin convención fiable exige cotejo y nunca vale cero por defecto.

#### B04 · Impedir cierres incompatibles

**P0 · E05 · 26 h · USD 805 de equipo**

Desarrollo 18 h · QA 5 h · Producto 3 h

Como operador quiero que la operación limite los cambios de estado para preservar cada negocio.

- Requiere — · Exige D01
- Supuestos D01, D05 · Reglas RN25, RN26
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Una venta cerrada rechaza el cambio directo a alquiler. Una oferta nueva no hereda reservas.
2. Dos cambios simultáneos sobre la misma versión dejan un único cierre y un conflicto visible.
3. Sólo R cierra el negocio compatible. Otra operación crea borrador con referencia nueva. Conservar una única escritura ante carrera.

#### B05 · Distinguir total y precio por hectárea

**P0 · E02 · 24 h · USD 735 de equipo**

Desarrollo 16 h · QA 5 h · Producto 3 h

Como asesor quiero comparar el presupuesto en la unidad pedida para descartar ofertas fuera de rango.

- Requiere B03 · Exige —
- Supuestos D01, D04 · Reglas RN30, RN32
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. 50 ha a USD 2.000/ha equivalen a USD 100.000. El buscador rechaza el tope total de USD 5.000. En el sistema previo, verificar el cruce existente o demostrar su bloqueo.
2. Sin superficie o moneda confirmada, el total queda pendiente. Un precio a consultar no se convierte en cero.
3. Ensayar 50 ha por USD 2.000. El total de USD 100.000 respeta el límite inclusivo. Sin conversión monetaria ni cruce de pedidos.

#### B08 · Proteger el destino de llegada

**P0 · E03 · 17 h · USD 530 de equipo**

Desarrollo 12 h · QA 3 h · Producto 2 h

Como editor quiero trabajar sobre un contorno sin desplazar el acceso que recibe el comprador.

- Requiere — · Exige D02
- Supuestos D02, D04 · Reglas RN10, RN12, RN38
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Con puntos distintos, editar el contorno deja intactos el destino y su enlace público.
2. Si no se puede aislar la escritura, se deshabilita la función y se prueba su inaccesibilidad. Reactivarla exige repetir el ensayo.
3. Mover el contorno de prueba sin desplazar el portón. Usar puntos distintos, sin revelar acceso real.

### R02 · Cerrar críticos y preparar base

Semanas 3–4 · 101 h · USD 3.132,23 con entorno. B09 comprueba los ocho críticos antes de B10. Sin autorización técnica y copia de ensayo no ejecutar cambios sensibles. Revisar además identificación y esfuerzos completos del plan. Verificar el origen del archivo y preparar datos válidos de PR36. Incluir permiso_precision, su ámbito y restitución en B12. Ensayar relevo y unicidad de revisión abierta. Comprobar reconstrucción de recibos de relevo.

#### B06 · Bloquear fichas ocultas

**P0 · E02 · 16 h · USD 480 de equipo**

Desarrollo 10 h · QA 4 h · Producto 2 h

Como editor quiero que ocultar una oferta corte su difusión desde cualquier pantalla.

- Requiere B01, B04 · Exige —
- Supuestos D01, D05 · Reglas RN15, RN16, RN23
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Contener las rutas de envío y sugerencias del sistema previo. Ocultar una oferta la excluye de catálogo, descarga y preparación. El operador autorizado conserva la vista administrativa.
2. Abrir una selección previa exige revalidarla. Si continúa oculta, el sistema bloquea el mensaje y el enlace comercial.
3. Una ocultación bloquea las vías de oferta y descarga controladas incluso desde una selección previa. Conservar gestión autorizada.

#### B07 · Frenar ofertas cerradas

**P0 · E04 · 16 h · USD 480 de equipo**

Desarrollo 10 h · QA 4 h · Producto 2 h

Como vendedor quiero conocer el estado antes de copiar para evitar ofrecer algo ya cerrado.

- Requiere B06 · Exige —
- Supuestos D05 · Reglas RN16, RN22, RN25
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. La reserva, venta o alquiler interrumpe la preparación comercial en mapa, lista y vista previa.
2. Una ficha histórica permitida indica el estado y omite el importe privado. Quedan deshabilitadas las acciones de oferta.
3. Una reserva o cierre impide preparar y copiar. En el enlace visible sólo permanece el antecedente mínimo, sin monto privado.

#### B09 · Aceptar la contención inicial

**P0 · ET · 18 h · USD 530 de equipo**

Desarrollo 10 h · QA 4 h · Producto 4 h

Como responsable de calidad quiero evidencias de los ocho críticos antes de ampliar el sistema.

- Requiere B01, B02, B03, B04, B05, B06, B07, B08 · Exige —
- Supuestos D01, D02 · Reglas RN47
- Revisión S6 — · Casos asignados —
- Referencias S1 S19, S20

1. La matriz contiene versión, entrada, resultado y evidencia por hallazgo. Se repiten los ocho escenarios sobre datos de prueba.
2. Un fallo abierto bloquea el avance a la versión siguiente. La contención sólo vale si la ruta afectada queda inaccesible.
3. Exigir resultado, entrada, versión y constancia por los ocho críticos antes de B10. Los supuestos no son evidencia de contención. Bloquear estimaciones con ID, sprint u horas inválidas. Identificar la versión documental vigente.

#### B10 · Arrancar los servicios en Docker

**P0 · ET · 27 h · USD 850 de equipo**

Desarrollo 20 h · QA 5 h · Producto 2 h

Como desarrollador quiero levantar la aplicación desde cero para reproducir un fallo de forma aislada.

- Requiere B09 · Exige D02
- Supuestos D02 · Reglas RN46
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. En un entorno limpio arrancan NGINX, web, API y PostgreSQL con PostGIS. La guía explica cómo preparar datos sintéticos.
2. Al reiniciar la API los datos persisten. Las pruebas distinguen servicio iniciado de servicio listo y no exponen la base al navegador.
3. Verificar separación de NGINX, web, API y base privada. La autorización de cambios sensibles sigue siendo humana.

#### B12 · Ensayar el esquema de datos

**P0 · ET · 24 h · USD 735 de equipo**

Desarrollo 16 h · QA 5 h · Producto 3 h

Como operador técnico quiero migraciones repetibles para poder reconstruir una instalación de prueba.

- Requiere B10 · Exige D02
- Supuestos D02, D08 · Reglas RN46, RN48, RN14, RN15, RN38, RN49, RN10, RN13, RN42
- Revisión S6 F04 · Casos asignados —
- Referencias S1 S02

1. Sobre una base limpia se verifican la extensión espacial, referencias por agencia, versiones y relación inmueble-oferta.
2. Una segunda ejecución no duplica registros. Ante una migración interrumpida se recupera el estado comprobado y se concilian recuentos.
3. Cotejar 20 tablas, 209 campos, 59 relaciones y seis índices parciales. Probar integridad de archivo.revision_origen_id y persistencia del corte de acceso. Preparar el conjunto aislado de PR36 con una revisión histórica aprobada y un borrador. Verificar índice parcial y origen distinto de asociación. Ensayar estado reemplazada y unicidad del borrador durante el relevo. Cotejar el vínculo entre relevo, actividad y sucesora. Probar reconstrucción tras v4.

### R03 · API, roles, CI/CD y trazas

Semanas 5–6 · 120 h · USD 3.687,23 con entorno. Acordar matriz R, O y S y uso anónimo. Dejar constancia de acceso, exclusiones, límites y reversión. Hasta entonces sólo muestra sintética interna. Acordar perfil y RN28 sin habilitar CRM. Delimitar plataforma y clave de conciliación por agencia y autor. Validar Resultado y VistaAgencia. Validar catálogo de comandos, texto significativo y respuesta de relevo.

#### B11 · Separar la API del frontend

**P0 · ET · 26 h · USD 800 de equipo**

Desarrollo 18 h · QA 6 h · Producto 2 h

Como equipo técnico quiero un contrato versionado para evolucionar web y backend de forma independiente.

- Requiere B10 · Exige —
- Supuestos D02, D03 · Reglas RN46, RN47, RN05, RN48, RN13, RN15, RN42
- Revisión S6 F03, F07 · Casos asignados —
- Referencias S1 —

1. Una lectura de prueba recorre NGINX, Next.js y la API por rutas diferenciadas. Se comprueban respuesta válida y error conocido.
2. La web no requiere acceso directo a la base. Si la API no responde, muestra indisponibilidad sin datos simulados.
3. Comprobar el recorrido por NGINX. Una API no disponible no habilita contenido simulado ni expone la base al navegador. Diferenciar respuesta de alta, confirmación y vista activa en OpenAPI. Probar Z01–09. Limitar Resultado a comandos HTTP definidos. Exigir texto significativo. Validar la respuesta condicional de relevo.

#### B13 · Acordar roles y casos de referencia

**P1 · E01 · 12 h · USD 310 de equipo**

Desarrollo 2 h · QA 2 h · Producto 8 h

Como responsable de agencia quiero distribuir atribuciones para saber quién prepara, autoriza, cierra y retira.

- Requiere B09 · Exige D03, D06
- Supuestos D03, D06 · Reglas RN04, RN05, RN06, RN28
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Romero y InmoRural revisan una matriz de acciones por rol. Las decisiones sin resolver siguen denegadas.
2. Quedan tres ejemplos anonimizados de campo, casa y lote, el circuito actual y las personas que validarán las pruebas.
3. Acordar acciones por rol y dos agencias, alcance anónimo, custodio y retiro por conjunto. Sin aval, sólo casos ficticios y privilegios denegados. Documentar custodia de muestras y cambio de perfil de Activa a Activa. Delimitar las excepciones de plataforma, invitación e identidad. P no opera la cartera.

#### B83 · Automatizar entregas y reversión

**P0 · ET · 28 h · USD 870 de equipo**

Desarrollo 20 h · QA 6 h · Producto 2 h

Como responsable de entrega quiero promover la misma imagen comprobada entre entornos.

- Requiere B10, B11, B12 · Exige D02
- Supuestos D02, D12 · Reglas RN46, RN47
- Revisión S6 — · Casos asignados PR33
- Referencias S1 —

1. En CI/CD validar contrato, migración compatible, pruebas y versión de imagen de web, API y trabajador. Tras B75, comprobar también el lote JDM.
2. Una versión deliberadamente defectuosa no recibe tráfico. Volver a la versión sana y comprobar una lectura y una escritura de ensayo.
3. Registrar versión y vuelta a la última entrega sana. Tras incorporar RN08, incluir su manifiesto en la misma verificación.

#### B84 · Limitar conexiones y separar capacidad

**P0 · ET · 27 h · USD 825 de equipo**

Desarrollo 18 h · QA 6 h · Producto 3 h

Como operador quiero preservar bajas y escrituras cuando se saturan las búsquedas.

- Requiere B11, B12 · Exige D02
- Supuestos D02, D08 · Reglas RN46, RN48
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Documentar conexiones máximas al pico de réplicas, incluidas las de transición, reserva de administración y cupos de lectura, escrituras y trabajos.
2. Agotar el cupo de lectura. La cola tiene límite y plazo. Rechazar exceso sin agotar la reserva de escritura. Medir la espera de conexión.
3. Verificar capacidad reservada de escritura y operación. Documentar el pico de conexiones y el margen real sin inventar cupos.

#### B85 · Instrumentar rutas y estado de las réplicas

**P0 · ET · 27 h · USD 825 de equipo**

Desarrollo 18 h · QA 6 h · Producto 3 h

Como equipo de soporte quiero localizar la etapa que origina una demora o un error.

- Requiere B11, B83 · Exige D02
- Supuestos D02, D06 · Reglas RN46, RN47
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. OpenTelemetry correlaciona petición, SQL y trabajo por identificador opaco sin registrar teléfono, token, mensaje o coordenada privada. Separar vida y disponibilidad.
2. Desconectar el exportador. Las operaciones independientes continúan, los búferes tienen límite y una réplica incapaz de usar SQL sale del tráfico que lo requiera.
3. Correlacionar eventos por código opaco. Revisar que diagnóstico y trazas excluyan compradores, mensajes y coordenadas privadas.

### R04 · Clerk, aislamiento y alta

Semanas 7–8 · 117 h · USD 3.617,23 con entorno. Probar dos agencias, Clerk, último responsable y roles. Permitir borrador manual incompleto sin difusión. Reservar los cinco bloques de Agenda. Verificar AC4 y AC5. AC5 y PR02 incluyen degradación de R. B17 requiere custodia. AC4 exige reactivar con control previo y sin cartera. Probar motivos en blanco. Probar vista según perfil e identidad E01_01. AC4 bloquea avisos pendientes durante suspensión con datos simulados.

#### B14 · Configurar dos agencias de ensayo

**P1 · E01 · 20 h · USD 600 de equipo**

Desarrollo 12 h · QA 4 h · Producto 4 h

Como operador de InmoRural quiero dar de alta agencias y sus marcas para preparar el piloto.

- Requiere B12, B13, B84 · Exige D03
- Supuestos D03 · Reglas RN04, RN20, RN05
- Revisión S6 — · Casos asignados —
- Referencias S1 S08

1. Cada agencia tiene identificador, dirección propia, nombre y canal de contacto confirmados. Se acepta igual referencia en agencias diferentes.
2. Una dirección de agencia repetida se rechaza. Repetir la carga no mezcla cartera, contacto ni identidad visual.
3. Preparar nombre, dirección propia y canal institucional de ensayo por agencia. Repetir C-01 en dos agencias sin cruce. Reservar la dedicación diaria indicada en Agenda de S6. Incluir recuperación de A suspendida, sin exponer su marca a P mediante E01_04. P sólo ve la proyección mínima. Rechazar vista ampliada suspendida.

#### B15 · Entrar al panel con Clerk

**P0 · E01 · 29 h · USD 895 de equipo**

Desarrollo 20 h · QA 6 h · Producto 3 h

Como miembro invitado quiero iniciar sesión para trabajar únicamente con una membresía vigente.

- Requiere B11, B14 · Exige D03
- Supuestos D03 · Reglas RN05, RN06
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Con sesión verificable y membresía activa se abre el panel de la agencia asignada. El catálogo público sigue sin pedir cuenta.
2. Una invitación sola, una sesión inválida o la imposibilidad de verificarla impiden el acceso privado.
3. Tras autorización técnica, demostrar que sesión Clerk sin vínculo activo no abre el panel. Probar invitación aceptada pendiente y revocación.

#### B16 · Autorizar en la API por agencia

**P0 · E01 · 27 h · USD 825 de equipo**

Desarrollo 18 h · QA 6 h · Producto 3 h

Como administrador quiero limitar cada acción y revocar permisos para proteger la cartera.

- Requiere B15 · Exige D03
- Supuestos D03, D05 · Reglas RN05, RN15, RN25, RN26, RN06, RN10, RN38
- Revisión S6 F02 · Casos asignados —
- Referencias S1 S16

1. Con la misma referencia en dos agencias, sólo se lee o modifica lo permitido. El soporte requiere asignación explícita.
2. Tras la baja local, la siguiente petición privada se deniega aun con sesión previa. El cambio conserva autor y fecha.
3. Traducir reactivación a activar y denegación a revocar. Rechazar origen incompatible. Revocada exige nueva invitación. Proteger al último R aun con concurrencia. Aplicar perfil con motivo y versión. Proteger al último R incluso ante dos degradaciones. P lee sólo ID, estado y versión. En suspensión limitar a E01_03/04 y ET_01 propios de administración. 400 si el motivo sólo contiene blancos. Validar E01_04 por estado y perfil antes y después de reactivar. Ensayar con aviso simulado el bloqueo de reactivación y el límite de facultades de P. Integrar la baja en R08.

#### B17 · Probar el aislamiento de forma continua

**P0 · E01 · 11 h · USD 320 de equipo**

Desarrollo 6 h · QA 3 h · Producto 2 h

Como responsable de calidad quiero probar las dos agencias con cada entrega para detectar cruces de datos.

- Requiere B16, B84, B85 · Exige —
- Supuestos D03, D06 · Reglas RN05, RN06, RN28, RN31, RN33, RN48
- Revisión S6 — · Casos asignados PR01, PR02, PR34, AC1, AC4, AC5
- Referencias S1 S08, S13, S16

1. La prueba automática compara lectura, escritura y sesión revocada con identidades de ensayo.
2. Probar denegación por agencia y que los caminos de contactos, avisos, importación, portales y video no estén habilitados ni por API ni por tareas. Una fuga detiene la entrega.
3. Verificar PR01 y PR02, dos agencias y último responsable. Repetir AC1 al integrar cada recurso. Cero accesos de CRM o avisos. Reservar la dedicación diaria indicada en Agenda de S6. Sin custodio, alcance y retiro comprobado de las muestras no aceptar. Ejecutar AC5 y PR02. AC4 pierde respuesta, concilia por clave y reactiva con versión tras verificar responsable y permisos. Mantener B operativa. Preparar E01_01 en dos agencias para AC9 de R08.

#### B18 · Crear un inmueble y su primera oferta

**P1 · E02 · 30 h · USD 920 de equipo**

Desarrollo 20 h · QA 6 h · Producto 4 h

Como operador quiero iniciar una ficha manual para registrar un inmueble aunque falten datos.

- Requiere B12, B17 · Exige D04
- Supuestos D04 · Reglas RN07, RN08, RN09, RN13, RN42, RN05
- Revisión S6 — · Casos asignados —
- Referencias S1 S12

1. Se guarda un borrador con agencia, referencia única, tipo y operación explícitos. Al reabrir se distinguen inmueble y oferta.
2. Una referencia ya usada en la agencia produce una alternativa o un error identificable. El borrador no figura en el catálogo.
3. Permitir alta de los seis tipos. Loteo sólo agrupador sin oferta propia. Local y departamento admiten borrador privado. Probar tipo desconocido y prohibición de publicación. Permitir oferta inicialmente sin revisión. Especificar su referencia ocupada y el descarte integrado en R08. Definir respaldo externo por agencia, autor y clave para descarte sin revisión. Resolver persona_id en sesión y cotejarlo con E01_01.

### R05 · Precio, edición, mapa y lotes

Semanas 9–10 · 126 h · USD 3.872,23 con entorno. Comparar medidas equivalentes y moneda compatible. Confirmar acceso exacto sólo con permiso. Cargar cada lote por separado. Separar baja de ubicación de una edición. Preparar umbrales de precisión decimal. Ensayar precios de casa y matriz E03_02. Ejecutar OP-P y validación de precisión contra el primario antes del PUT. Simular nueva entrada y límite de total. Probar conciliación privada de OP_P_ALTA.

#### B20 · Normalizar precios y medidas

**P1 · E02 · 25 h · USD 760 de equipo**

Desarrollo 16 h · QA 5 h · Producto 4 h

Como asesor quiero capturar moneda, base, medidas y financiación para comunicar el mismo valor en todos los canales.

- Requiere B05, B18 · Exige D04
- Supuestos D04 · Reglas RN17, RN19, RN27, RN30, RN32
- Revisión S6 — · Casos asignados —
- Referencias S1 S17

1. 28,5 ha equivalen a 285.000 m². Se distinguen superficie cubierta, terreno y superficie ofrecida. Las cifras ambiguas requieren confirmación.
2. El vendedor elige precio informado o a consultar. Sólo se guarda financiación declarada. Faltantes críticos bloquean aprobación.
3. Conservar el total exacto al filtrar. 15.000 m² a USD 100,01/ha = 150,015. Mostrar 150,02. Por debajo de 0,01 omitir total y mantener unidad. En casa base ha conserva borrador y bloquea difusión. Usar total o consulta según D04 pendiente. Validar el máximo monetario tras redondear sin truncar.

#### B21 · Detectar ediciones simultáneas

**P1 · E02 · 14 h · USD 410 de equipo**

Desarrollo 8 h · QA 4 h · Producto 2 h

Como editor quiero comparar mi versión con la guardada para no pisar el trabajo del equipo.

- Requiere B18 · Exige —
- Supuestos D01, D04 · Reglas RN13, RN15
- Revisión S6 F04 · Casos asignados —
- Referencias S1 —

1. Al guardar dos ediciones de la misma versión sólo la primera modifica la ficha. La otra muestra el conflicto.
2. El segundo editor puede recargar y revisar sus cambios sin publicarlos. La versión confirmada sigue identificable.
3. Dos cambios concurrentes no sustituyen la versión difundida. Corregir precio, zona o fotos obliga a revisar nuevamente. Simular relevo v2 → v3 sin alterar v1. R08 integra E02_12. Distinguir el recibo histórico del estado editable. Usar ejemplo de contrato hasta B29.

#### B22 · Separar punto privado y zona pública

**P1 · E03 · 27 h · USD 830 de equipo**

Desarrollo 18 h · QA 5 h · Producto 4 h

Como operador quiero ubicar el inmueble por paraje o manualmente para mantenerlo localizable aun sin buscador geográfico.

- Requiere B12, B18 · Exige D04
- Supuestos D02, D04 · Reglas RN10, RN11, RN38, RN12, RN42, RN48
- Revisión S6 F03 · Casos asignados —
- Referencias S1 S04

1. Se persisten en PostGIS punto privado y representación pública diferenciados. Al fallar la búsqueda se admite corrección manual.
2. Una zona aproximada sólo entrega la representación autorizada. El centro de localidad nunca habilita por sí solo la llegada exacta.
3. Separar zona de punto privado. Registrar en primario el permiso preciso por agencia, revisión y entrada mediante OP-P. Probar ausencia, vigencia, baja y vencimiento. Diseñar la barrera E02_13 para R08. No mover una entrada respaldada en la misma revisión. Registrar OP_P_ALTA con identidad canónica y conciliar el mismo comando sin ruta pública.

#### B23 · Verificar la entrada real

**P0 · E03 · 19 h · USD 570 de equipo**

Desarrollo 12 h · QA 5 h · Producto 2 h

Como visitante quiero distinguir una referencia aproximada de un acceso válido para organizar la visita.

- Requiere B22, B08 · Exige D04
- Supuestos D02, D04 · Reglas RN12, RN38, RN10
- Revisión S6 — · Casos asignados —
- Referencias S1 S04

1. Sólo un acceso confirmado y autorizado como exacto genera indicaciones. Un cambio de contorno no cambia la entrada.
2. Al reducir la precisión desaparecen el destino exacto, el enlace de navegación y sus coordenadas de la respuesta pública.
3. R confirma entrada. Distinguir 400, 403, 409 y 422. Con el mismo cuerpo y permiso vigente dar 200 sin llegada si está desactivada. Ensayar contrato en R05, barrera en R08 y lecturas en R09. O y S escalan. Probar nueva revisión sin arrastre del permiso.

#### B24 · Revisar el terreno

**P1 · E03 · 25 h · USD 760 de equipo**

Desarrollo 16 h · QA 5 h · Producto 4 h

Como operador quiero confirmar el contorno para diferenciar el predio de la fracción ofrecida.

- Requiere B20, B22 · Exige D04
- Supuestos D04 · Reglas RN11, RN39
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Se conserva la fuente del dibujo y su condición tentativa hasta revisión. El cálculo geométrico no reemplaza la medida comercial.
2. Un polígono dudoso o repetido no duplica el área publicada. Un dibujo en píxeles no se usa como parcela georreferenciada.
3. Preservar fuente y carácter tentativo hasta revisar. El área dibujada no reemplaza la medida comercial.

#### B25 · Cargar un lote individual

**P1 · E03 · 16 h · USD 485 de equipo**

Desarrollo 10 h · QA 3 h · Producto 3 h

Como vendedor quiero identificar el lote y su superficie dentro de un conjunto para evitar anunciar todo el predio.

- Requiere B20, B22 · Exige D04
- Supuestos D04 · Reglas RN09, RN37, RN39
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Dos lotes de un conjunto conservan referencias, medidas y ofertas separadas. Una reserva posterior sólo afectará al lote elegido.
2. Si falta confirmar qué fracción se vende, se bloquea la publicación. No se calcula stock global del loteo.
3. Una referencia y una oferta por lote. La reserva del 7 no modifica el 8. Un plano de conjunto no crea disponibilidad.

### R06 · ZEN y cola transaccional

Semanas 11–12 · 114 h · USD 3.522,23 con entorno. Ensayar RN08 por tipo y agencia con reversión y cola transaccional. La prueba técnica no equivale a la aprobación D12. Ejecutar contrato RN08-S2.1 y verificar cinco controles adicionales. Simular caída con oferta oculta para mostrar. Confirmar que RN08 sólo recibe hechos del tipo. Permisos y fechas quedan fuera del motor. Mantener el relevo y la protección independientes de ZEN. Contrastar RN08 contra el esquema y el código literal.

#### B75 · Empaquetar ZEN en la API y el trabajador

**P0 · ET · 23 h · USD 710 de equipo**

Desarrollo 16 h · QA 5 h · Producto 2 h

Como responsable técnico quiero validar las tablas en cada imagen para evitar diferencias entre réplicas.

- Requiere B10, B11, B17, B83 · Exige D02
- Supuestos D02, D12 · Reglas RN46, RN47
- Revisión S6 — · Casos asignados —
- Referencias S1 S03

1. En la imagen Linux objetivo, API y trabajador cargan el mismo paquete y superan casos conocidos sin red. Se fijan SDK, arquitectura y versiones.
2. Un archivo alterado, nodo no admitido o dependencia nativa ausente frena la nueva versión. Sigue disponible la última versión sana.
3. Comprobar localmente el mismo paquete RN08 en API y trabajador. Mantener RN31 y RN33 sin ejecución.

#### B76 · Aislar y versionar las decisiones

**P0 · ET · 23 h · USD 690 de equipo**

Desarrollo 14 h · QA 5 h · Producto 4 h

Como operador de InmoRural quiero identificar la política aplicada por agencia para poder explicar y revertir un resultado.

- Requiere B75, B12 · Exige —
- Supuestos D03, D12 · Reglas RN05, RN08, RN47, RN09, RN50
- Revisión S6 F01 · Casos asignados —
- Referencias S1 S03, S12

1. Dos agencias con el mismo identificador de oferta usan sus políticas asignadas. Falta de asignación, tipo inválido o salida inesperada bloquean la decisión.
2. Persistir sólo versión, huella y códigos en el comando o aviso. Un reintento confirmado devuelve el mismo resultado sin ejecutar la regla otra vez.
3. Separar error estructural 400, tipo válido no difundible 422 al escribir y dependencia de política no disponible 503. Persistir sólo huella, versión y códigos. Exigir validación de salida y cotejo literal de los códigos, lotes y versiones de ambas agencias.

#### B77 · Modelar mínimos por tipo en RN08

**P0 · E02 · 22 h · USD 670 de equipo**

Desarrollo 14 h · QA 4 h · Producto 4 h

Como responsable quiero saber qué falta según el tipo antes de aprobar una ficha.

- Requiere B20, B24, B76 · Exige D04
- Supuestos D04, D12 · Reglas RN08, RN19, RN39, RN09
- Revisión S6 — · Casos asignados —
- Referencias S1 S03, S12

1. Con ejemplos acordados de campo, casa y lote, la tabla informa el faltante preciso. Un borrador incompleto sigue editable y privado.
2. Los permisos, la zona, la referencia y el precio se verifican por separado. Un resultado conforme jamás publica ni autoriza por sí solo.
3. Validar Entrada y Salida de RN08-S2.1. Z05 pide cubierta aun con foto, Z06 admite texto, Z08 lista fracción y ofrecida, Z09 sólo ofrecida. Ensayar 9 × 2 por agencia.

#### B78 · Ensayar fallas y reversión del paquete

**P0 · ET · 16 h · USD 480 de equipo**

Desarrollo 10 h · QA 4 h · Producto 2 h

Como responsable de calidad quiero demostrar que una falla de decisión no impide retirar una oferta.

- Requiere B77 · Exige —
- Supuestos D12 · Reglas RN08, RN15, RN48
- Revisión S6 — · Casos asignados PR32
- Referencias S1 S03

1. En el adaptador, forzar error, demora y paquete inválido. Las acciones obligatorias se detienen. La ruta de ocultación queda independiente.
2. Restaurar el paquete aprobado anterior, comprobar huellas y repetir casos. Registrar divergencias en modo sombra sin efectos ni entradas privadas.
3. Ante error de RN08, bloquear exhibición dependiente. Probar reversión a lote sano sin impedir ocultar, rechazar o retirar con controles propios. Preparar en adaptador los cuatro escenarios de PR22. Completar con E02_13 en R08.

#### B87 · Reclamar trabajos pendientes en forma atómica

**P0 · ET · 30 h · USD 915 de equipo**

Desarrollo 20 h · QA 7 h · Producto 3 h

Como operador quiero que dos trabajadores no confirmen la misma tarea.

- Requiere B12, B84, B85 · Exige —
- Supuestos D02, D08 · Reglas RN42, RN48
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Usar trabajo como bandeja transaccional. Probar reversión de negocio y tarea juntos. Reclamar con vencimiento y un número de intento creciente.
2. Al vencer la concesión otro trabajador reclama. El anterior no puede confirmar después. Probar reintento acotado y paso a revisión ante efecto incierto.
3. Un único trabajo de copia por intención y revisión. Un intento vencido no confirma. Registrar efecto y comando juntos.

### R07 · Objetos y fotos privadas

Semanas 13–14 · 106 h · USD 3.312,23 con entorno. Usar originales privados y derivados revocables. Una ficha textual autorizada no necesita portada. AC8 y PR36. Diferir sólo la validación pública hasta R09. PR36 usa una aprobada y un único borrador. No crear dos abiertos. Probar evidencia de blancos y origen de foto. No exigir la integración editorial todavía. Separar imagen de respuesta preparada. Conservar origen al probar asociaciones reemplazadas.

#### B86 · Preparar almacenamiento privado de objetos

**P0 · E07 · 29 h · USD 895 de equipo**

Desarrollo 20 h · QA 6 h · Producto 3 h

Como agencia quiero conservar originales separados de las copias aptas para difusión.

- Requiere B17, B18, B83 · Exige D02, D04
- Supuestos D02, D04 · Reglas RN14, RN49
- Revisión S6 — · Casos asignados —
- Referencias S1 S02

1. Probar el adaptador compatible con S3 en ensayo, claves por agencia y revisión, control de tamaño y conciliación de cargas interrumpidas.
2. Un original no se sirve por la ruta pública. Si falta el objeto se informa la falla. Identificar huérfanos y conservar evidencia antes de retirarlos.
3. E07_01 exige X-Revision-Id. Validar borrador, agencia y oferta. Repetir clave y contenido no duplica. Otra revisión con la misma clave da 409. Distinguir revisión de origen y de destino sin alterar la histórica de PR36.

#### B88 · Preparar derivados en segundo plano

**P1 · E07 · 21 h · USD 640 de equipo**

Desarrollo 14 h · QA 5 h · Producto 2 h

Como asesor quiero seguir trabajando mientras se prepara una imagen.

- Requiere B86, B87 · Exige D04
- Supuestos D04, D08 · Reglas RN14, RN34, RN48, RN49
- Revisión S6 — · Casos asignados —
- Referencias S1 S01, S02

1. Procesar la copia privada con concurrencia limitada. Confirmar una única salida técnica por archivo, revisión de origen y encargo. Listo no concede difusión.
2. Revocar entre lectura y confirmación. Revalidar, impedir difusión de la copia, controlar reintentos y mantener disponible el texto permitido.
3. Confirmar sólo el intento vigente, sin baja, de la revisión de origen. Si R revocó en Pendiente, el intento actual y el vencido quedan sin efecto. Una copia y varios destinos de la misma oferta. Verificar ambos permisos al revocar.

#### B26 · Preparar fotos y portada

**P1 · E07 · 26 h · USD 805 de equipo**

Desarrollo 18 h · QA 5 h · Producto 3 h

Como editor quiero ordenar las imágenes autorizadas para elegir la portada de cada oferta.

- Requiere B17, B18, B86, B88, B12 · Exige —
- Supuestos D04 · Reglas RN14, RN19, RN49
- Revisión S6 — · Casos asignados PR36
- Referencias S1 S02

1. Se registra autorización, orden y portada. El panel vuelve a abrir sin fotos y muestra qué falta.
2. Una carga interrumpida identifica los archivos pendientes. Reintentar no duplica imágenes ni sustituye la portada aceptada.
3. Vincular dos revisiones de una oferta al mismo archivo. Rechazar cruce de oferta o agencia. Revocar afecta a ambas. No confundir listo con autorizado. PR36 usa la histórica y el único borrador precargados en B12. Asociar la foto histórica al borrador. PR21 completa en R08 y PR39 en R09. Rechazar evidencia vacía o de blancos en E07_05.

#### B27 · Restringir la descarga de archivos

**P0 · E07 · 30 h · USD 915 de equipo**

Desarrollo 20 h · QA 7 h · Producto 3 h

Como responsable de agencia quiero controlar cada descarga para preservar fotos privadas y ubicaciones.

- Requiere B23, B26, B86 · Exige —
- Supuestos D02, D04 · Reglas RN12, RN38, RN49, RN14
- Revisión S6 — · Casos asignados PR39, AC8
- Referencias S1 S01, S14

1. En R07 verificar en el adaptador la copia depurada, sin original ni archivos ajenos.
2. Revocar y comprobar denegación interna incluso ante resultado tardío. Validar el enlace público en B89 de R09.
3. Comprobar acceso en adaptador y anulación pendiente. PR14 y PR39 verifican descarga anterior mediante E04_03 en R09.

### R08 · Revisión y disponibilidad

Semanas 15–16 · 119 h · USD 3.647,23 con entorno. Demostrar mínimos, aprobación exclusiva de R, reserva no automática, liberación con motivo y cierre compatible documentado con o sin reserva. Probar AC6 y AC9, denegación de la revisión previa y rectificación de venta. PR21, PR22 y AC9 integran las revisiones, orígenes y descarte. B30 y B31 verifican dominio. B28 habilita B29. B29 completa PR21. B32 completa PR22, PR05 y AC9. Verificar PR06 en B30. AC6 releva borrador. PR22 protege con sucesora. AC9 concilia por sesión. Probar OP_P_BAJA, 422 de aprobación y relevo tras v4.

#### B28 · Revisar la vista previa

**P1 · E02 · 28 h · USD 830 de equipo**

Desarrollo 16 h · QA 6 h · Producto 6 h

Como aprobador quiero ver exactamente lo que se difundirá para decidir la publicación.

- Requiere B20, B21, B23, B24, B25, B27, B78, B26 · Exige D04
- Supuestos D04, D12 · Reglas RN08, RN15, RN19, RN14
- Revisión S6 — · Casos asignados PR09, PR23, AC6
- Referencias S1 S07, S13

1. Revisar zona, medidas, precio y base, permisos y fotos aplicables. Aceptar cero fotos en modalidad textual autorizada. No inferir texto ni habilitar sugerencias.
2. Una falta obligatoria o un cambio posterior invalida el visto bueno de esa versión. El contenido vigente no se altera. La previa presenta los faltantes de RN08.
3. Entregar previa con faltantes sin ficha, texto sin foto cuando proceda y bloqueo de casa por ha. La validación no equivale a rechazo editorial. Esta entrega habilita B29 sin esperar PR21 completo.

#### B29 · Publicar una versión aprobada

**P0 · E02 · 28 h · USD 850 de equipo**

Desarrollo 18 h · QA 6 h · Producto 4 h

Como responsable quiero aprobar únicamente la revisión vigente y evitar que mi aprobación levante una ocultación.

- Requiere B01, B28, B77, B87 · Exige D04
- Supuestos D03, D04, D12 · Reglas RN08, RN15, RN42, RN38, RN12, RN10, RN22, RN13, RN32, RN48
- Revisión S6 F04, F05, F07 · Casos asignados PR03, PR21, PR29, PR37
- Referencias S1 S04, S07, S14, S18

1. Con permiso y versión vigente registrar aprobador, fecha y versión. Probar proyección interna de la instantánea. Verificar la consulta pública en B33 de R09.
2. Un borrador posterior o una aprobación concurrente obsoleta no reemplaza lo ya publicado. Una referencia sin confirmar sigue oculta. Reevaluar RN08 al aprobar o mostrar. Rechazar u ocultar sigue posible ante fallo del motor.
3. Completar PR21 con dos revisiones y una foto, autorización, RN08 y barrera de aprobación. Rechazo sin ZEN. Validar evidencia, versión comercial y permiso de precisión. Habilitar B32 sin exigir PR22. HTTP público en R09. Integrar reemplazar_borrador por R en AC6. Verificar máximo RN32 y aprobación tras barrera. AC6 verifica recibo de v3 tras v4 y motivo legible. PR22 prueba rechazo de exacta con barrera al restablecer ZEN.

#### B30 · Reservar y liberar

**P0 · E05 · 25 h · USD 760 de equipo**

Desarrollo 16 h · QA 5 h · Producto 4 h

Como operador o responsable quiero reservar una oferta. Como responsable quiero liberarla con motivo sin alterar su visibilidad.

- Requiere B04, B29 · Exige D05
- Supuestos D01, D05 · Reglas RN05, RN25, RN16, RN48
- Revisión S6 — · Casos asignados PR06
- Referencias S1 S18

1. La reserva confirmada quita la oferta de disponibles y deja un estado mínimo en la proyección interna. B89 verifica su enlace en R09. Para liberar exigir permiso y confirmación.
2. Dos reservas simultáneas dejan un solo cambio. Liberar una oferta oculta no habilita su publicación.
3. Sólo publicada disponible admite reserva por R u O. Ocultar no libera. En oculta reservada, R puede liberar o consumir al cerrar. No retirar con reserva. En R08 comprobar internamente el estado mínimo. PR40 abre el enlace real en R09. Probar PR06 con otra ruta válida. PR05 verifica carrera aquí y se completa en B32. No exigir E02_13 para habilitar B31. Confirmación E05_02 con ID de reserva, código y versión.

#### B31 · Cerrar y reofertar

**P0 · E05 · 25 h · USD 760 de equipo**

Desarrollo 16 h · QA 5 h · Producto 4 h

Como responsable quiero documentar un cierre compatible, con o sin reserva previa, y conservar su historial al reofertar.

- Requiere B03, B04, B30 · Exige D05
- Supuestos D01, D03, D05 · Reglas RN25, RN26, RN27, RN40, RN16
- Revisión S6 — · Casos asignados PR07
- Referencias S1 S15, S18

1. La operación admite sólo su cierre compatible. El importe de venta es privado y opcional. La ausencia de monto sigue identificada.
2. Otro negocio tiene referencia nueva. Conservar venta, importe y fecha previos. En R08 probar en dominio y en R09 abrir ambos enlaces con B89.
3. R prueba venta sin monto, alta posterior, corrección motivada, conflicto de versión y denegación a O. Sin importe en alquiler. Cierre directo respaldado sólo en publicada disponible. Reoferta conserva historial. Probar referencias e historial internamente en R08. PR40 verifica ambos enlaces públicos en R09.

#### B32 · Retirar la publicación

**P0 · E02 · 13 h · USD 390 de equipo**

Desarrollo 8 h · QA 3 h · Producto 2 h

Como editor autorizado quiero retirar una oferta para detener la difusión en los canales propios.

- Requiere B06, B27, B29, B31 · Exige D05
- Supuestos D04, D05, D07 · Reglas RN15, RN16, RN43, RN25, RN38, RN42, RN48, RN10, RN05, RN13
- Revisión S6 F02, F03, F05, F07 · Casos asignados PR04, PR05, PR22, AC9
- Referencias S1 S04, S14, S18

1. Retirar conserva historial e invalida acceso en dominio. Probar las rutas públicas anteriores en B89 de R09.
2. Si el guardado es incierto se informa pendiente, se bloquea el reenvío y se consulta el estado antes de repetir.
3. Retirar o proteger sin ZEN. Resolver la reserva antes de retirar. Probar descarte sin revisión y con borrador, registro externo y clave única. Completar PR22 y liberación en Oculta de PR05. Cerrar R08 con PR21 y PR22. HTTP en B89. OP-P baja con sucesora enviada prevalece. AC9 obtiene persona_id por E01_01 y concilia el resultado completo. Ejecutar OP_P_BAJA en suspensión con R activo. Reconciliar antes de reactivar. Verificar 422 bajo barrera y motivo invisible 400.

### R09 · Catálogo y QR por referencia

Semanas 17–18 · 108 h · USD 3.337,23 con entorno. Comprobar visibilidad por estado, filtros y QR. Mantener referencia sin redirigir una baja ni emitir nueva impresión comercial. Cerrar lecturas públicas de B27, B29 y B32 en PR03/04/08/14/39/40. B33 y B89 cierran PR03, PR04, PR08, PR14, PR39 y PR40, incluidos B30 y B31. Probar baja y expiración del permiso preciso, QR y aislamiento tras suspensión. PR08 verifica sólo entrega pública. PR11 prueba límite monetario. PR03 valida reapertura tras baja. PR11 prueba mostrar con exceso.

#### B33 · Abrir una ficha con marca propia

**P1 · E04 · 28 h · USD 850 de equipo**

Desarrollo 18 h · QA 6 h · Producto 4 h

Como comprador quiero abrir el enlace sin cuenta para consultar el inmueble correcto desde mi teléfono.

- Requiere B14, B29, B30, B31, B32 · Exige D05
- Supuestos D03, D04, D05 · Reglas RN14, RN16, RN19, RN20, RN15, RN38, RN21, RN10, RN05, RN32
- Revisión S6 F02, F05 · Casos asignados PR08, PR14
- Referencias S1 S14

1. Muestra marca, estado, precio con unidad, medidas, financiación informada, fotos y zona permitida. Consultar incluye la referencia y el contacto de la agencia.
2. Un enlace reservado informa la reserva y uno retirado sólo la baja. Ninguno expone precio de cierre, coordenadas privadas ni otra oferta.
3. Completar PR03, PR04 y PR08 sobre E04_01/02. Contrastar versión, protección, reserva, cierre, 404 oculta y 410 retirada. Cerrar la lectura pública de reservas, cierres y reofertas de B30/B31 con PR40 en B89. Comprobar corte al vencer o revocar precisión y continuidad de B tras suspensión de A. PR08 sólo consulta catálogo, QR, ficha y descarga pública. Verificar corte con sucesora enviada. PR03 comprueba baja en suspensión y aislamiento tras reactivar. PR11 excluye una oferta heredada con exceso.

#### B34 · Filtrar el catálogo

**P1 · E04 · 28 h · USD 850 de equipo**

Desarrollo 18 h · QA 6 h · Producto 4 h

Como comprador quiero buscar por tipo, operación, zona, superficie y presupuesto para encontrar opciones comparables.

- Requiere B05, B20, B29, B30, B31, B32 · Exige —
- Supuestos D04 · Reglas RN17, RN30, RN32, RN15
- Revisión S6 F05 · Casos asignados PR11
- Referencias S1 S17

1. «Más de 30 ha» excluye 30 y «hasta 30 ha» lo incluye. USD 100.000 incluye el campo de 50 ha a USD 2.000/ha.
2. Un máximo numérico excluye precios incomparables. Si la selección desaparece al filtrar, no se puede compartir desde la selección anterior.
3. 400 ante tope sin moneda, superficie sin clase, rango invertido o exclusivo sin mínimo. Probar doble tope y sin conversión. Excluir casas por ha. Filtrar casas por total sólo con precio total informado. Mantener paridad de resultados. En PR11 excluir total fuera de rango sin alterar la comparación exacta. Incluir E02_13 en PR11. Mostrar dato heredado fuera de rango da 422 sin exposición.

#### B35 · Alternar entre mapa y lista

**P1 · E04 · 20 h · USD 620 de equipo**

Desarrollo 14 h · QA 4 h · Producto 2 h

Como visitante quiero ver el mismo conjunto en mapa y lista para continuar la búsqueda si falla el mapa.

- Requiere B22, B23, B34 · Exige —
- Supuestos D04 · Reglas RN10, RN12, RN17
- Revisión S6 — · Casos asignados PR24
- Referencias S1 S17

1. Cambiar de vista conserva filtros y referencias. El mapa sólo sitúa resultados con geometría pública y explica cualquier omisión.
2. Si falla el proveedor cartográfico, la lista confirmada y la ficha siguen accesibles. Si los datos fallan se informa indisponibilidad.
3. Conservar filtros entre mapa y lista. Nunca ubicar por acceso privado. Si falla el mapa mantener lista con datos fiables.

#### B36 · Conservar QR e impresión existentes

**P1 · E04 · 11 h · USD 320 de equipo**

Desarrollo 6 h · QA 3 h · Producto 2 h

Como interesado quiero abrir una referencia impresa para comprobar si sigue disponible.

- Requiere B33 · Exige D05
- Supuestos D05 · Reglas RN16, RN21
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. El QR de ficha existente abre su oferta. La impresión desde el navegador sólo usa información pública autorizada.
2. Tras un retiro, el QR antiguo informa la baja y se impide generar una nueva impresión comercial. No se genera un PDF nuevo.
3. Impresión de navegador sólo desde oferta elegible. El QR no redirige a la reoferta. Una retirada bloquea una impresión comercial nueva.

#### B89 · Demostrar acceso puntual y vigencia del QR

**P0 · E04 · 21 h · USD 640 de equipo**

Desarrollo 14 h · QA 5 h · Producto 2 h

Como visitante quiero abrir una ficha sin descargar la cartera completa.

- Requiere B33, B36, B84, B85, B30, B31 · Exige —
- Supuestos D05 · Reglas RN13, RN21, RN23, RN14, RN15, RN49, RN16, RN10
- Revisión S6 — · Casos asignados PR40
- Referencias S1 S14

1. Obtener agencia y referencia por clave existente. Comparar planes, bytes y filas con dos tamaños de inventario. La lectura no agrega otras ofertas.
2. Repetir con oculta, retirada, reservada y cerrada. Comprobar 404, 410 neutro o antecedente mínimo según corresponda. No devolver fotos revocadas.
3. Cerrar pruebas públicas diferidas de B27, B29 y B32 mediante PR03/04/08/14/39/40. Conservar enlaces previos y evidencia de descarga tras revocar. Repetir en B57. Adjuntar PR40 con 410 retirado, 404 oculto, estados mínimos y reoferta. Incluir PR08 y repetir en B57. Completar PR08 con descarga E04_03. Posponer la preparación comercial a R10.

### R10 · PostGIS, cupos y respuesta

Semanas 19–20 · 111 h · USD 3.452,23 con entorno. Demostrar mapa, límites y vigencia entre dos dispositivos. Copiar o cancelar sin destinatario ni canal externo. AC7, texto y enlace obligatorios. Cronometrar hasta E04_06 sin enviar. Revalidar después de habilitar y comprobar paridad con casas. PR10 comprueba la versión comercial, cambios privados y caducidad al copiar. PR10 distingue baja, expiración y reintento del alta. PR10 compara el texto habilitado y los límites. AC7 prepara los dos estados.

#### B90 · Validar índices, paginado y costo espacial

**P0 · E04 · 32 h · USD 985 de equipo**

Desarrollo 22 h · QA 7 h · Producto 3 h

Como asesor quiero navegar por zonas sin descargar todos los inmuebles.

- Requiere B34, B35, B84 · Exige —
- Supuestos D04 · Reglas RN10, RN17, RN32
- Revisión S6 — · Casos asignados PR41, PR42
- Referencias S1 —

1. Probar GiST sobre geometría pública y consulta de ventana con ST_Intersects. Registrar planes y tiempos con agencias desiguales y filtros rurales.
2. Con datos estables, página de 25 y límite de 100 sin huecos ni repetidos. Cursor ajeno o filtros alterados dan 400. Descartar respuestas de movimientos anteriores.
3. Filtrar geometría pública y comparar superficie y precio antes de redondear. Mantener paginación coherente sin exponer el punto privado. Contrastar precio total, consulta y exclusión de casa por ha en ambos recorridos. Repetir frontera de importe en lista y mapa.

#### B91 · Controlar presión por agencia y ruta

**P0 · ET · 27 h · USD 825 de equipo**

Desarrollo 18 h · QA 6 h · Producto 3 h

Como responsable quiero que la actividad de otra agencia no impida retirar una oferta.

- Requiere B17, B84, B89, B90 · Exige —
- Supuestos D02, D08 · Reglas RN05, RN46, RN47
- Revisión S6 — · Casos asignados PR43
- Referencias S1 S09

1. Limitar solicitudes y tareas caras por agencia y operación en la API. Usar NGINX para control grueso. Una cuota superada produce 429 y referencia de reintento.
2. Saturar mapas y cargas en A. Probar consultas y baja en B y retiro en A con capacidad separada. Una dependencia obligatoria caída da 503.
3. Una agencia saturada no agota el margen para bloquear una oferta ni impide operar a la otra. Conservar evidencia del ensayo.

#### B37 · Armar la respuesta

**P1 · E04 · 27 h · USD 830 de equipo**

Desarrollo 18 h · QA 5 h · Producto 4 h

Como vendedor quiero comprobar texto y enlace para preparar una respuesta sin destinatario ni envío.

- Requiere B07, B33, B34 · Exige D05
- Supuestos D06, D05, D10 · Reglas RN01, RN20, RN22, RN24, RN23, RN48
- Revisión S6 F08 · Casos asignados —
- Referencias S1 S10, S11

1. La vista previa incluye referencia, operación, estado, precio con unidad, zona permitida y enlace. Revisar y copiar o cancelar. Sólo se puede adaptar el saludo genérico de forma local.
2. No aceptar pedidos ni destinatarios. Copiar sólo texto y enlace vigentes tras B38. Cancelar no genera actividad de contacto. Sin apertura de canales ni envío.
3. Vista previa completa con texto y url. El saludo de catálogo es sólo local y queda fuera del cuerpo y de las trazas. El 201 no detiene el reloj. Caducar también una respuesta ya habilitada. Releer nunca entrega contenido previo tras invalidación. Capturar version_comercial y revisión pública. Un cambio de borrador aislado conserva la respuesta. 201 sólo preparada. Repetir la clave tras invalidación da 409 sin material. Texto significativo de hasta 2.000 caracteres. Definir proyección reproducible sin guardar datos del comprador.

#### B38 · Comprobar vigencia al salir

**P0 · E04 · 25 h · USD 755 de equipo**

Desarrollo 16 h · QA 6 h · Producto 3 h

Como vendedor quiero verificar la oferta antes de copiar para descartar una respuesta desactualizada.

- Requiere B30, B31, B32, B37, B89, B91 · Exige —
- Supuestos D05, D10 · Reglas RN16, RN23, RN24, RN01, RN48, RN10, RN22
- Revisión S6 F06, F08 · Casos asignados PR10, AC2, AC7
- Referencias S1 S10, S11, S13

1. Reservar, retirar o cambiar el precio desde el segundo teléfono. Antes de copiar se rechaza la versión anterior. La apertura de WhatsApp está fuera del ensayo.
2. Si los datos no se pueden verificar, detener. Cambio de versión comercial exige nueva revisión. No generar entrega, contacto ni seguimiento. Rechazar todo pedido recibido por una vía excluida.
3. Releer antes de recuperar o copiar. PR10 usa versión 12, comercial 7 y borrador sin cambio público. Cambio comercial, de derechos, estado o precisión invalida. GET 200 caducada y copia 409 aun con clave anterior, sin material. Cancelar sin contenido. Medir hasta la primera habilitación correcta. PR10 separa vencimiento, baja OP-P y pérdida del 201. Verificar ET_01 y ambas claves. PR10 compara texto y URL exactos, alta con clave nueva y extremos 2.000 y 2.001. Conservar los dos estados iniciales de AC7 para PR46.

### R11 · Prueba comercial y restauración

Semanas 21–22 · 110 h · USD 3.387,23 con entorno. Probar tres ejemplos, comparar RN08 en sombra, medir restauración y preparar guía por canal. No atribuir resultados a la muestra final. Comparar lotes de las 18 filas con candidata y agencia. Preparar bitácora y protocolo de retorno sin sustituir D10. Revalidar canal, precisión y respuestas al pasar al circuito manual. Preparar restauración anterior a baja y descarte. Preparar las pruebas de restauración con los registros posteriores.

#### B39 · Demostrar el circuito comercial

**P1 · E04 · 22 h · USD 645 de equipo**

Desarrollo 12 h · QA 5 h · Producto 5 h

Como responsable de Romero quiero probar un campo, una casa y un lote para revisar el flujo de punta a punta.

- Requiere B35, B36, B38, B90 · Exige —
- Supuestos D05, D10 · Reglas RN01, RN02, RN23
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. En dos teléfonos de ensayo se recorre alta, aprobación, búsqueda, respuesta y reserva con tres casos anónimos y dos agencias.
2. Tras retirar, se reabre el enlace y se prueba la descarga anterior. Cualquier filtración o estado incorrecto bloquea la aceptación.
3. Recorrer campo, casa y lote individual en dos teléfonos. Los tres ejemplos no cuentan automáticamente como los doce pares de B63.

#### B81 · Revalidar trabajos y cambios de versión

**P0 · ET · 18 h · USD 550 de equipo**

Desarrollo 12 h · QA 4 h · Producto 2 h

Como responsable del piloto quiero revalidar trabajos y cambios de versión para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B78, B87, B88 · Exige —
- Supuestos D08, D12 · Reglas RN08, RN23, RN48, RN49
- Revisión S6 — · Casos asignados —
- Referencias S1 S01

1. Congelar una copia, revocar el permiso o cambiar la versión y reanudar. El intento antiguo no confirma. Una decisión RN08 anterior no habilita una nueva revisión.
2. Probar caída de ZEN y vuelta atrás. Se bloquea sólo la acción dependiente. Retirar, ocultar y reservar siguen disponibles al integrar el circuito en B55 y B57.
3. Simular revocación de pendiente y vencer la concesión. Tanto el intento demorado como el sustituido deben fallar. Al revertir RN08 no usar una decisión vieja.

#### B82 · Comparar resultados en modo sombra

**P0 · ET · 15 h · USD 460 de equipo**

Desarrollo 10 h · QA 3 h · Producto 2 h

Como responsable del piloto quiero comparar resultados en modo sombra para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B81, B29 · Exige —
- Supuestos D04, D12 · Reglas RN08, RN42, RN47
- Revisión S6 — · Casos asignados PR20, PR30
- Referencias S1 S03

1. Contrastar los faltantes de RN08 con los casos acordados por agencia, tipo y versión, sin publicar ni generar avisos. Registrar discrepancias y duración.
2. Clasificar y resolver cada discrepancia bloqueante y entregar evidencia para D12. Las pruebas integradas se repiten en B55 y B57.
3. Comparar las 18 filas con el lote asignado y la candidata. API y trabajador deben coincidir. Sombra sin escrituras comerciales. Toda diferencia bloquea B59.

#### B48 · Recuperar tareas sin repetir efectos

**P0 · ET · 16 h · USD 480 de equipo**

Desarrollo 10 h · QA 4 h · Producto 2 h

Como responsable del piloto quiero recuperar tareas sin repetir efectos para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B87, B88, B81 · Exige —
- Supuestos D08 · Reglas RN48
- Revisión S6 — · Casos asignados PR38
- Referencias S1 —

1. Interrumpir, expirar y reclamar dos veces una copia. Sólo queda un efecto válido por clave y ningún intento vencido confirma.
2. Agotados los reintentos, la tarea queda visible para conciliación y no se informa éxito. No se envían mensajes automáticos.
3. Reclamar tras vencimiento y conservar un solo efecto válido. Dejar a conciliación los resultados inciertos, sin crear otra intención.

#### B54 · Restaurar base y archivos

**P0 · ET · 29 h · USD 895 de equipo**

Desarrollo 20 h · QA 6 h · Producto 3 h

Como operador técnico quiero recuperar una copia en aislamiento para medir la pérdida real antes del piloto.

- Requiere B12, B27, B31, B48, B86, B87 · Exige D08
- Supuestos D08 · Reglas RN48, RN49
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Se restauran base, versiones de objetos y permisos. Se cotejan conteos, importes, referencias y archivos privados por agencia.
2. Se anotan punto recuperado, duración y faltantes. Una diferencia sin explicar o una meta incumplida impide usar datos reales.
3. Acordar umbrales antes de aceptar el ensayo. Restaurar base y versiones de objetos aisladas. Medir pérdida y tiempo, cotejar permisos y diferencias.

#### B60a · Preparar guía y planilla de control

**P1 · E09 · 10 h · USD 300 de equipo**

Desarrollo 6 h · QA 2 h · Producto 2 h

Como responsable del piloto quiero preparar guía y planilla de control para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B39, B48 · Exige D07
- Supuestos D07, D08 · Reglas RN03, RN43, RN45
- Revisión S6 — · Casos asignados —
- Referencias S1 —

1. Acordar con D07 quién conserva la planilla, verifica cada canal externo y documenta la baja. Identificar responsable y tiempo de revisión.
2. Sin responsable no se usa el canal. Preparar registro de tiempos, soporte y vuelta atrás.
3. Fijar fuente y por cada canal titular, suplente, plazo, horario, escalamiento y constancia de baja. Bloquear el canal sin responsable.

### R12 · Fallas, alertas y recuperación

Semanas 23–24 · 111 h · USD 3.422,23 con entorno. Recuperar datos, objetos, trabajos, permisos y reglas. Si faltan objetivos D08 ratificados o hay divergencia no aceptar B94. B92 precede a B93. Adjuntar ficha D02 y resultados D08. PR46 sólo mide recuperación. Asociar B94 a la versión revisada. B94 concilia permisos revocados, expirados y respaldos de descarte antes de reabrir. PR46 exige OP-D con folio, comando y actividad. PR46 repite AC7 tras recuperar y documenta la denegación de copias.

#### B55 · Simular fallos parciales

**P0 · ET · 29 h · USD 870 de equipo**

Desarrollo 18 h · QA 7 h · Producto 4 h

Como operador quiero distinguir un fallo de un guardado incierto para no repetir una venta.

- Requiere B11, B15, B35, B38, B48, B82, B84, B85, B91 · Exige D08
- Supuestos D08 · Reglas RN16, RN47, RN48
- Revisión S6 — · Casos asignados PR35
- Referencias S1 —

1. En pruebas se interrumpe mapa, autenticación, API y respuesta de escritura. La lista sólo sigue si dispone de datos comprobables.
2. Los registros correlacionan la petición sin datos privados. Se avisa al responsable y se concilia antes de reintentar un resultado incierto. Una falla de ZEN sólo detiene las decisiones que lo necesitan.
3. Cronometrar retorno manual y recuperación. Una reserva incierta se consulta por ET_01 antes de repetir con igual clave. Sin confirmación no ofrecer.

#### B92 · Crear paneles y alertas operativas

**P0 · ET · 24 h · USD 730 de equipo**

Desarrollo 16 h · QA 6 h · Producto 2 h

Como guardia quiero detectar y diagnosticar demoras sin leer datos de clientes.

- Requiere B48, B55, B85, B87 · Exige —
- Supuestos D02, D06, D08 · Reglas RN03, RN47, RN48, RN46
- Revisión S6 — · Casos asignados PR44
- Referencias S1 S09

1. Con Prometheus y Grafana visualizar p95, p99, errores, espera del pool, profundidad y edad de cola, intentos, retraso de réplica si existe y versión de ZEN.
2. Provocar demora y fallo de exportación. Adjuntar alerta con responsable, procedimiento, tiempos y evidencia de normalización. Excluir datos personales y etiquetas ilimitadas.
3. Adjuntar ficha de carga D02 para B93 con umbrales por ruta, canal, guardia y evidencia. Medir p50/p95/p99, CPU, errores, espera, filas, bytes, edad, intentos, pérdida de concesión y última restauración.

#### B93 · Ensayar saturación y recuperación de colas

**P0 · ET · 30 h · USD 915 de equipo**

Desarrollo 20 h · QA 7 h · Producto 3 h

Como responsable del piloto quiero ensayar saturación y recuperación de colas para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B48, B55, B87, B88, B91, B92 · Exige D02
- Supuestos D07, D08, D02 · Reglas RN43, RN48, RN49, RN46
- Revisión S6 — · Casos asignados PR45
- Referencias S1 S01, S09

1. Saturar con imágenes sintéticas de dos agencias, pausar un consumidor y reanudar tras el vencimiento. Un intento antiguo no confirma. Verificar una copia válida por clave.
2. Forzar respuesta incierta del almacén y conciliar antes de repetir. Verificar que una revocación impide servir la copia y que siguen funcionando retiros y operaciones de la otra agencia.
3. Exigir ficha de carga D02 aprobada antes de medir. Probar aislamiento de cupos, latencia de baja en A, lectura de B, 429/503, reintentos con límite y recuperación de cola. Sin límites registrar pendiente.

#### B94 · Verificar una recuperación integral del piloto

**P0 · ET · 28 h · USD 850 de equipo**

Desarrollo 18 h · QA 6 h · Producto 4 h

Como titular quiero comprobar que datos, objetos y decisiones pertenecen a la misma versión recuperada.

- Requiere B54, B78, B82, B92, B93 · Exige D08
- Supuestos D08, D12 · Reglas RN47, RN48, RN49, RN10, RN42, RN23
- Revisión S6 F03, F06 · Casos asignados PR46
- Referencias S1 S04, S05

1. Sobre la restauración de ensayo de B54, recuperar manifiesto JDM, conciliar trabajos y comprobar permisos, imágenes, referencias y versiones por agencia.
2. Verificar ausencia de datos obsoletos sin caché, medir puntos y tiempos de recuperación y registrar faltantes. Cualquier diferencia sin explicar bloquea B57.
3. Medir contra tres límites D08 y conciliar copias, cola y versión RN08, revocaciones y barreras de ubicación con el registro posterior al respaldo. Ante duda mantener aislamiento y bloquear B57. PR46 sólo acredita recuperación. Asociar resultado y D08 a la misma versión de B59. Restituir y conciliar también bajas y vencimientos de permiso_precision antes de reabrir. PR46 coteja OP-D con folio, clave, comando y una actividad sin publicación ficticia. Toda discrepancia bloquea B57. Repetir AC7 con E04_05 y E04_06 tras restaurar. Adjuntar constancias de caducidad y copias denegadas por estado inicial.

### R13 · Transición, regresión y permiso

Semanas 25–26 · 116 h · USD 3.552,23 con entorno. B56, B60b, B57 y B59 en orden. Verificar D08 y D12 para B59. Acordar D10 antes de las dos firmas D17. B61 confirma el permiso real. Exigir 43 pruebas de la misma candidata y dos conformidades D17. Exigir Actas por versión y ambos lotes. Ratificar turnos y D10. No inferir firmas. B57 filtra por ambas participaciones y repite los casos ampliados. D10 fija la cronología antes de D17. Repetir los controles S5 y cotejar D17 sin referencias invisibles. B57 coteja S6, RN08 y PR46. Antes de B61 comprobar folios distinguibles.

#### B56 · Ensayar la transición del inventario

**P1 · E02 · 25 h · USD 760 de equipo**

Desarrollo 16 h · QA 5 h · Producto 4 h

Como responsable del piloto quiero ensayar la transición del inventario para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B01, B29, B39, B54 · Exige —
- Supuestos D01, D07 · Reglas RN15, RN45
- Revisión S6 — · Casos asignados —
- Referencias S1 S08

1. Conciliar en aislamiento las once referencias, sus fuentes, importes, permisos, fotos, estados y responsables con la planilla. No migrar personas ni búsquedas.
2. Probar vuelta a la fuente anterior, mantener ocultas las dudas y registrar las bajas para impedir reactivar retiradas.
3. Conciliar once referencias con la fuente verificada y preservar bajas. No copiar datos de compradores. Producir el inventario de prueba para B60b. Reservar la dedicación diaria indicada en Agenda de S6.

#### B60b · Ensayar operación y vuelta al circuito manual

**P1 · E09 · 12 h · USD 370 de equipo**

Desarrollo 8 h · QA 2 h · Producto 2 h

Como responsable del piloto quiero ensayar operación y vuelta al circuito manual para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B56, B60a · Exige D07
- Supuestos D07, D08, D17 · Reglas RN03, RN43, RN45
- Revisión S6 — · Casos asignados AC3
- Referencias S1 S08

1. Un operador repite alta, cambio y baja en ensayo. Anotar tiempos separados de Romero y InmoRural y constancia de los canales externos aplicables.
2. Verificar escalamiento, horario y retorno al proceso manual. Sin constancia, dejar pendiente. No conectar portales.
3. Tras B56 repetir alta, cambio, baja y retorno en dos canales simulados. Un comprobante faltante queda pendiente. Adjuntar AC3 antes de B57. Reservar la dedicación diaria indicada en Agenda de S6. AC3 acredita sólo once referencias, dos canales y vuelta manual.

#### B57 · Regresión del piloto de respuestas

**P0 · ET · 29 h · USD 870 de equipo**

Desarrollo 18 h · QA 7 h · Producto 4 h

Como responsable del piloto quiero regresión del piloto de respuestas para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B17, B39, B48, B54, B55, B82, B92, B93, B94, B60b, B89 · Exige —
- Supuestos D07, D08, D12, D17 · Reglas RN47, RN48, RN50, RN49, RN02, RN08, RN13, RN23, RN22
- Revisión S6 N06, S5-A01, F01, F02, F04, F06, F08, F09 · Casos asignados —
- Referencias S1 S05, S13, S19

1. Repetir los ocho críticos, los criterios aplicables de A01–A10 y las 43 comprobaciones del piloto, incluida AC3 tras B60b, con dos agencias y dos teléfonos.
2. Bloquear precio incorrecto, retiro obsoleto, exposición privada, falta de aislamiento, reintentos duplicados y caminos diferidos accesibles. No declarar aprobados A11–A14.
3. Misma candidata en los ocho críticos, A01–A10, 43 casos con AC3 y 18 evaluaciones RN08. Exigir B94 conciliado y evidencia de las 49 operaciones. Bloquear diferencias. Adjuntar resultados PR40, AC5, PR22 y PR10 ampliados. AC3 sólo prueba retorno manual. Diferenciar comprobaciones del libro y de disponibilidad. Repetir PR21, PR05 y PR06. Filtrar por participación funcional o API y cubrir AC1 por separado. Repetir AC6, AC9 con E01, PR08, PR10, PR11, PR22 y PR46. Adjuntar pruebas de folios S5. Sumar F01–09, N06 y S5-A01. Comprobar 270 controles locales, PR46 completo y fuente S6. Exigir JSON válido y coincidencia literal de lotes y códigos.

#### B59 · Aceptar la candidata del piloto acotado

**P0 · ET · 31 h · USD 940 de equipo**

Desarrollo 20 h · QA 7 h · Producto 4 h

Como responsable de calidad quiero cerrar incidencias y repetir el ensayo para decidir si se habilita el piloto.

- Requiere B56, B57, B82, B94 · Exige D08, D12
- Supuestos D08, D12, D17 · Reglas RN08, RN47, RN48, RN50, RN49
- Revisión S6 S5-A01, F01 · Casos asignados —
- Referencias S1 S05, S20

1. Repetir tras el último cambio en la versión candidata. Cada defecto bloqueante está corregido o aislado y verificado. Adjuntar evidencia B57, mismos lotes por réplica y retorno probado.
2. Si quedan fallos críticos, la versión no se habilita aunque finalice el sprint. Se identifica quién puede detenerla y cómo revertirla. Comprobar D12 y que cada réplica use el mismo lote. Ensayar la vuelta atrás.
3. Acta única por candidata con B57/B94 y retorno B60b. Conciliar D08 y lote D12 por agencia en API y trabajador. Cambiar candidata invalida el cierre anterior. Cotejar Actas D12 y B59 contra versión y ambos lotes. Cualquier diferencia exige regresión y actas nuevas. Verificar expediente, versión y claves de las actas disponibles antes de firmar. Revisar cinco folios y contraste literal de versión y lotes del manifiesto.

#### B61 · Autorizar el ensayo con Romero

**P1 · ET · 19 h · USD 555 de equipo**

Desarrollo 10 h · QA 4 h · Producto 5 h

Como responsable de producto quiero acordar las pruebas para comparar el nuevo flujo con el actual.

- Requiere B39, B56, B59, B60b, B94 · Exige D08, D10, D17
- Supuestos D08, D10, D17 · Reglas RN02, RN03, RN47, RN50, RN08
- Revisión S6 N06, S5-A01, F01 · Casos asignados —
- Referencias S1 S05, S06, S08

1. Antes de la firma D17, dejar en D10 los doce casos anónimos, cuatro por tipo, los criterios, orden y cronometraje. Antes del inicio comprobar versión, soporte, guía y autorización.
2. Sin autorización expresa de alcance y soporte, detener. Prohibir datos de contactos y envíos reales. El piloto no equivale a una autorización de tráfico.
3. Exigir soporte y fechas, D10 cerrado antes de firmar, B59 y B60b aceptados y dos referencias D17 de Romero y titular para la candidata vigente. Sin ellas no iniciar B63. Cotejar las cinco filas de Actas y dos firmas normalizadas distintas. Definir jornadas y horas en D10 antes de las firmas. Revisar disponibilidad. Acordar en D10 el reloj local, segundos y orden entre rondas antes de D17. Rechazar firmas invisibles o equivalentes, incluso si coinciden entre hojas. Controlar firmas distinguibles y cotejar resultados originales por agencia. Detener ante diferencia real.

### R14 · Prueba con Romero

Semanas 27–28 · 43 h · USD 1.277,23 con entorno. Sólo tras B61. Comparar doce pares en diez días hábiles y evaluar B64 tras el corte. Si faltan pares, documentar y extender o interrumpir. Conservar el décimo día completo y analizar B64 después del corte. Verificar jornadas y tiempos antes de B64. Sin respaldo ampliar o interrumpir. Validar todos los fines previos por caso. Si hay inversión o solape, corregir antes de B64. Cotejar claves normalizadas y motivos antes de evaluar. Verificar evidencia visible, jornadas y motivación de cada repetición.

#### B63 · Comparar doce respuestas

**P1 · E04 · 25 h · USD 710 de equipo**

Desarrollo 12 h · QA 7 h · Producto 6 h

Como responsable de Romero quiero comparar resultados equivalentes para comprobar el ahorro de tiempo.

- Requiere B61 · Exige D10
- Supuestos D06, D05, D10, D17 · Reglas RN01, RN02, RN03, RN47, RN50
- Revisión S6 N06, S5-A01 · Casos asignados —
- Referencias S1 S06, S08, S10

1. Comparar doce pares durante diez días hábiles. Registrar inicio, fin, fallos, repeticiones, tiempo de ambos equipos e incidentes por cada intento sin datos de clientes.
2. Calcular medianas sobre los mismos pares válidos. Si faltan, registrar exclusiones y extender sin borrar intentos. Sin evidencia suficiente, B64 queda pendiente.
3. Doce códigos únicos, cuatro por tipo y alternancia. Durante diez días hábiles registrar ambos métodos por intento, tiempos positivos, referencias, errores y minutos incluso fallidos. Un incidente crítico detiene la prueba. Jornadas distintas con evidencia. Registrar fecha, inicio y fin. Comprobar segundos y referencias normalizadas, sustituciones y repeticiones. Por código, comparar inicio con todos los fines previos. Una inversión o un solape invalida. Admitir igualdad. Verificar Casos T y Jornadas J. Exigir constancia y motivos con contenido real. Rechazar folios ajenos al formato S6 y constancias o motivos sin letra ni cifra admitida.

#### B64 · Decidir la continuidad

**P1 · E09 · 18 h · USD 510 de equipo**

Desarrollo 8 h · QA 4 h · Producto 6 h

Como responsable de producto quiero conocer el costo y la disposición a pagar para decidir si conviene ampliar el servicio.

- Requiere B63, B60b · Exige D10
- Supuestos D06, D07, D10 · Reglas RN02, RN03, RN41, RN47, RN50
- Revisión S6 N06, S5-A01 · Casos asignados —
- Referencias S1 S06, S08

1. Tras el cierre de los diez días y de la muestra, comparar mediana, fallos y minutos activos totales por equipo. Registrar disposición de pago separada para alta, abono y soporte.
2. Se registra avanzar, ajustar o detener, con evidencia y responsable. Una opinión favorable sola no habilita producción.
3. Con B63 aceptado, cotejar intentos, doce pares y días. Anotar por separado alta, abono y soporte. Decidir con Romero después del corte. Sin evidencia suficiente diferir el dictamen. Verificar al menos diez días hábiles completos coincidentes con la bitácora y las fechas de los intentos. Sin evidencia no decidir favorablemente. Bloquear si hay cronología inválida. Cotejar Y32, Y33, Y35, Y45 y Y47–Y50. No evaluar ante colisión de claves, evidencia vacía o firmas sin cotejo. Revisar exclusiones y actas vigentes antes de decidir. Sin evidencia suficiente no concluir.

### Secuencia de entrega dentro de R08

Fuente Mermaid · Gráfico

```mermaid
flowchart LR
  A["B28 · Previa"] --> B["B29 · Aprobar"]
  B --> M["B30 y B31"]
  M --> C["B32 · Visibilidad"]
  B --> D["PR21 · Foto"]
  C --> E["PR22 · PR05 · AC9"]
  D --> F["Cerrar R08"]
  E --> F
  F --> G["B57 · Repetir"]
```

Participación por prueba · Tareas de S5 · Antecedentes H01 a H09.

### Verificación adicional de S6

N06 y S5-A01 son los dos cierres parciales de la auditoría anterior. A01 en Cierre-S6 y en Hallazgos designa S5-A01. F01–F09 son las nueve observaciones adicionales. A01–A15 en Criterios-15 identifican criterios funcionales independientes. B57 debe comprobar las dos series aplicables.

| ID | P | Trabajo | Reglas | Resultado exigido |
| --- | --- | --- | --- | --- |
| N06 | P1 | B57, B61, B63, B64 | RN01, RN02, RN03, RN47 | Bloquear evidencia invisible, duplicados, falta de fechas y repetición sin motivo. X57 y U41 conservan la historia y permiten evaluar. |
| S5-A01 | P1 | B57, B59, B61, B63, B64 | RN47, RN50 | Con una firma vacía, invisible o duplicada dejar C15 pendiente y no habilitar B63. Verificar autoridad y vigencia fuera del libro. |
| F01 | P1 | B76, B57, B59, B61 | RN08, RN47, RN50 | U22 y U32 no pasan C15. Una diferencia real detiene la prueba. X03 mantiene doce pares. Adjuntar resultados de API y trabajador por agencia. |
| F02 | P2 | B16, B32, B33, B57 | RN05, RN10, RN38 | Bloquear reactivación ante duda o aviso pendiente. Después de conciliar, A sigue sin exponer la ubicación y B conserva su estado. |
| F03 | P2 | B11, B22, B32, B94 | RN42, RN48 | Rechazar alias, espacios y operaciones internas en ET_01. Una respuesta perdida no genera otra alta, baja ni actividad. |
| F04 | P2 | B12, B21, B29, B57 | RN13, RN42, RN48 | Tras perder el 200 y avanzar a v4, recuperar el mismo recibo de v3 sin crear efectos. Nunca presentar v3 como borrador vigente. |
| F05 | P2 | B29, B32, B33, B34 | RN15, RN32, RN38 | Aislar cada causa. Mantener reserva y barrera. Verificar que el exceso no aparece en ficha, mapa, lista ni QR. |
| F06 | P2 | B38, B94, B57 | RN23, RN47, RN48 | GET propio 200 caducada sin material y copia 409 con clave previa y nueva en la habilitada. Si falta evidencia bloquear B94 y B57. |
| F07 | P2 | B11, B29, B32 | RN13, RN15, RN42 | Rechazar K14–21 con 400 y sin efectos. Mantener K24 y K25 válidos. Conservar tildes y contenido legítimo. |
| F08 | P2 | B37, B38, B57 | RN01, RN22, RN23, RN24 | Probar 2.000 y 2.001 caracteres, sólo blancos y discordancia comercial. Sólo la primera habilitación correcta finaliza el reloj. |
| F09 | P3 | B57 | RN47 | Cotejar fuentes, enlaces e inventario. Verificar por contenido la copia empaquetada y mantener los documentos históricos. |

Ver condiciones de cada caso · Diferencias con la línea anterior
