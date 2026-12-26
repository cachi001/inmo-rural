# Coevo Inmobiliarias · Piloto Romero · R14-S6

**Romero · Arquitectura R3 · Propuesta para validar.** Las once decisiones permanecen pendientes. Este documento no autoriza el piloto.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

**Resultado de S6.** S6 cierra N06, S5-A01 y F01 en el libro de ensayo y especifica las correcciones F02–F09. Los 270 escenarios usan datos sintéticos. Quedan pendientes la aceptación integrada, las once decisiones de Romero y la autorización del piloto.

[Informe PDF](Coevo-R14-S6.pdf) · [Control en Excel](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Control-R14-S6.xlsx) · [Verificación y límites](Verificacion.md) · [Fuentes y huellas](control/Procedencia.csv)

**1.514 h · USD 45.865 de equipo + USD 743,99 de entorno = USD 46.608,99.** Se conserva la estimación de partida como presupuesto objetivo, con 966 h de desarrollo a USD 35, 329 h de QA a USD 20 y 219 h de producto a USD 25. Entorno a USD 124 mensuales, trece períodos redondeados a USD 57,23 desde R02. Los cambios se asignan a tareas existentes. La absorción de las pruebas y del ajuste técnico debe confirmarse al estimar. No se ha medido un ahorro ni contratado capacidad adicional.

## Lectura recomendada

[Matriz de cierre](trazabilidad/Cierre-S6.csv) · [Cambios de S5 a S6](control/Cambios-S6.csv) · [Resultados y pendientes](control/Verificacion-S6.csv) · [Comparación del libro](control/Comparacion-N06.csv)

N06 y S5-A01 son los dos cierres parciales de la auditoría anterior. A01 en Cierre-S6 y en Hallazgos designa S5-A01. F01–F09 son las nueve observaciones adicionales. A01–A15 en Criterios-15 identifican criterios funcionales independientes. B57 debe comprobar las dos series aplicables.

| Prioridad | Alcance | Verificación local |
| --- | --- | --- |
| P1 | N06, S5-A01 y F01 | 270 ensayos. Los tres problemas se bloquean. |
| P2 | F02–F08 | Baja en suspensión, recibo del relevo, catálogos, casos 422, recuperación, motivos y texto. |
| P3 | F09 | Fuentes históricas con vigencia de uso en S6. |

Se mantienen las 49 operaciones y el modelo de 20 tablas. El perfil 1.7.0-piloto.r14-s6 cambia la respuesta del relevo a ReciboRelevo y unifica el texto comercial en 2.000 caracteres. Los clientes de ensayo se deben actualizar antes del piloto. El uso de Redis sigue condicionado a la necesidad medida en R3.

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

La documentación vigente para el diseño es S6. El inventario Origen-R3-100, las historias originales, las columnas de comparación histórica, el cuestionario y la auditoría S1 se conservan como antecedentes. Para implementar usar Transiciones, Aplicación en piloto de Reglas-50, Backlog-14, Aceptacion-43 y el contrato S6. Si difieren, detener el caso y corregir las vistas antes de aceptarlo. Una respuesta distinta de Romero exige actualizar la decisión, reglas, tareas, ejemplos, pruebas y evidencia afectada. Mantener identificadores. Ningún supuesto otorga permiso para operar.



## Controles y evidencia

[Índice de reglas por tarea](trazabilidad/Reglas-tareas.csv) · [Pruebas de dominio](api/Pruebas-dominio.csv) · [Errores de ubicación](api/Errores-ubicacion.csv) · [Disponibilidad](control/Disponibilidad.csv) · [Inventario con huellas](control/Inventario-S6.csv)

[Procedimiento de resolución](Resolucion.md) · [Comparación de resultados](control/Comparacion-N06.csv) · [Reproducción y límites](Verificacion.md) · [Criterios funcionales](Criterios.md) · [Inventario](control/Inventario-S6.csv)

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


[Control operativo](Control.md) · [Historial S5](trazabilidad/Cierre-A10.csv) · [Cierres H](trazabilidad/Cierre-H09.csv) · [Historial N](trazabilidad/Cierre-12.csv)
