# Coevo Inmobiliarias · Piloto Romero · R14-S5

**Romero · Arquitectura R3 · Propuesta para validar.** Las once decisiones permanecen pendientes. Este documento no autoriza el piloto.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

**Resultado de esta versión.** N06 queda cerrado en las pruebas del libro de S5. Se corrigieron los diez hallazgos de la auditoría S4 en el diseño del piloto. La aceptación de producto, las once decisiones y el permiso de inicio permanecen pendientes.

[Informe PDF](Coevo-R14-S5.pdf) · [Control en Excel](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Control-R14-S5.xlsx) · [Verificación y límites](Verificacion.md) · [Fuentes y huellas](control/Procedencia.csv)

**1.514 h · USD 45.865 de equipo + USD 743,99 de entorno = USD 46.608,99.** Se conserva la estimación de partida como presupuesto objetivo, con 966 h de desarrollo a USD 35, 329 h de QA a USD 20 y 219 h de producto a USD 25. Entorno a USD 124 mensuales, trece períodos redondeados a USD 57,23 desde R02. Los cambios se asignan a tareas existentes. La absorción de las pruebas y del ajuste técnico debe confirmarse al estimar. No se ha medido un ahorro ni contratado capacidad adicional.

## Orden de lectura

[Cierre de los diez hallazgos](trazabilidad/Cierre-A10.csv) · [Verificación local](control/Verificacion-S5.csv) · [Comparación de los 153 escenarios](control/Comparacion-N06.csv) · [Controles de recuperación](control/Conciliacion-PR46.csv)

Los códigos S5-A01 a S5-A10 remiten a la auditoría de R14-S4 y a Cierre-A10.csv. En esa matriz y en la hoja Hallazgos se conserva el ID corto del informe. Los códigos A01 a A15 de Criterios-15.csv identifican criterios funcionales independientes. B57 exige ambos conjuntos según el alcance del piloto.

| Prioridad | Corrección | Evidencia de referencia |
| --- | --- | --- |
| P1 pendiente de S4 | N06. Folios únicos de casos y jornadas, constancias y motivos de repetición. | Libro, 153 cálculos y comparación X/Y/W. |
| P1 | S5-A01 a A03. Firmas, reemplazo del borrador y protección de emergencia. | Actas, E02R, AC6, PR22 y PR08. |
| P2 | S5-A04 a A08. Confirmación, agencia activa, recuperación, tiempos y reintentos. | Contrato, Z01–14 y PR46. |
| P3 | S5-A09 y A10. Identidad y total monetario. | Participación de AC9 y PR11. |

Se conservan 49 operaciones, 20 tablas y la arquitectura R3. El contrato del piloto avanza a 1.6.0-piloto.r14-s5. Revisar los clientes y los estados antes de implementar. Redis permanece opcional. La medición del libro se hizo con un motor de cálculo local y datos sintéticos. El libro entregado está sin completar.

## Especificaciones por módulo

| Unidad | Alcance | Líneas propias | Horas | USD equipo | API | Tablas |
| --- | --- | --- | --- | --- | --- | --- |
| [E01](modulos/E01.md) | Agencias, usuarios y permisos | 5 | 99 | 2950 | 13 | 4 |
| [E02](modulos/E02.md) | Inventario y publicación | 11 | 242 | 7280 | 13 | 5 |
| [E03](modulos/E03.md) | Ubicación y lotes | 5 | 104 | 3175 | 3 | 2 |
| [E04](modulos/E04.md) | Catálogo y respuesta comercial | 12 | 265 | 7980 | 6 | 1 |
| [E05](modulos/E05.md) | Disponibilidad y operaciones | 4 | 94 | 2875 | 8 | 3 |
| [E06](modulos/E06.md) | Interesados y seguimiento | 0 | 0 | 0 | 0 | 0 |
| [E07](modulos/E07.md) | Contenido y archivos | 4 | 106 | 3255 | 5 | 2 |
| [E08](modulos/E08.md) | Panel de control | 0 | 0 | 0 | 0 | 1 |
| [E09](modulos/E09.md) | Operación asistida y portales | 3 | 40 | 1180 | 0 | 0 |
| [ET](modulos/ET.md) | Servicios transversales | 23 | 564 | 17170 | 1 | 2 |

