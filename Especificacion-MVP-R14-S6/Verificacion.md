# Verificación y límites de la entrega · R14-S6

**Romero · Arquitectura R3 · Propuesta para validar.** Las once decisiones permanecen pendientes. Este documento no autoriza el piloto.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

| Área | Resultado y alcance |
| --- | --- |
| Cierres | N06, S5-A01 y F01 verificados con datos sintéticos. F02–F08 cuentan con criterios de integración. F09 actualiza el uso de los antecedentes. Los once puntos siguen pendientes en producto. |
| Libro | 18 hojas. 247 escenarios repetidos y 23 nuevos. Cambia C24 en 27 casos, todos de señal favorable a bloqueo. X03, X57 y U41 siguen permitiendo evaluar. |
| API | 49 operaciones, 91 esquemas y 356 ejemplos. Los 176 casos de perfil tuvieron el resultado previsto. Las 52 variantes de dominio quedan pendientes. |
| Trazabilidad | 43 casos, 182 vínculos con operaciones. Se conservan los 176 anteriores. Hay 268 comprobaciones obligatorias y 51 de contexto en 319 relaciones entre reglas y tareas. |
| Modelo | 20 tablas y 209 campos. Se compararon 59 relaciones, 59 transiciones y las fuentes de 27 diagramas. No se ejecutó una migración. |
| ZEN | RN08 sin cambios. Dos instancias locales con 18 casos, 16 combinaciones y cinco comprobaciones adicionales. Falta acreditar el lote desplegado por agencia. |
| Plan | 14 sprints, 67 tareas y 202 dependencias. El objetivo de 1.514 horas y USD 46.608,99 exige confirmar capacidad y absorción del trabajo adicional. |
| Vigencia | 37 fuentes históricas con huella comprobada. Las instrucciones operativas corresponden a R14-S6. Las once decisiones y los 54 supuestos esperan validación. |

[Matriz de cierre](trazabilidad/Cierre-S6.csv) · [Cambios de S5 a S6](control/Cambios-S6.csv) · [Resultados y pendientes](control/Verificacion-S6.csv) · [Comparación del libro](control/Comparacion-N06.csv)

## Cómo repetir los 270 escenarios

1. Abrir una copia de Control-R14-S6.xlsx. Leer Control C7:C24. X01 representa el libro entregado, vacío de evidencia real. En el ejercicio local se importó la exportación XLSX con @oai/artifact-tool, se recalculó en memoria y se preservó el original. Repetir en la aplicación elegida para el piloto antes de B57.
2. Aplicar los primeros once rangos de base de Entradas-simulaciones.json para X02 y los catorce para X03. El código de cada prueba posterior corresponde a los tres primeros caracteres de su identificador. Partir siempre de X03. Aplicar cada triple de hoja, celda y valor. Un valor null limpia la celda. Recalcular, leer y restituir X03. Interpretar los escapes Unicode como caracteres.
3. Comparar horas, USD total, capacidad, C15, número de pares, incremento de errores y C24 con Simulaciones.csv. Revisar además las dos medianas, tiempos y esfuerzo en casos repetidos. Se mantienen las 153 entradas publicadas de S5 y las 94 adicionales de su auditoría. L01–L23 amplían la prueba. La copia nueva no contiene decisiones aprobadas.
4. X55 verifica nueve días con diez declarados. X56 prueba repetición sin motivo y X57 sustitución documentada. U12 modifica sólo el folio de C02 mediante U+200E. U40 y U43 sustituyen los motivos de la segunda ronda. U41 verifica el control positivo. U05 y U44 ensayan una firma invisible o indistinguible. U22 y U32 alteran sólo la grafía de un código. U34 marca diferencia real. U20, U21, U29 y U37 comprueban identificadores literales.
5. Los tres cambios de criterio fuera de la serie U son deliberados. Y09 discrepa en el lote a1 frente a A1. V19 incluye un signo de interrogación fuera del alfabeto de folio. V31 usa un espacio no separable. Si una fuente real los necesita, preparar una referencia de control rastreable y conservar el documento original. El libro redondea duración al segundo. Verificar la resolución del reloj y la pertinencia de motivos, identidad, feriados y firmas por separado.

## Diferencias de la señal final

