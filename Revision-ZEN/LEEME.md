# Coevo Inmobiliarias · R2 con ZEN Engine

Revisión documental de la propuesta para Romero sobre [21a9866](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730). Sustituye la planificación anterior para este alcance. Los originales quedan como antecedentes. Ningún cambio se ha desplegado. Los ejemplos del laboratorio son sintéticos.

## Recorrido recomendado

1. [Informe de decisión](Coevo-ZEN-R2.pdf) y [arquitectura objetivo](Analisis-funcional-BPMN/Arquitectura-objetivo.md).
2. [Reparto de las 50 reglas](ZEN/Matriz-reglas.md) · [CSV](ZEN/Matriz-reglas.csv) · [Políticas detalladas y fallos](ZEN/Politicas.md).
3. [Nueve especificaciones](Especificacion-funcional/LEEME.md) · [OpenAPI](Especificacion-funcional/api/openapi.json) · [Datos](Especificacion-funcional/datos/Modelo.md) · [Trazabilidad](Especificacion-funcional/Trazabilidad.csv).
4. [Plan de entrega](Backlog-MVP/Backlog-MVP-Coevo.md) · [Planilla de seguimiento](Backlog-MVP/outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Coevo-Backlog-ZEN-R2.xlsx) · [CSV](Backlog-MVP/Backlog-MVP-Coevo.csv).
5. [Ensayo reproducible de tres tablas](ZEN/laboratorio/LEEME.md) · [Pruebas de integración pendientes](Especificacion-funcional/Pruebas-de-integracion.csv).

## Módulos y decisiones

| Módulo | Qué hace ZEN | Responsabilidad del equipo y backend |
| --- | --- | --- |
| [E01 · Agencias, usuarios y permisos](Especificacion-funcional/modulos/E01.md) | Sin llamadas al motor. | Clerk acredita identidad. La API resuelve agencia, membresía y permisos en cada acción. El cliente no elige el paquete. |
| [E02 · Inventario y publicación](Especificacion-funcional/modulos/E02.md) | RN08 determina requisitos adicionales por tipo de inmueble. | Guardar borradores incompletos, validar datos universales, permisos y difusión. Sólo la API publica una revisión concreta. |
| [E03 · Ubicación y lotes](Especificacion-funcional/modulos/E03.md) | Sin evaluación directa. Entrega a E02 evidencia de medidas confirmadas. | PostGIS valida geometría. La API conserva áreas declaradas, acceso, derechos y precisión de la representación pública. |
| [E04 · Catálogo y respuesta comercial](Especificacion-funcional/modulos/E04.md) | Sin evaluación directa. Comparte los cálculos de elegibilidad de E06. | Resolver catálogo, enlaces y mensajes contra datos públicos vigentes. Aplicar los límites en SQL y releer antes de abrir el canal. |
| [E05 · Disponibilidad y operaciones](Especificacion-funcional/modulos/E05.md) | Sin evaluación directa. Aporta a E06 hechos sobre disponibilidad y reingreso. | Reservar, liberar, vender y alquilar son transacciones. El servidor asigna versión, ordena bloqueos y conserva el cierre privado. |
| [E06 · Interesados y seguimiento](Especificacion-funcional/modulos/E06.md) | RN31 clasifica la coincidencia y RN33 distingue una novedad que merece revisión. | Verificar consentimiento, pedido, disponibilidad, monto y versión. Persistir una opción única y exigir una acción humana para marcar. |
| [E07 · Contenido y archivos](Especificacion-funcional/modulos/E07.md) | Sin evaluación directa. Entrega a RN08 sólo el indicador de foto apta. | Verificar titularidad, autorización, cantidad, metadatos y vigencia en cada descarga. El video permanece opcional. |
| [E08 · Panel de control](Especificacion-funcional/modulos/E08.md) | Sin evaluación directa. Lee resultados confirmados. | Calcular indicadores por hechos y fecha histórica. Separar las métricas técnicas de las acciones comerciales. |
| [E09 · Operación asistida y portales](Especificacion-funcional/modulos/E09.md) | Sin evaluación directa. Una fila importada sigue el circuito ordinario de E02 o E06. | Conciliar origen y permisos, deduplicar y controlar la baja por canal con evidencia independiente. |
| ET · Transversal | Ejecutar el SDK y las tres tablas como dependencia interna. | Resolver y verificar el lote, validar entradas y salidas, aislar agencias y preparar reversión y métricas. |

## Decisiones aún abiertas

D04 define los requisitos de publicación, D06 define tratamiento de contactos y novedades, D12 propone el control de activación y reversión. El piloto requiere además las autorizaciones existentes. La planificación supone esas decisiones a tiempo.

## Diagramas editables

| Tema | Mermaid | Vector |
| --- | --- | --- |
| Arquitectura | [Fuente](ZEN/diagramas/Arquitectura.mmd) | [SVG](ZEN/diagramas/Arquitectura.svg) |
| Publicacion | [Fuente](ZEN/diagramas/Publicacion.mmd) | [SVG](ZEN/diagramas/Publicacion.svg) |
| Coincidencias | [Fuente](ZEN/diagramas/Coincidencias.mmd) | [SVG](ZEN/diagramas/Coincidencias.svg) |
| Plan | [Fuente](ZEN/diagramas/Plan.mmd) | [SVG](ZEN/diagramas/Plan.svg) |

Los bloques Mermaid se conservan en la arquitectura, las políticas y el backlog. Las especificaciones mantienen sus estados y el modelo entidad-relación. Los procesos relevados son antecedentes del análisis. Esta propuesta no los presenta como automatización ya existente.