Los trabajos compartidos se cobran una vez en la unidad titular. Las cero horas de E06 y E08 corresponden a funciones deshabilitadas o validaciones asumidas por otro módulo.


## Qué usar para implementar

- [Arquitectura R3](Arquitectura-R3.md) · [Publicación y RN08](Publicacion.md) · [Modelo de decisión](zen/RN08.json)
- [Contratos](api/Contratos.md) · [OpenAPI](api/openapi.json) · [Permisos](api/Permisos.csv) · [Cobertura por operación](api/Cobertura-80.csv)
- [Modelo de datos](datos/Modelo.md) · [DBML](datos/Modelo-Coevo.dbml) · [Diccionario](datos/Diccionario.csv) · [Relaciones](datos/Relaciones.csv)
- [Trabajo por sprint](trazabilidad/Backlog-14.csv) · [Calendario](trazabilidad/Calendario-14.csv) · [Agenda](control/Agenda.csv) · [Historias](trazabilidad/Historias-44.csv) · [Tratamiento de los 101 trabajos](trazabilidad/Destino-101.csv)
- [Reglas](trazabilidad/Reglas-50.csv) · [Estados vigentes](trazabilidad/Transiciones.csv) · [Matriz de cierres](trazabilidad/Matriz-comercial.csv)
- [Decisiones](trazabilidad/Decisiones.csv) · [54 recomendaciones de origen](trazabilidad/Supuestos-54.csv) · [Criterios](Criterios.md) · [43 casos](trazabilidad/Aceptacion-43.csv) · [61 de referencia](trazabilidad/Pruebas-61.csv)
- [Controles de carga](control/Carga-D02.csv) · [Recuperación](control/Recuperacion-D08.csv) · [Acta comercial](control/Acta-B64.csv) · [Pruebas de la planilla](control/Simulaciones.csv)


## Vigencia y límites

La documentación vigente para el diseño es S5. El inventario Origen-R3-100, las historias originales, las columnas de comparación histórica, el cuestionario y la auditoría S1 se conservan como antecedentes. Para implementar usar Transiciones, Aplicación en piloto de Reglas-50, Backlog-14, Aceptacion-43 y el contrato S5. Si difieren, detener el caso y corregir las vistas antes de aceptarlo. Una respuesta distinta de Romero exige actualizar la decisión, reglas, tareas, ejemplos, pruebas y evidencia afectada. Mantener identificadores. Ningún supuesto otorga permiso para operar.


## Precisiones que requieren validación

D04 propone restringir la casa a precio total o consulta expresa y distinguir precisión de navegación. D10 requiere diez jornadas completas documentadas. D12 y D17 vinculan cada constancia a versión y lotes. Estas opciones se pueden revisar con Romero. El manifiesto RN08-S2.1 conserva su versión porque el modelo no cambió. La edición documental S5 incluye un perfil OpenAPI 1.6.0-piloto.r14-s5 y una plantilla nueva sin evidencias reales.

[Índice de reglas por tarea](trazabilidad/Reglas-tareas.csv) · [Pruebas de dominio](api/Pruebas-dominio.csv) · [Errores de ubicación](api/Errores-ubicacion.csv) · [Disponibilidad](control/Disponibilidad.csv) · [Inventario con huellas](control/Inventario-S5.csv)


## Antecedentes y alcance

[Controles H01–09](trazabilidad/Cierre-H09.csv) · [Controles S05 y N01–11](trazabilidad/Cierre-12.csv) · [Resolución de veinte observaciones originales](trazabilidad/Resolucion-20.csv). Los identificadores originales se conservan para rastrear las ampliaciones. Esta entrega se limita a la especificación, los contratos, el control documental y sus comprobaciones locales. No modifica el producto ni la base de datos.


[Comparar cambios por tarea, regla y prueba](control/Cambios-S5.csv) · [Estados de revisión](diagramas/E02R.svg) · [Reemplazo y protección](diagramas/Relevo.svg) · [Reintento de respuesta](diagramas/Reintento.svg)
