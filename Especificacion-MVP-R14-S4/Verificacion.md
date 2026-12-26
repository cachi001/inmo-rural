# Cómo comprobar el cierre · R14-S4

**Propuesta para Romero · Arquitectura R3.** Los once acuerdos siguen pendientes. Esta edición especifica el piloto y no habilita su inicio.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

| Área | Resultado local y límite |
| --- | --- |
| Libro de control | 18 hojas. Se reimportó el archivo exportado. Los 58 casos X mantienen su resultado y se ejecutaron 51 casos Y. Los ensayos no se grabaron como aceptaciones. |
| H01 y N06 | En los 104 escenarios comparables cambian Y17, Y32, Y33 y Y35 por la cronología. Se agregaron Y47–Y51 para igualdad, solape, tercera ronda y restitución. |
| API | 49 operaciones activas y 31 fuera. Swagger Parser y Ajv 2020 comprobaron 86 esquemas, 356 ejemplos y 75 casos con la validez esperada. Las 27 pruebas de dominio requieren el servicio. |
| Datos | 20 tablas, 209 atributos y 59 referencias en DBML, cotejadas con el diccionario. No se ejecutó migración ni se leyó una base de datos de Romero. |
| Cobertura | 169 referencias a operaciones en 43 pruebas. Se conserva AC1 para el alcance excluido. Las 50 reglas enlazan con 285 pares de regla y tarea. |
| Arquitectura | Se mantiene R3 y el perfil aislado. ZEN ejecutó localmente 18 casos y las ocho combinaciones válidas en dos instancias. Se verificaron cuatro entradas inválidas. D12 exige verificar las réplicas reales. |
| Backlog | 44 historias y 67 tareas sobre 14 sprints. Las 202 dependencias explícitas respetan el orden. Se incorporó B31 como requisito de B32. No se presupuestó una segunda vez la verificación de las tareas compartidas. |
| Documentación | Nueve módulos y ET, 58 transiciones y 22 fuentes Mermaid con SVG. El PDF es una vista de lectura. Las matrices y el texto editable detallan las condiciones. |

## Reproducción del libro

1. Trabajar sobre una copia vacía de [Control-R14-S4.xlsx](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Control-R14-S4.xlsx). El control original se recalculó tras reimportarlo con artifact-tool. No se verificó en Excel de escritorio.
2. Usar [entradas sintéticas](control/Entradas-simulaciones.json). Cada terna de base contiene hoja, rango y valores. X01 es el original. Para X02 cargar hasta Jornadas inclusive. X03 aplica toda la base. X58, Y01, Y31, Y46 y Y51 repiten X03 sin cambios.
3. Para los demás casos aplicar sólo las celdas indicadas en pruebas sobre X03. Un valor null vacía la celda. Fechas en serie Excel y horas como fracción de día. Recalcular Control C7:C24 y restaurar la base después de cada ensayo. Contrastar con [las 109 simulaciones](control/Simulaciones.csv).
4. En Y35 C01 tiene el día 45664 en O7 y O8 y el 45663 en O31 y O32. El control L31 queda en Revisar. C24 exige corregir. En Y47 el inicio coincide con el fin anterior, en Y48 empieza un segundo antes. Y49 controla la tercera ronda. Probar también X08 para comprobar la prioridad de Detener.
5. Corroborar manualmente vigencia y dos firmas, cambios de lote por agencia, identidad de consignas, equivalencia de sustituciones y jornadas completas. La planilla jamás acredita autoridad o autenticidad de un folio por sí sola.

## Verificación del contrato y el modelo

Resolver [OpenAPI](api/openapi.json), aplicar cada ejemplo al esquema indicado en [Casos-contrato](api/Casos-contrato.json) y comparar el indicador valido. Los identificadores T-S3 son regresiones. T-S4-01 a 12 cubren blancos, 13 a 15 reserva, 16 y 17 plataforma, 18 preparación y 19 y 20 exactitud. Después ejecutar [pruebas de dominio](api/Pruebas-dominio.csv) sobre un entorno aislado. El encabezado de preparación no reemplaza la comprobación comercial. La validación estructural no demuestra permisos, persistencia o transacciones.

Revisar las cuatro claves foráneas nuevas y las condiciones del [modelo](datos/Modelo.md). Contrastar con el registro de folios y la revocación después de recuperar. La referencia RN08-S2.1 no cambia. La salida conjunta de cubierta y fracción, aunque formalmente admisible, se rechaza por dominio. No se habilitan RN31 ni RN33.

## Estado de entrega

[Inventario de la edición](control/Inventario-S4.csv) · [Procedencia](control/Procedencia.csv) · [Cierre de los nueve puntos](control/Verificacion-H09.csv). El inventario excluye su propia fila. Los resultados de las 43 pruebas, D01–D08, D10, D12 y D17, los turnos y las actas están pendientes. No se declara disponibilidad distribuida ni se habilita D18.
