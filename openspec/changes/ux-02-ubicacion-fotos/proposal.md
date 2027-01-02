## Why

La inmobiliaria necesita entender qué ubicación verá el público y qué fotos quedaron asociadas. Hoy se ofrecen archivos de toda la agencia y una constancia cancelada puede permanecer al cambiar de imagen.

## What Changes

- Continuar el recorrido de Datos con Ubicación, Fotos y la entrada a Revisión.
- Diferenciar paraje, mapa público, puntos privados, contorno opcional y fracción de lote.
- Filtrar E07_02 por oferta, aplicar el mismo alcance al cursor y conservar el listado general sin filtro.
- Separar subida, procesamiento, permiso, selección, orden y portada. Aislar cada constancia.

## Capabilities

### New Capabilities

- `ubicacion-y-galeria`: ubicación y selección de fotos guiadas por oferta.

### Modified Capabilities

Sin cambios a las reglas de autorización, asociación, publicación ni al almacenamiento.

## Impact

Panel web, API de archivos, contrato y cliente generado, pruebas de PostgreSQL, navegador y Vitest. Continuación local de UX-01 en la misma rama autorizada. Sin despliegue.
