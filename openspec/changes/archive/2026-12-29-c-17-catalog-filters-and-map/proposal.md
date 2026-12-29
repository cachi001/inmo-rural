# Catálogo con filtros y mapa (C-17)

## Why

Hoy una propiedad publicada solo se ve si alguien manda su enlace. El visitante necesita recorrer lo que ofrece una inmobiliaria, quedarse con lo que le sirve y ver dónde queda.

## What Changes

- **Catálogo por inmobiliaria** en `/<inmobiliaria>`, sin sesión, con sus propiedades publicadas y disponibles.
- **Filtros** por tipo, operación, zona, superficie, presupuesto y moneda. Quedan en la dirección: se pueden compartir y sobreviven a recargar.
- **Lista y mapa** con las mismas propiedades. Al cambiar de vista se conservan los filtros.
- **Mapa solo con la zona pública.** Las que no la tienen siguen en la lista, y el mapa dice cuántas faltan.
- **Si el mapa se cae**, la lista y las fichas se usan igual. Si fallan los datos, se avisa.
- Cada resultado abre la ficha pública que ya existe.
- **Sin indexar** (`noindex`), como el resto del sitio público.

**Pasa a otras fichas:** fotos (C-11b), comprobar que una baja no aparece, índices y tiempos (C-18b), y límites por inmobiliaria (C-18c).

**Fuera del alcance:** buscar en todas las inmobiliarias a la vez, portada, menú y pie públicos, buscar al mover el mapa, guardar búsquedas, similares y elegir el orden.

## Capabilities

### New Capabilities

- `catalogo-publico`: buscar y recorrer, en lista o en mapa, lo publicado y disponible de una inmobiliaria.

### Modified Capabilities

Ninguna. `GET /publico/{slug}/ofertas` (E04_01) y `PaginaFicha` ya están en el contrato y no cambian.

## Impact

- **API:** `apps/api/inmorural_api/catalogo/`, nuevo.
- **Web:** `apps/web/catalogo/`, nuevo, y la ruta `apps/web/app/(sitio)/[slug]/`.
- **Fuera de la zona:** una migración en `db/` con dos funciones de lectura; `apps/web/proxy.ts`, para el aviso sin servicio y el dominio del mapa; y `comun/csp.ts`, que sí figura en la zona. No cambian tablas ni permisos existentes.
- **Dependencias nuevas:** ninguna. MapLibre ya está.
- **Cruces:** C-13, C-15 y C-16 también agregan migraciones, y C-16 también habilita el mapa en páginas públicas. Quien une segundo se rebasa y renumera.
- **Antes de producción:** la respuesta escrita del IGN sobre el uso comercial del mapa.
