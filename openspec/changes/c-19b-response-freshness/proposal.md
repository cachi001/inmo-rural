# Proposal

## Why

Quien responde desde un teléfono no puede entregar un texto que otro teléfono ya dejó viejo, ni quedar sin saber si la copia salió. Además, la entrada pública sigue siendo una pantalla provisoria y la maqueta aprobada de C-04 tiene portada, páginas y «Recorrido 3D» que no existen.

## What Changes

- Respuesta: ante un resultado incierto al preparar o copiar, la web consulta `ET_01` con la misma clave antes de pedir un reintento. Se prueban reserva, retiro y cambio de precio desde otra sesión.
- Catálogo general: operación pública nueva (`E04_07`, `GET /api/v1/publico/ofertas`) con lo publicado y disponible de **todas** las inmobiliarias activas, y la página `/propiedades`. Es una excepción a la regla 1 (separar siempre por agencia), aprobada por `m1` el 2026-12-29.
- Portada en `/`, «Nosotros» (`/nosotros`), «Sumá tu inmobiliaria» (`/sumar`), menú y pie, según las maquetas de C-04. La portada reemplaza la pantalla provisoria.
- «Recorrido 3D» en `/<inmobiliaria>/<referencia>/recorrido`, con Argenmap y sin contorno ni medidas (aprobado por `m1` el 2026-12-29).
- Las inmobiliarias no pueden usar como identificador el nombre de una página pública.

Fuera: foto satelital y relieve, contorno y lotes en el visor, orden y rango de precio con histograma de la maqueta, búsqueda por nombre o referencia, cupos (C-18c).

## Capabilities

### New Capabilities
- `catalogo-general`: lista pública de lo publicado y disponible de todas las inmobiliarias.
- `portada-publica`: portada, páginas informativas, menú y pie.
- `recorrido-3d`: vista inclinada de la ubicación pública de una ficha.

### Modified Capabilities
- `respuesta-copiable`: conciliación de un resultado incierto y bloqueo entre dos sesiones.
- `alta-de-agencias`: identificadores reservados.

## Impact

- API: `catalogo/`, `plataforma/` (identificadores), migración `0020` con una función `SECURITY DEFINER` y un índice.
- Contrato: `Definitiva/anexos/openapi.json`, `packages/cliente` y una fila en `knowledge-base/11`.
- Web: `app/(sitio)/`, `inicio/`, `catalogo/`, `respuesta/`, `visor/`, `publico/`, `comun/`, `proxy.ts`.
- Fuera de la zona de la ficha: `catalogo/`, `plataforma/`, `db/migraciones/`, `comun/Encabezado.tsx` y `Menu.tsx`, `proxy.ts`, el contrato.
