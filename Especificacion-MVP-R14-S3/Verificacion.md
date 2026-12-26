# Verificación de R14-S3

[Índice](LEEME.md) · [Cierre de los doce puntos](trazabilidad/Cierre-12.csv) · [Prueba y saldo por hallazgo](control/Verificacion-12.csv) · [Instructivo](Control.md)

La versión cierra en la documentación S05 y las once observaciones N01–N11. Se verificó el libro con datos sintéticos, el modelo ZEN aislado, los esquemas y las referencias. Las actas, decisiones, turnos, seguridad funcional, carga, recuperación y pruebas sobre una implementación real siguen pendientes. La entrega no autoriza el inicio de la campaña.

## Pruebas efectuadas

| Frente | Resultado local | Límite |
| --- | --- | --- |
| Integridad | Los 97 archivos fuente de S2 conservan sus huellas. Se conservan los 20 criterios originales de cierre S1. | El [inventario](control/Inventario-S3.csv) cubre todos los archivos de S3 excepto el propio índice. |
| Plan | 67 líneas, 201 dependencias sin ciclos, 14 sprints, 44 historias, 11 decisiones y 54 hipótesis. Se verificaron horas por perfil, costos por tarea y sumas. | Los bloques de R04 y R13 requieren disponibilidad concentrada. B64 consume una jornada después del corte de diez días. [Reservar turnos](control/Disponibilidad.csv). |
| Reglas | 50 reglas, 274 asociaciones. Las 221 comprobaciones del backlog aparecen también en la regla. 53 relaciones son sólo de contexto. | Filtrar por tipo en [Reglas-tareas](trazabilidad/Reglas-tareas.csv). Las funciones diferidas conservan verificaciones de exclusión. |
| API | Swagger Parser y Ajv 2020 verificaron OpenAPI, 84 esquemas, 354 ejemplos y 55 casos contractuales con resultado esperado. Se compararon rutas, método, rol, código HTTP y condiciones del perfil. | Los 43 casos del piloto citan las 49 operaciones en 161 relaciones. Todos siguen pendientes. No hay rutas activas para E06, E08 o E09. |
| Datos | El analizador DBML reconoció 19 tablas, 198 columnas y 55 relaciones. Se cotejaron nombres, tipos, nulabilidad y extremos compuestos en orden. | Las seis restricciones parciales descritas como índices en el DBML son criterios para B12. No se ejecutó una migración. |
| Estados | 58 transiciones cotejadas con los diagramas y las tablas por módulo. 19 pares de fuentes Mermaid y gráficos SVG, incluidos Actas y Jornadas. | Las 100 transiciones de referencia de R3 se conservan por separado. |
| ZEN | Coincidieron 18 casos y ocho combinaciones por cada una de dos instancias de ZenEngine. Se rechazaron cuatro entradas inválidas. Se preservaron los archivos del lote RN08-S2.1. | Salida.json sólo comprueba la forma de los códigos. La API debe rechazar combinaciones imposibles por tipo. Ver [pruebas de dominio](api/Pruebas-dominio.csv). |
| Control | Reimportación con Artifact Tool, 18 hojas. Se cotejaron 3.618 celdas con sus CSV. Se ejecutaron 58 escenarios en memoria. | Sin aplicación de escritorio. El archivo entregado conserva cero aprobaciones y ninguna prueba de Romero cargada. |
| PDF | Se renderizaron las 42 páginas y se verificaron 42 marcadores, los 67 criterios de sprint, 50 reglas, 12 medidas y 11 supuestos en su contenido. | Los Markdown y las matrices detallan los casos y antecedentes completos. |

## Reproducir sin cargar aprobaciones reales

1. Comparar cada archivo con el inventario. Revisar [Procedencia](control/Procedencia.csv) para distinguir los antecedentes. El manifiesto mantiene el identificador del lote anterior porque no se cambió la lógica del motor. La edición del contrato es 1.4.0-piloto.r14-s3.
2. En dos instancias locales evaluar [Casos-18](zen/Casos-18.json) contra [RN08](zen/RN08.json) tras validar Entrada. Validar Salida y contrastar códigos y orden. Repetir las dos posibilidades de medida en campo y casa con fracción falsa y las cuatro combinaciones del lote. Verificar después en ambas clases de servicio con la candidata real.
3. Resolver referencias de [OpenAPI](api/openapi.json) y comparar cada ejemplo de [Casos-contrato](api/Casos-contrato.json) con su esquema y la bandera valido. T08 y T-S3-17 distinguen una forma aceptable de una condición de dominio que debe rechazarse. Una respuesta que pasa el esquema aún puede contener un total erróneo.
4. Usar una copia de prueba y seguir [Control](Control.md). Para X03 se usó V7, A1, B1, referencias de ejemplo Acta9, Acta10, Acta13, Acta15 y Acta16, fechas hábiles sintéticas del 6 al 17 de enero de 2025 y rondas consecutivas en el mismo día. Repetir cada variante de [Simulaciones](control/Simulaciones.csv) restaurando la base. X03, X57 y X58 son los únicos escenarios con señal favorable. X01 es el estado inicial. Las referencias sintéticas no se deben reutilizar en el piloto.
5. Vincular el acta real con las asignaciones aceptadas. La [plantilla de índice externo](control/Actas-externas.csv) ayuda a identificar su fuente. Conservar los documentos originales firmados fuera del libro. Una referencia jamás valida por sí misma el contenido de una firma.
6. Registrar resultados reales por versión, responsable y evidencia. Una nueva versión o lote reinicia la verificación. Si Romero cambia una respuesta, sincronizar decisión, regla, módulo, API, tarea, pruebas y material de aceptación.

## Condiciones para iniciar

La aprobación del piloto requiere demostrar B94 y B60b, repetir la regresión de B57, validar B59 con D08 y D12, cerrar D10 antes de la doble conformidad D17 y comprobar alcance, fechas y soporte en B61. Las once decisiones del paquete están pendientes. Redis sigue siendo opcional en la arquitectura R3. Esta entrega no demuestra continuidad distribuida ni habilita D18.
