# Proposal

## Why

Hoy no se puede reservar, vender ni alquilar desde el sistema: una propiedad comprometida sigue figurando como disponible. C-12 hace que deje de ofrecerse, y su estado de disponibilidad es lo que esperan C-13, C-16, C-19 y C-21. D05 quedó aprobada ([M20](../../../knowledge-base/11_cambios_sobre_r14s6.md)) y C-08 ya está en `develop`.

## What Changes

- **Reservar** una oferta publicada y disponible (encargado o vendedor). Una sola reserva activa, sin vencimiento.
- **Liberar** la reserva con motivo (solo encargado). Conserva la visibilidad: una oculta no vuelve a verse.
- **Cerrar** como venta o alquiler según la operación (solo encargado), consumiendo la reserva o de forma directa sobre una publicada disponible.
- **Importe de venta privado**, opcional al cerrar, con correcciones que conservan el historial (solo encargado).
- **Reofertar** desde una cerrada o retirada: otra referencia, mismo inmueble, borrador con precio pendiente.
- **Historial comercial** de la oferta, sin importes.
- Pantallas para lo anterior en el detalle de la propiedad, con maqueta aprobada antes de construirlas.
- Una oferta reservada se puede seguir enviando y aprobando para corregir sus datos (decisión 1 de [design.md](design.md)).

Fuera de alcance: ocultar y retirar (C-13), ficha pública y QR (C-16), respuesta comercial (C-09 y C-19), señas o cobros.

## Capabilities

### New Capabilities

- `disponibilidad-de-ofertas`: reservar, liberar, cerrar, reofertar y consultar el historial comercial.
- `importes-de-cierre`: importe privado de una venta, quién lo ve y cómo se corrige.

### Modified Capabilities

Ninguna. Reutiliza `comandos-repetibles` y `aislamiento-agencias` sin cambiar sus requisitos. La revisión (C-08) se hizo en modo ODD y no tiene spec.

## Impact

- **Base:** migración `0011` (la `0009` y la `0010` ya están tomadas por otras fichas) con `reserva`, `cierre` e `importe_cierre`, con seguridad por fila.
- **API:** E05_01 a E05_08 en `apps/api/inmorural_api/disponibilidad/`. La matriz de permisos ya las incluye. El contrato no cambia.
- **Web:** `apps/web/disponibilidad/`.
- **Fuera de la zona de la ficha:** `apps/web/cartera/` (acciones en el detalle y estado) y `apps/web/revision/` (decisión 1).
- **Gobernanza ALTO:** propuesta aprobada por Giuliano Espejo el 2026-12-28. Maqueta aprobada el mismo día.
