## Purpose

Permitir que la inmobiliaria diferencie las marcas privadas de la ubicación pública y administre únicamente las imágenes de la oferta en curso.

## ADDED Requirements

### Requirement: Ubicación guiada

El panel SHALL distinguir paraje, zona pública y datos privados, permitir continuar sin mapa y conservar los controles de confirmación de la fracción.

#### Scenario: Sin mapa
- **WHEN** se elige mostrar solo el paraje
- **THEN** no se guarda punto público y se conservan las marcas privadas si existían

#### Scenario: Lote
- **WHEN** se informa la superficie ofrecida de un lote
- **THEN** el encargado puede confirmar la fracción sin dibujar y el vendedor ve quién puede hacerlo

### Requirement: Biblioteca por oferta

E07_02 SHALL admitir ofertaId opcional y aplicar el filtro por revisión de origen y agencia antes de paginar. El panel SHALL enviar la oferta en todas las páginas.

#### Scenario: Dos ofertas y revisiones anteriores
- **WHEN** hay archivos de dos ofertas y una segunda agencia
- **THEN** se listan solo los archivos admitidos de la oferta pedida, incluidas sus revisiones anteriores, y un cursor ajeno se rechaza

### Requirement: Carga y selección

El panel SHALL separar los estados por archivo, conservar los aciertos al reintentar, aislar constancias por foto y acción, y distinguir la portada y el orden de hasta 30 elegidas.

#### Scenario: Lote mixto de imágenes
- **WHEN** se carga un JPG válido junto a un WebP y un PNG de más de 10 MiB
- **THEN** solo se envía el JPG y cada error admite corrección individual

#### Scenario: Permiso y selección
- **WHEN** se cancela una constancia y se abre otra foto o acción
- **THEN** se exige una nueva constancia y quitar una foto de la selección no revoca el permiso

#### Scenario: Continuar
- **WHEN** se guarda el orden autorizado o se continúa sin fotos
- **THEN** se abre Revisión de la misma oferta una vez confirmado cualquier cambio
