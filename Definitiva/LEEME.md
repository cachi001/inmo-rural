# Coevo Inmobiliarias · Piloto Romero · Documentación vigente

Base para la fundación del proyecto, consolidada el 26 de diciembre de 2026 desde la especificación **R14-S6**.

**Estado:** las once decisiones de Romero, la aceptación integrada y la autorización del piloto siguen pendientes. Todavía no hay una aplicación del piloto construida.

## Orden de lectura

| Archivo | Qué contiene | Estado |
| --- | --- | --- |
| [01 Funcional](01-Funcional.md) | Alcance, perfiles, procesos, estados y fallas | Vigente |
| [02 Reglas](02-Reglas-de-negocio.md) | Las 50 reglas de negocio | Vigente |
| [03 Módulos](03-Modulos.md) | E01–E09 y transversales | Vigente |
| [04 API](04-API.md) | Contratos y permisos | Vigente |
| [05 Datos](05-Datos.md) | Modelo y campos por tabla | Vigente |
| [06 Publicación](06-Publicacion-y-RN08.md) | Publicación y decisión en ZEN | Vigente |
| [07 Arquitectura](07-Arquitectura.md) | Componentes, carga y recuperación | Vigente |
| [08 Plan](08-Plan-y-backlog.md) | Presupuesto, sprints y backlog | Vigente |
| [09 Decisiones](09-Decisiones-pendientes.md) | Lo que falta validar | Pendiente |
| [10 Pruebas](10-Pruebas-y-control.md) | Criterios, control y 43 casos | Vigente |
| [11 Observabilidad](11-Propuesta-observabilidad.md) | Monitoreo y logs | Propuesta |
| [12 Seguridad](12-Propuesta-seguridad.md) | Falencias y orden de mejoras | Propuesta |
| [Anexos](anexos/) | Contratos para máquina, fichas, manual en PDF y diagramas BPMN | |

## Decisiones técnicas tomadas fuera de R14-S6

Definidas el 26 de diciembre de 2026; la fundación debe registrarlas:

- API y trabajador en **Python**, con logs en **structlog**.
- Web en **Next.js**, con logs de servidor en **pino**.

## Material de apoyo

- [Laboratorios de ZEN](laboratorio-zen/LEEME.md): pruebas ejecutables de las reglas de negocio.
- [Planillas y auditoría](anexos/planillas-y-auditoria.zip): planillas de control y trazabilidad de S6, y auditoría de la aplicación actual con sus hallazgos.

## Qué no está acá

El historial de auditorías, las versiones anteriores y el resto de los laboratorios se quitaron del repositorio el 26 de diciembre de 2026. Siguen en el historial de Git, en el commit `a2f12c8`. Donde estos documentos nombran un archivo que no aparece en esta carpeta, se refieren a la especificación R14-S6 de ese commit; las planillas están en el ZIP.
