# Proposal

> Actualizada el 2026-12-30 con `develop` en `1ea3f21`. Sus dependencias ya están unidas. Propuesta y maqueta aprobadas por `m2` ese día. D07 se usa como está propuesta en el PR 52 y D12 como en el PR 51.

## Why

Una propiedad también se anuncia fuera del sistema. Al reservarla o venderla, InmoRural deja de ofrecerla, pero el aviso externo sigue a la vista hasta que alguien lo saca, y hoy nada dice quién ni si ya lo hizo. Además falta comprobar el circuito completo en dos teléfonos antes del cierre del piloto.

## What Changes

- **Canales:** cada inmobiliaria carga hasta dos canales de ensayo, con titular, suplente y plazo. Sin alguno de los tres, el canal queda bloqueado.
- **Bajas por canal:** cuando una propiedad deja de ofrecerse, queda una baja pendiente en cada canal. El titular o el suplente la confirma con una constancia escrita. Sin constancia, sigue pendiente.
- **Guía manual y planilla de control** en `docs/operacion/`: alta, cambio, baja, paso a manual y vuelta.
- **Recorrido completo** de un campo, una casa y un lote, con dos inmobiliarias y dos teléfonos, desde el alta hasta la reserva. Incluye las fotos, compartir la respuesta y compararla con los dos catálogos.

Fuera de alcance: conectarse a portales, publicar o borrar avisos, enviar recordatorios, importar planillas, conciliar las once referencias (B56) y ensayar la vuelta atrás (C-24b).

## Capabilities

### New Capabilities

- `canales-de-publicacion`: canales de la inmobiliaria, sus responsables y cuándo quedan bloqueados.
- `bajas-por-canal`: bajas pendientes, constancia y vencimiento.
- `circuito-comercial`: recorrido de aceptación en dos teléfonos y guía de operación.

### Modified Capabilities

Ninguna. Reutiliza `comandos-repetibles`, `aislamiento-agencias` y `disponibilidad-de-ofertas`.

## Impact

- **Base:** una migración, hoy la `0022`: `canal` y `baja_canal`, con seguridad por fila, y en `oferta` el momento desde el que no se ofrece, que mantiene la base.
- **Contrato:** E09_02, E09_04, E09_05 y E09_06 dejan de estar postergadas, con menos alcance, en un PR propio.
- **API y web:** `apps/api/inmorural_api/canales/` y `apps/web/canales/`.
- **Fuera de la zona:** la entrada «Canales» del menú y el recuadro en el detalle de la propiedad (`apps/web/cartera/`), la matriz de permisos y los cupos (`auth/`, `limites/`).
- **Documentación:** `docs/operacion/` y un cambio nuevo en [11](../../../knowledge-base/11_cambios_sobre_r14s6.md).
- **Gobernanza MEDIO.** **Bloqueo de cierre:** D07, propuesta en el [PR 52](https://github.com/cachi001/inmo-rural/pull/52) y sin acordar.
