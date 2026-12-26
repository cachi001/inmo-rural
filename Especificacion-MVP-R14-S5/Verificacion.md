# Cómo verificar el cierre de S5 · R14-S5

**Romero · Arquitectura R3 · Propuesta para validar.** Las once decisiones permanecen pendientes. Este documento no autoriza el piloto.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

| Área | Comprobación y límite |
| --- | --- |
| Libro | 18 hojas y 153 ensayos en memoria. Los 109 originales conservan C24. Cambia el recuento de X44 e Y28. Se repitieron 44 escenarios W de auditoría. |
| N06 y A01 | W18–20 y W33–38 ya no permiten evaluar. W20 y W33 dejan C15 pendiente. X03, X57, Y47 y W44 mantienen la señal favorable sintética. |
| Contrato | 49 operaciones y 87 esquemas. Swagger Parser y Ajv cotejaron 356 ejemplos y 115 pruebas de forma. Las 39 variantes de dominio requieren el sistema. |
| Cobertura | 43 casos con 176 referencias a operaciones. Se conservaron las 169 anteriores. AC1 sigue verificando exclusiones. 50 reglas, 297 pares con tareas y 245 controles obligatorios. |
| Datos | 20 tablas, 209 atributos y 59 relaciones. Se revisaron estructura y correspondencia con DBML. Falta ensayar las restricciones en PostgreSQL y PostGIS. |
| Motor | 18 casos RN08 y 16 evaluaciones adicionales en dos instancias locales. Los 5 controles complementarios incluyen 4 entradas inválidas. Queda pendiente la selección real por agencia. |
| Tiempo y costo | 67 tareas, 202 dependencias y 14 sprints. Se conserva la base de 1.514 h y USD 46.608,99. Se requiere confirmar capacidad y absorción de cambios. |
| Decisiones | Las once decisiones y las 54 respuestas de trabajo requieren validación. No se instaló ni probó una plataforma integrada. Sin aprobación para iniciar. |

[Cierre de los diez hallazgos](trazabilidad/Cierre-A10.csv) · [Verificación local](control/Verificacion-S5.csv) · [Comparación de los 153 escenarios](control/Comparacion-N06.csv) · [Controles de recuperación](control/Conciliacion-PR46.csv)

## Reproducción del libro

1. Trabajar sobre una copia vacía de [Control-R14-S5.xlsx](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Control-R14-S5.xlsx). El control original se recalculó tras reimportarlo con artifact-tool. No se verificó en Excel de escritorio.
2. Usar [entradas sintéticas](control/Entradas-simulaciones.json). Cada terna de base contiene hoja, rango y valores. X01 es el original. Para X02 cargar hasta Jornadas inclusive. X03 aplica toda la base. X58, Y01, Y31, Y46 y Y51 repiten X03 sin cambios.
3. Para los demás casos aplicar sólo las celdas indicadas en pruebas sobre X03. Un valor null vacía la celda. Fechas en serie Excel y horas como fracción de día. Recalcular Control C7:C24 y restaurar la base después de cada ensayo. Contrastar con [las 153 simulaciones](control/Simulaciones.csv).
4. En Y35 C01 tiene el día 45664 en O7 y O8 y el 45663 en O31 y O32. El control L31 queda en Revisar. C24 exige corregir. En Y47 el inicio coincide con el fin anterior, en Y48 empieza un segundo antes. Y49 controla la tercera ronda. Probar también X08 para comprobar la prioridad de Detener.
5. Corroborar manualmente vigencia y dos firmas, cambios de lote por agencia, identidad de consignas, equivalencia de sustituciones y jornadas completas. La planilla jamás acredita autoridad o autenticidad de un folio por sí sola.

