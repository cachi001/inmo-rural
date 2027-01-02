# Revisión y envío con permiso

## Why

El vendedor puede enviar un borrador que el encargado debe devolver para registrar la difusión. Los avisos de datos incompletos agrupan faltantes distintos. La etapa T17 a T20 corrige el circuito sin enviar mensajes externos.

## What Changes

- **BREAKING** E02_12 exige autorización de difusión al enviar. Incorpora la acción de solicitarla para el borrador completo y la bandeja muestra pedidos de la versión vigente.
- Revisión permite corregir el campo preciso, volver a verificar, enviar una sola vez y ver el motivo de una devolución.
- El encargado decide con constancia. Se conservan la revisión anterior publicada, los estados de disponibilidad y las restricciones de cada perfil.

## Capabilities

### New Capabilities

- `revision-guiada` cubre la verificación, el pedido de difusión y la entrega al encargado.

### Modified Capabilities

## Impact

Panel, API, contrato, cliente y migración aditiva de revisión. Pruebas aisladas por agencia. Sin despliegues ni cambios en las cuentas reales.
