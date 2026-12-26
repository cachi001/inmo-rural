# Evidencias y reproducción

[Volver al informe](../Informe.md) · [Cierre](../Cierre-12.csv) · [Hallazgos](../Hallazgos-9.csv)

## Fuentes identificadas

Carpeta de entrada Especificacion-MVP-R14-S3. Archivo Coevo-Piloto-R14-S3.zip con SHA-256 6f00bcb739ba46d4fab31606cf8d825101f38d6d7a33cc2c10f5b388a845d2ba. S05 procede de Auditoria-R14-S1/Hallazgos.csv. N01–N11 proceden de Auditoria-R14-S2/Hallazgos-11.csv. Se conservan esos criterios íntegros en Cierre-12.csv.

## Leer los anexos

| Anexo | Uso |
| --- | --- |
| [Inventario](Inventario-110.csv) | SHA-256 del paquete y verificación de igualdad con el comprimido. El inventario propio no se incluye a sí mismo. |
| [Enlaces](Enlaces.csv) | Archivo y línea de los 382 vínculos relativos resueltos. |
| [Módulos](Modulos-10.csv) | Nueve fichas más ET. Horas imputadas sólo al titular. |
| [Sprints](Sprints-14.csv) | Cotejo de horas, costos, dependencias y puntos de revisión. |
| [Reglas](Reglas-50.csv) | Separación entre obligación y contexto. Una regla diferida puede carecer de tarea. |
| [Operaciones](Operaciones-80.csv) | Rutas, alcance y pruebas. El prefijo /api/v1 se obtiene de servers en OpenAPI. |
| [Pruebas](Pruebas-43.csv) | Módulos de negocio y módulos que aportan operaciones adicionales. AC1 verifica exclusiones. |
| [Señales de control](Libro-104.csv) | X01–X58 reproducen el paquete. Y01–Y46 son controles adicionales. Una celda favorable sólo invita a revisar. |
| [Valores sintéticos](Entradas-libro.json) | Asignaciones para la base y los 97 escenarios con cambios. Los otros siete son estados de partida o restitución. |
| [Fórmulas](Formulas-clave.json) | Extracto de las celdas usadas para interpretar S05 y N06. |
| [Variantes de esquema](Contrato-Q01-Q36.json) | Cuerpo probado, validez de forma y primer error de Ajv cuando corresponde. |
| [Motor local](RN08.json) | Resultados calculados de las dos agencias y prueba de una salida artificial que debe rechazar el adaptador. |

## Reproducir una variante de la planilla

1. Usar una copia sin datos reales del libro S3. No trasladar las firmas sintéticas a un expediente. Las pruebas originales se ejecutaron en memoria con @oai/artifact-tool tras importar el archivo entregado.

2. En Entradas-libro.json, base contiene ternas de hoja, rango y matriz de valores. X01 corresponde al libro original. Para X02 aplicar sólo las asignaciones hasta Jornadas inclusive. Para X03 aplicar toda la base. X58, Y01, Y31 y Y46 repiten X03 sin cambios.

3. Cada elemento de pruebas incluye el nombre del caso y las celdas que cambian sobre X03. Aplicar un solo escenario a la vez. null deja vacía la celda. Las fechas son números de serie de Excel y la hora es una fracción de día. Recalcular y leer Control C7:C24. Volver a la base al terminar.

4. En Y35 comparar Intentos O7:Q8 y O31:Q32. La segunda ronda aparece en el día 45663 y la primera en el 45664. Comprobar que la planilla muestra 12 pares y señal favorable. En Y45 la segunda ronda es posterior y ofrece un control positivo. Y15 comprueba el solape entre métodos. Y26 comprueba el incidente crítico.

5. X43 altera el lote A y nueve observaciones con actas anteriores. Y05 hace lo mismo para B. Y11 cambia la versión sin actualizar las actas. Y10 cambia también lo escrito en las actas y demuestra la necesidad del original externo. En Y06 el código de Z01 cambia manteniendo Conforme. En Y44 se declara Diferencia.

## Contrato, reglas y datos

Para Q01–Q36 resolver las referencias de api/openapi.json y contrastar el ejemplo con components.schemas del nombre indicado mediante Ajv 2020 y formatos habilitados. Las propiedades de ejemplo no representan datos de Romero. Q01–05 prueban descarte y vista, Q06–11 y Q18–20 prueban contenido público y edición, Q12–13 y Q21–23 ubicación, Q14–17 y Q31–32 preparación, Q24–26 reserva, Q27–30 blancos y Q33–36 casa y previa.

Para ZEN aplicar Entrada.json, luego el modelo de RN08.json y Salida.json. Comparar por tipo y conjunto de razones con los hechos suministrados. Se usaron dos instancias locales de @gorules/zen-engine. La salida artificial de controlSoloDeForma se ensayó contra el esquema, no fue generada por el motor.

Para reproducir las uniones usar los ID estables. Comparar cada requisito B con una tarea anterior o del mismo sprint en orden. Sumar por titular y por sprint. Dividir los vínculos de Reglas-tareas por su tipo. Relacionar Aceptacion-43 por ID y operación con Matriz-80 y Cobertura-80. En el DBML comparar tipos, nulabilidad y claves con Diccionario y Relaciones. En el PDF comparar el contenido sin puntuación ni saltos de línea.

## Alcance de la evidencia

Los CSV están separados por punto y coma en UTF-8. El ZIP de la auditoría contiene evidencia y documentación de revisión, sin duplicar la entrega original. La revisión de consistencia no sustituye pruebas sobre el servicio ni sirve como acta de autorización.
