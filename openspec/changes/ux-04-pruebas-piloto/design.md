# Design

> Registro de la etapa original. Consultá el [índice de UX-01](../../../knowledge-base/entrega/UX-01.md) para distinguir la versión integrada, los cambios en revisión y las tareas abiertas.

## Context

Plan de implementación de InmoRural, semana 6 y anexos 2 a 4. Candidata UX-01 a UX-03. La versión de referencia se identifica por separado del ensayo con personas.

## Goals / Non-Goals

Validar el flujo, medir sin inventar observaciones y decidir la preparación técnica para el piloto. No habilitar el piloto, usar datos de clientes ni cambiar perfiles.

## Decisions

Conservar evidencias por escenario y versión. Ensayar en entornos aislados. Separar espera de procesamiento y de respuesta del encargado. Una ayuda del encargado dentro de sus funciones no equivale a una pista del moderador. No inferir resultados de campo a partir de Playwright.

```mermaid
flowchart TD
  T16[Ubicación y fotos] --> T21[Pruebas integrales]
  T20[Revisión y envío] --> T21
  T01[Seis casos iniciales] --> T22[Seis personas nuevas]
  T20 --> T22
  T21 --> T23[Corregir y repetir]
  T22 --> T23
  T23 --> T24{Decisión del piloto}
  T24 -->|Faltan pruebas o hay bloqueos| P[Aplazar]
  T24 -->|Aprobación y vuelta ensayada| A[Una agencia con datos ficticios]
  A --> D[Control del día 1 y del día hábil 5]
```

## Risks / Trade-offs

Emulación, dobles de servicios y exploración técnica se rotulan. Toda posible pérdida de datos detiene la salida. Conservar versiones y no revertir el esquema sobre información real.

## UI Mockups

Decision: no (no UI)

Esta etapa verifica las pantallas ya aprobadas de UX-01, UX-02 y UX-03 con sistema revisión 7. Los instrumentos son material de trabajo de Calidad independiente del panel. Si hace falta rediseñar una pantalla se someterá a revisión.
