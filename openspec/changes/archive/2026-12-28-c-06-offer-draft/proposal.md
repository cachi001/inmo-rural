# Cargar y editar borradores de oferta (C-06)

## Why

Hoy una inmobiliaria puede ingresar, pero `/panel/<inmobiliaria>` está vacío. C-06 permite cargar una propiedad como borrador y editarla sin que dos personas se pisen. De esto depende C-08 (aprobar y publicar).

## What Changes

- API: inmuebles, ofertas, borrador, revisiones y conciliación por clave (E02_01–E02_06, E02_08, E02_09 y ET_01).
- Web: cartera, detalle y editor de datos, iguales a las maquetas de C-04. La cartera reemplaza la pantalla provisoria.
- Casas incluidas (M10 revisado el 2026-12-28): superficie cubierta, terreno opcional, precio total o «a consultar».
- Importes en formato argentino con lectura visible antes de guardar; precio total y por hectárea separados.
- Contrato (PR propio): cuatro textos opcionales en `Edicion` (`uso_actual`, `acceso`, `agua`, `mejoras`) y un `resumen` en `Oferta` para poder mostrar la lista.
- Migración 0006: cuatro columnas en `revision`.

Fuera: ubicación (C-10), fotos (C-11), enviar a revisión y publicar (C-08), «precio mínimo aceptado» (sin ficha).

## Capabilities

### New Capabilities
- `cartera-de-ofertas`: cargar, buscar y leer inmuebles y ofertas internas de la propia inmobiliaria.
- `borrador-de-oferta`: guardar y editar el borrador con versión, precios y medidas sin ambigüedad.
- `comandos-repetibles`: repetir un pedido sin repetir su efecto y conciliar un resultado incierto.

### Modified Capabilities
- Ninguna.

## Impact

- **Zona:** `apps/api/inmorural_api/ofertas/` y `apps/web/cartera/`.
- **Fuera de la zona:** `Definitiva/anexos/openapi.json`, `packages/cliente/`, `knowledge-base/` (M10, RN09 y visión), la ficha en `CHANGES.md`, la migración en `apps/api/inmorural_api/db/`, las rutas de `apps/web/app/(privado)/panel/[slug]/` y el marco del panel en `apps/web/comun/`.
- **Choque posible:** C-14 también agrega migraciones y pantallas del panel; quien une segundo renumera y reutiliza el marco.
- **Dependencias nuevas:** ninguna prevista.
- **Gobierno:** ALTO. No se escribe código hasta que Emiliano apruebe propuesta y maqueta.