| ID | Modificación | C15 S6 | Pares | C24 S5 | C24 S6 |
| --- | --- | --- | --- | --- | --- |
| Y09 | Cambiar asignación y resultados sólo en mayúsculas a1 con A1 en actas | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| V19 | Referencias con signos de interrogación distintos y sin coincidencia literal | Revisar acta | 11 | Evaluar con Romero | Faltan pares |
| V31 | Acta y candidata comparten referencia con distinto separador | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U02 | D17. Segundo folio con sólo U+00AD | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U03 | D17. Segundo folio con sólo U+034F | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U04 | D17. Segundo folio con sólo U+180E | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U05 | D17. Segundo folio con sólo U+200E | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U06 | D17. Segundo folio con sólo U+200F | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U07 | D17. Segundo folio con sólo U+202A | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U08 | D17. Segundo folio con sólo U+2063 | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U09 | D17. Segundo folio con sólo U+FE0F | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U10 | D17. Segundo folio con sólo U+061C | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U12 | C02 distinto de C01 sólo por U+200E | Revisar acta | 10 | Evaluar con Romero | Faltan pares |
| U13 | Jornada sin contenido visible U+2063 | Revisar acta | 0 | Evaluar con Romero | Corregir datos |
| U14 | Intento sin contenido visible U+00AD | Revisar acta | 0 | Evaluar con Romero | Corregir datos |
| U15 | Folio compuesto por U+200E y U+200F | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U20 | Cambiar sólo sigla de lote de A en una D17 de A1 a a1 | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U21 | Cambiar sólo versión en una D17 de V7 a v7 | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U22 | Sólo minúsculas en la decisión CONFORME de Z01 | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U25 | Responsable de prueba con sólo U+200E | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U28 | Reemplazar evidencia de compromiso por U+2063 | Revisar acta | 12 | Evaluar con Romero | Falta evidencia |
| U29 | Versión de intento en minúscula | Revisar acta | 0 | Evaluar con Romero | Corregir datos |
| U32 | Faltante OFRECIDA_M2 en vez de ofrecida_m2 | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U37 | Lote B distinto sólo por mayúsculas en B, caso Z01 | Pendiente | 12 | Evaluar con Romero | Falta evidencia |
| U40 | Repetición de W38. Motivos sólo U+200E | Revisar acta | 0 | Evaluar con Romero | Corregir datos |
| U42 | Repetición sin motivos visibles U+2063 | Revisar acta | 0 | Evaluar con Romero | Corregir datos |
| U44 | D17 igual a la primera firma salvo un U+200E final | Pendiente | 12 | Evaluar con Romero | Falta evidencia |

## Contratos, persistencia y recuperación

Resolver api/openapi.json, compilar sus esquemas con Ajv 2020 y formatos, verificar cada ejemplo de operación y aplicar cada entrada de Casos-contrato.json a su esquema. Comparar con valido. Las 115 pruebas anteriores se conservan. T-S6-01 a 39 reproducen K01–39 respecto del perfil nuevo. T-S6-40 a 61 añaden ramas de recibo, nombres de comando y límites de texto. K01–03 son formas generales de Oferta. No se admiten como ReciboRelevo. Comprobar la rama de respuesta según la solicitud y la diferencia entre IDs en dominio. El esquema solo no puede comprobar la historia, los roles ni la igualdad entre mensajes. Las pruebas de forma que validan importes no sustituyen el cálculo de RN32.

Para K40–43 cotejar el esquema zen/Salida.json con los cuatro objetos de Cotejo-RN08. En el motor local contrastar el manifiesto, validar entrada y salida, y repetir los escenarios de las dos agencias. No confundir una transcripción inválida con un resultado producido por el motor. Sin D12 y evidencia por réplica no aceptar.

Analizar el DBML y contrastar tipos, nulabilidad y claves compuestas con el diccionario y las relaciones. Recalcular los doce casos decimales con precisión suficiente antes de redondear. En la instalación aislada ejecutar las variantes de dominio, las pruebas por dos agencias y la concurrencia. Para PR46 comparar las tres medidas de D08, el registro posterior y los seis controles de conciliación. No dar por probada la continuidad distribuida en una sola instalación.

## Integridad de la entrega

El inventario excluye su propio archivo. Comparar ruta, tamaño y SHA-256. Comprobar las 37 huellas de Procedencia contra el directorio de informes sin usar esos antecedentes como instrucciones vigentes. Cambios-S6 registra 128 diferencias en los campos seleccionados de trabajo, calendario, reglas, aceptación, operación y decisión. Los vínculos del historial del piloto se mantienen por identificador.

[Escenarios](control/Simulaciones.csv) · [Entradas](control/Entradas-simulaciones.json) · [Salida de ZEN](control/Cotejo-RN08.csv) · [Pruebas de dominio](api/Pruebas-dominio.csv) · [Cálculos](control/Calculo-PR11.csv) · [Conciliación](control/Conciliacion-PR46.csv) · [Inventario](control/Inventario-S6.csv)
