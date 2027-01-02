## Context

> Registro de la etapa original. Consultá el [índice de UX-01](../../../knowledge-base/entrega/UX-01.md) para distinguir la versión integrada, los cambios en revisión y las tareas abiertas.

Continuación local de UX-01. La web consulta archivos a nivel de agencia y conserva la constancia al cambiar de acción. El mapa ya distingue tres marcas y se debe respetar la ubicación exacta bloqueada.

## Goals / Non-Goals

Guiar a vendedores y encargados entre Datos y Revisión, sin cambiar permisos, perfiles, publicación, revocación ni almacenamiento. No se envían mensajes a terceros.

## Decisions

Filtrar la oferta en E07_02 por archivo.revision_origen_id, sin depender de la selección ni de la última revisión. Mantener el endpoint general sin filtro para los consumidores previos. Reusar las claves al reintentar la misma subida. El servidor sigue verificando pertenencia, autorización y versión al guardar. La galería previsualiza solo copias habilitadas.

```mermaid
flowchart TD
  D[Datos] --> U[Ubicación]
  U -->|Con o sin mapa| F[Fotos de la oferta]
  F -->|Sin fotos| R[Revisión]
  F --> S[Subida por archivo]
  S -->|Error| T[Reintentar una foto]
  T --> S
  S --> P[Procesamiento]
  P --> A[Autorización del encargado]
  A --> E[Elegir, ordenar y marcar portada]
  E -->|Guardar| R
```

## UI Mockups

- Design system revision: 7
- Decision: provided (2026-12-31)
- Mockups: [revisión 1](https://cortezalberto.github.io/inmorural-maquetas/carga/ubicacion/index.html) y [fuentes](mockups/README.md)
- Approval: approved (2026-12-31, by user) para Ubicación, lotes, Fotos y reintentos con mapa y controles reales
- Preview: rendered (2026-12-31, ver el índice de maquetas)
- Visual verify: differences (2026-12-31) · [Comparación y resultados](mockups/verify/README.md)

Escritorio 1440 × 900 y celular 390 × 844. Conservar el marco de la cartera, tokens, mapa real, controles de autorización del encargado y restricciones de lectura. Mostrar pendientes, progreso individual, portada y salida sin imágenes.

## Risks / Trade-offs

Una revocación concurrente invalida la selección. El listado puede cambiar mientras se procesa una imagen. No asumir una autorización por la sola subida ni anunciar solicitudes de permiso que el sistema no envía.

## Migration Plan

Instalar primero el filtro de API y después el cliente regenerado y la web. No se necesita modificar la base. Para revertir, retirar antes el cliente nuevo.

## Open Questions

El envío de solicitudes de autorización y la política de permisos siguen fuera de esta entrega.
