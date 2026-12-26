# Coevo Inmobiliarias · Revisión R3 para Romero

**Decisión propuesta.** Presupuestar hasta el piloto en S23 y condicionar la distribución a la evidencia de B64 y al acuerdo de D11. Usar PostgreSQL y PostGIS en el recorrido normal. Reservar Redis para un caso que se justifique con mediciones. Se preservan los documentos anteriores.

[Informe de decisión](Coevo-Plan-R3.pdf) · [Planilla editable](Backlog-MVP/outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Coevo-MVP-R3.xlsx) · [Especificación funcional](Especificacion-funcional/LEEME.md) · [Backlog completo](Backlog-MVP/Backlog-MVP-Coevo.md)

| Alcance | Sprints | Semanas | Trabajos | Horas | Equipo USD | Entorno USD | Total USD |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Preparación | S01–S22 | 44 | 80 | 1.825 | 55.390,00 | 1.144,60 | 56.534,60 |
| Piloto Romero | S23 | 2 | 2 | 43 | 1.220,00 | 57,23 | 1.277,23 |
| Acumulado con piloto | S01–S23 | 46 | 82 | 1.868 | 56.610,00 | 1.201,83 | 57.811,83 |
| Adicional distribuido | S24–S29 | 12 | 12 | 411 | 12.620,00 | 1.106,04 | 13.726,04 |
| Acumulado con salida | S01–S29 | 58 | 94 | 2.279 | 69.230,00 | 2.307,87 | 71.537,87 |
| Adicional video | S21–S23 | 0 extra | 3 | 45 | 1.360,00 | 0,00 | 1.360,00 |
| Cuatro opciones | S30–S31 | 4 extra | 4 | 143 | 4.370,00 | 368,68 | 4.738,68 |
| Todo activado | S01–S31 | 62 | 101 | 2.467 | 74.960,00 | 2.676,55 | 77.636,55 |

Los acumulados ya incluyen sus componentes. El costo de equipo suma horas por perfil. El entorno se asigna por ventana. La estimación no incluye precios de los servicios opcionales ni soporte posterior. Los supuestos se pueden editar en la hoja Tarifas. Elegir escenarios en Presupuesto. El PDF y los CSV son la foto del escenario inicial.

## Cómo revisar el alcance

1. **Producto y Romero.** Revisar [historias](Especificacion-funcional/Historias.csv), [decisiones pendientes](Backlog-MVP/Decisiones-R3.csv) y [reglas por módulo](ZEN/Matriz-reglas.md). Validar D04, D06 y D12 antes de aceptar la versión. D17 autoriza el piloto y D18 el tráfico.
2. **Planificación.** Usar [calendario](Backlog-MVP/Sprints-R3.csv), [101 tareas](Backlog-MVP/Backlog-MVP-Coevo.csv), [19 incrementos](Backlog-MVP/Incrementos-R3.csv) y [trazabilidad](Especificacion-funcional/Trazabilidad.csv) para asignar trabajo. Las historias, reglas y hallazgos se referencian por código. Los CSV usan punto y coma como separador y UTF-8.
3. **Ingeniería.** Leer [arquitectura objetivo](Analisis-funcional-BPMN/Arquitectura-objetivo.md), [decisiones de infraestructura](Infraestructura/Arquitectura-R3.md), [controles funcionales por falla](Especificacion-funcional/Infraestructura.md), [contrato OpenAPI](Especificacion-funcional/api/openapi.json), [modelo PostgreSQL y PostGIS](Especificacion-funcional/datos/Modelo.md) y [políticas de ZEN](ZEN/Politicas.md).
4. **Calidad y operaciones.** Planificar [52 pruebas](Especificacion-funcional/Pruebas-de-integracion.csv) y registrar cada ejecución en [evidencias](Especificacion-funcional/Evidencias-R3.csv). El [laboratorio anterior](Infraestructura/Resultados-laboratorio.json) usa datos sintéticos. Las pruebas funcionales y de recuperación siguen pendientes.

## Diagramas editables

- [Ruta por sprint y condiciones de avance](Backlog-MVP/Backlog-MVP-Coevo.md) · [Mermaid](ZEN/diagramas/Plan.mmd) · [SVG](ZEN/diagramas/Plan.svg)
- [Arquitectura con degradación controlada](Infraestructura/Arquitectura-R3.md) · [Mermaid](Infraestructura/Arquitectura.mmd) · [SVG](Infraestructura/Arquitectura.svg)
- [Relaciones, secuencia y estados de los nueve módulos](Especificacion-funcional/LEEME.md)

**Alcance documental.** Basado en la revisión 21a9866 del proyecto, las especificaciones y el backlog R2 de ZEN, y el estudio de infraestructura R3. Es una propuesta funcional y económica. No se comprobó la última versión remota ni se desplegaron cambios en el sistema. Las tarifas y los recursos provienen de las hipótesis anteriores. Confirmar costos con proveedores y ajustar capacidad con datos reales.