En el archivo de entradas, las pruebas W se aplican individualmente desde X03. Los caracteres invisibles se guardan con escapes Unicode. En W34 sustituir el espacio interior de la referencia de C01 por U+00A0 en C02. Las claves T7 y T8 coinciden y ambos quedan excluidos. En W20 y W33 confirmar que Actas y Candidata concuerdan entre sí y aun así no bastan para revisar el acta. La comparación incluye las 153 filas. X44, Y28 y W17 pasan de once a diez pares sin cambiar C24. Los nueve ensayos que cambian C24 se detallan abajo.

| ID | Caso | C15 de S5 | C24 de S4 | C24 de S5 |
| --- | --- | --- | --- | --- |
| W18 | Caso repetido con espacio invisible de ancho cero | Revisar acta | Evaluar con Romero | Faltan pares |
| W19 | Folio de jornada duplicado con carácter de ancho cero | Revisar acta | Evaluar con Romero | Corregir datos |
| W20 | D17 titular igual a Romero salvo U+200B al final | Pendiente | Evaluar con Romero | Falta evidencia |
| W33 | D17 sólo con U+200B | Pendiente | Evaluar con Romero | Falta evidencia |
| W34 | Par con separador interno U+00A0 frente a espacio normal | Revisar acta | Evaluar con Romero | Faltan pares |
| W35 | Par con sólo U+200B | Revisar acta | Evaluar con Romero | Faltan pares |
| W36 | Jornada con sólo U+200B | Revisar acta | Evaluar con Romero | Corregir datos |
| W37 | Constancia de intento con sólo U+200B | Revisar acta | Evaluar con Romero | Corregir datos |
| W38 | Motivo en las dos filas con sólo U+200B | Revisar acta | Evaluar con Romero | Corregir datos |

## Verificación del contrato y el modelo

Resolver [OpenAPI](api/openapi.json), aplicar cada ejemplo al esquema indicado en [Casos-contrato](api/Casos-contrato.json) y comparar el indicador valido. Los identificadores T-S3 son regresiones. T-S4-01 a 12 cubren blancos, 13 a 15 reserva, 16 y 17 plataforma, 18 preparación y 19 y 20 exactitud. La serie T-S5-01 a T-S5-40 añade 18 regresiones Z y 22 ejemplos de relevo, alta y confirmación. Después ejecutar [pruebas de dominio](api/Pruebas-dominio.csv) sobre un entorno aislado. El encabezado de preparación no reemplaza la comprobación comercial. La validación estructural no demuestra permisos, persistencia o transacciones.

Revisar las cuatro claves foráneas de permiso_precision y las condiciones del [modelo](datos/Modelo.md). Contrastar con el registro de folios y la revocación después de recuperar. La referencia RN08-S2.1 no cambia. La salida conjunta de cubierta y fracción, aunque formalmente admisible, se rechaza por dominio. No se habilitan RN31 ni RN33.

## Estado de entrega

[Inventario de la edición](control/Inventario-S5.csv) · [Procedencia](control/Procedencia.csv) · [Antecedentes H01 a H09](control/Verificacion-H09.csv). El inventario excluye su propia fila. Los resultados de las 43 pruebas, D01–D08, D10, D12 y D17, los turnos y las actas están pendientes. No se declara disponibilidad distribuida ni se habilita D18.


## Límites de la entrega

La revisión coteja documentos, referencias, hojas y reglas de forma. Se ejecutó RN08 localmente en dos instancias y se reimportó el libro exportado con Artifact Tool. La verificación de PostgreSQL, PostGIS, Clerk, objetos, Redis opcional, roles, carga, reintentos, fallos y restauración integrada queda pendiente. Verificar el libro también en la versión de Excel que use Romero. Las fechas y los datos utilizados para las pruebas son ejemplos sintéticos. Los registros reales se mantienen en blanco o pendientes.


## Verificación decimal de PR11

Los [seis cálculos de frontera](control/Calculo-PR11.csv) se comprobaron en decimal, con punto como separador de intercambio. El total exacto de 150,015 queda fuera de 150,01 y entra en 150,02. El cálculo local verifica la política propuesta. Falta probarla en la API, los filtros y el almacenamiento.
