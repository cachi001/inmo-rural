## Context

> Registro de la etapa original. Consultá el [índice de UX-01](../../../knowledge-base/entrega/UX-01.md) para distinguir la versión integrada, los cambios en revisión y las tareas abiertas.

La pantalla de alta pedía elegir la identidad y presentaba todos los campos comerciales al mismo tiempo. La navegación posterior terminaba en el detalle. El editor actual ya dispone de claves idempotentes, control de versión y comparación de conflictos.

## Goals / Non-Goals

Dar al personal sin experiencia un recorrido por etapas. Mostrar qué falta para enviar sin impedir el guardado parcial. Mantener el modelo de datos y las reglas vigentes. Quedan fuera la galería, la ubicación, los permisos, la publicación y la medición con seis personas.

## Decisions

El alta reutiliza cargarPropiedad y la edición guardarBorrador. La ruta de edición vuelve a leer la oferta, con sus datos fijos y versión. El estado inicial del selector de loteo queda vacío. La vista previa usa los conversores decimales existentes. Las ayudas locales orientan, la decisión de envío sigue en Revisión. Se conserva el acceso al detalle, incluso cuando existe un atajo de edición.

```mermaid
flowchart TD
  A[Identificación] --> B{Alta confirmada}
  B -->|Seguir| C[Datos del borrador]
  B -->|Salir| D[Propiedades]
  B -->|Error| A
  D -->|Continuar| C
  C --> E{Edición confirmada}
  E -->|Continuar| F[Ubicación]
  E -->|Salir| D
  E -->|Error o conflicto| C
```

## UI Mockups

- Design system revision: 7
- Decision: provided (2026-12-31)
- Mockups: [revisión 1](https://cortezalberto.github.io/inmorural-maquetas/carga/datos/index.html) · [capturas y procedencia](mockups/README.md)
- Approval: approved (2026-12-31, by user) para Datos y Borradores
- Preview: rendered (2026-12-31, ver el índice de maquetas)
- Visual verify: differences (2026-12-31) · [comparación y capturas](mockups/verify/README.md)

Personal de inmobiliarias en escritorio de 1440 × 900 y móvil de 390 × 844. Vistas de inicio, datos y cartera, con selección, guardado, errores, bloqueo por guardado parcial y conflicto. Se reutilizan la marca, los tokens y controles del panel, sin trasladar los rótulos del simulador ni inventar evidencia de fotos, permisos o fechas.

## Risks / Trade-offs

La API puede confirmar el bien antes que la oferta. Se mantienen el bloqueo parcial y la recuperación del editor. Una navegación con cambios locales requiere una decisión. La información visible en la cartera depende del resumen del servidor.

## Migration Plan

Desplegar y revertir con la web. Sin migrar datos. Verificar con la API y usuarios de prueba antes de habilitar el piloto.

## Open Questions

Quedan pendientes las mediciones con operadores, la validación del alcance de permisos y la aprobación de las demás pantallas.
