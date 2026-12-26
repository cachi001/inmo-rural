# Coevo Inmobiliarias · Piloto Romero · R14-S3

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

**Versión independiente.** El cierre documental comprende S05 y N01–N11, con prioridad para los seis P1. Se mantienen los nueve módulos, ET, la arquitectura R3 y los catorce sprints. La aceptación de D01, D02, D03, D04, D05, D06, D07, D08, D10, D12 y D17 permanece pendiente. Los cierres de esta edición son de diseño y de pruebas locales del material entregado.

[Informe PDF](Coevo-R14-S3.pdf) · [Control en Excel](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Control-R14-S3.xlsx) · [Verificación y límites](Verificacion.md) · [Fuentes y huellas](control/Procedencia.csv)

**1.514 h · USD 45.865 de equipo + USD 743,99 de entorno = USD 46.608,99.** Se conserva la estimación de partida como presupuesto objetivo, con 966 h de desarrollo a USD 35, 329 h de QA a USD 20 y 219 h de producto a USD 25. Entorno a USD 124 mensuales, trece períodos redondeados a USD 57,23 desde R02. Los cambios se asignan a tareas existentes. La absorción de las pruebas y del ajuste técnico debe confirmarse al estimar. No se ha medido un ahorro ni contratado capacidad adicional.

## Lectura recomendada

[Resolución de S05 y N01–N11](Resolucion.md) · [Matriz de cierre](trazabilidad/Cierre-12.csv) · [Guía de control](Control.md) · [Evidencias](control/Evidencias.csv) · [Verificación local](Verificacion.md)

| Orden | Decisión | Referencia |
| --- | --- | --- |
| Primero | Cotejar versión y lotes contra las actas independientes. | S05 |
| Prioridad alta | Aplicar custodia y firmas, orígenes de PR22, caducidad, descarte, base de precio y jornadas. | N01–N06 |
| Prioridad media | Preparar revisiones, separar errores, completar comprobaciones públicas, perfil y evidencia de cierre. | N07–N11 |

## Especificaciones por módulo

| Unidad | Alcance | Líneas propias | Horas | USD equipo | API | Tablas |
| --- | --- | --- | --- | --- | --- | --- |
| [E01](modulos/E01.md) | Agencias, usuarios y permisos | 5 | 99 | 2950 | 13 | 4 |
| [E02](modulos/E02.md) | Inventario y publicación | 11 | 242 | 7280 | 13 | 5 |
| [E03](modulos/E03.md) | Ubicación y lotes | 5 | 104 | 3175 | 3 | 1 |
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

La documentación vigente para el diseño es S3. El inventario Origen-R3-100, las historias originales, las columnas de comparación histórica, el cuestionario y la auditoría S1 se conservan como antecedentes. Para implementar usar Transiciones, Aplicación en piloto de Reglas-50, Backlog-14, Aceptacion-43 y el contrato S3. Si difieren, detener el caso y corregir las vistas antes de aceptarlo. Una respuesta distinta de Romero exige actualizar la decisión, reglas, tareas, ejemplos, pruebas y evidencia afectada. Mantener identificadores. Ningún supuesto otorga permiso para operar.


## Precisiones que requieren validación

D04 propone restringir la casa a precio total o consulta expresa y distinguir precisión de navegación. D10 requiere diez jornadas completas documentadas. D12 y D17 vinculan cada constancia a versión y lotes. Estas opciones se pueden revisar con Romero. El manifiesto RN08-S2.1 conserva su versión porque el modelo no cambió. La edición documental S3 incluye un perfil OpenAPI 1.4.0-piloto.r14-s3 y una plantilla nueva sin evidencias reales.

[Índice de reglas por tarea](trazabilidad/Reglas-tareas.csv) · [Pruebas de dominio](api/Pruebas-dominio.csv) · [Errores de ubicación](api/Errores-ubicacion.csv) · [Disponibilidad](control/Disponibilidad.csv) · [Inventario con huellas](control/Inventario-S3.csv)
