# C-18b: la búsqueda cumple los tiempos

## Why

El catálogo (C-17) recorre todo lo publicado de la inmobiliaria en cada pedido, aunque muestre 25 propiedades. Con 10.000 publicadas tarda unos 110 ms en la base, y las dos conexiones reservadas para visitantes atienden unos 12 pedidos por segundo entre todos. Una visita hace dos pedidos. La ficha pide que la búsqueda cumpla los tiempos y que una baja no aparezca, antes de poner cupos (C-18c) y de la prueba comercial (C-24a).

## What Changes

- Dos índices: uno con lo publicado y disponible en el orden de la lista, y otro espacial (GiST) sobre el punto **público**.
- `catalogo_publico` se reescribe para dejar de leer al completar la página. Conserva la firma, las columnas, los filtros, el orden y el cursor.
- La cantidad de ofertas sin zona (`sin_punto`) se calcula solo cuando se pide una ventana del mapa. Sin ventana, la respuesta no la trae. El contrato ya la declara opcional y la web no la usa.
- Un ensayo de carga repetible con datos inventados: dos inmobiliarias de tamaño desigual y 20 usuarios. Deja planes, p50, p95, p99 y errores.
- Pruebas de que una oferta oculta, retirada o con el permiso vencido deja de salir en la lista y en la ventana en el pedido siguiente.

Los índices solos no alcanzan: agregados a la función actual, los tiempos no cambian (ver `design.md`).

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `catalogo-publico`: suma los tiempos, las bajas y el costo de la ventana, y precisa cuándo se informa `sin_punto`.

## Impact

- Base: una migración, la siguiente a la `0016` de C-13. No cambia tablas ni datos.
- API: `apps/api/inmorural_api/catalogo/` (`sin_punto` pasa a opcional) y sus pruebas en `apps/api/pruebas/db/`.
- Web: sin cambios.
- Depende de que C-13 (PR 45) esté unida a `develop`: su migración rehace la misma función.
- Fuera de alcance: cupos por agencia y capacidad para bajas (C-18c), el mapa de la web y la carga de todo el sistema (B93).
