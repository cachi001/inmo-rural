## Context

> Registro de la etapa original. Consultá el [índice de UX-01](../../../knowledge-base/entrega/UX-01.md) para distinguir la versión integrada, los cambios en revisión y las tareas abiertas.

La regla previa permitía enviar una revisión que después no admitía registrar el permiso. El usuario autorizó el cambio de regla para UX-03 el 31/12/2026.

## Goals / Non-Goals

Conservar la independencia entre borrador, permiso, envío, publicación y reserva. Solicitudes internas sin mensajería, sin concesión automática y sin datos reales.

## Decisions

Usar E02_12 para solicitar la difusión, bajo la misma comprobación de sesión, versión, bloqueo y clave de reintento del envío. En la revisión se registra la versión resultante del pedido. Al avanzar la versión, el pedido ya no está vigente. La decisión del propietario sigue en E02_10 con constancia y fecha. Se conserva el permiso al guardar datos idénticos según la regla anterior. La vista de edición recibe destinos internos limitados.

```mermaid
flowchart TD
  R[Revisión] -->|Faltantes| C[Corregir el campo]
  C -->|Guardar| R
  R -->|Sin permiso| P[Pedido al encargado]
  P -->|Denegado| B[Borrador bloqueado]
  P -->|Cambio de versión| R
  P -->|Autorizado| L[Lista para enviar]
  R -->|Permiso registrado| L
  L -->|Envío manual| E[En revisión]
  E -->|Devolver con motivo| C
  E -->|Aprobar y validar| A[Versión aprobada]
```

## UI Mockups

- Design system revision: 7
- Decision: provided (2026-12-31)
- Mockups: [Revisión 1](https://cortezalberto.github.io/inmorural-maquetas/carga/revision/index.html) · [Fuentes y recorrido](mockups/README.md)
- Approval: approved (2026-12-31, by user)
- Preview: rendered (2026-12-31, ver el índice de maquetas)
- Visual verify: differences (2026-12-31) · [Comparación y pruebas](mockups/verify/README.md)

Para colaboradores, vendedores y encargados. Cuarto paso, resumen por sección, pendientes accionables, autorización, decisión con motivo y resultado en 390 × 844 y 1440 × 900. Se conservan el marco, la bandeja y los controles del sistema. Fotos y mapa siguen siendo opcionales.

## Risks / Trade-offs

Una edición concurrente obliga a actualizar. Las fichas históricas enviadas sin permiso requieren devolución. Una ficha oculta seguirá oculta al aprobar.

## Migration Plan

Migración aditiva de Alembic, API, cliente y panel. Reversión en orden inverso, preservando decisiones ya registradas. Pruebas en base aislada.

## Open Questions

Queda fuera de alcance la notificación externa al propietario.
