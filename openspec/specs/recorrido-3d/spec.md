# recorrido-3d Specification

## Purpose

Que un visitante vea un terreno o un loteo sobre su imagen y relieve, y que el equipo lo marque, sin exponer lo que no tiene permiso.

## Requirements

### Requirement: Cuándo hay recorrido
El recorrido SHALL existir solo para una oferta publicada y disponible, de una inmobiliaria activa, con punto público. Las reglas de 404 y 410 son las de la ficha.

#### Scenario: Oculta, retirada o sin permiso
- **WHEN** la oferta está oculta, es borrador o su exacta no tiene permiso vigente
- **THEN** responde 404; si está retirada, 410

#### Scenario: Reservada, cerrada o sin ubicación
- **WHEN** la oferta está reservada o cerrada, o no tiene punto público
- **THEN** no hay recorrido ni botón

### Requirement: Contorno solo con permiso del propietario
El contorno de la revisión publicada SHALL entregarse solo si esa revisión es exacta y tiene un permiso vigente para su entrada. MUST NOT entregarse el punto privado ni el contorno de un borrador. Con contorno, se muestran los lados de lo elegido, rotulados como aproximados según el dibujo.

#### Scenario: Aproximada
- **WHEN** la ubicación es aproximada, aunque haya contorno
- **THEN** se ve la zona rotulada como aproximada y ninguna coordenada del contorno llega al navegador

#### Scenario: Permiso revocado o vencido
- **WHEN** el permiso se revoca o vence
- **THEN** el contorno deja de entregarse

### Requirement: Lotes de un mismo loteo
Si la propiedad es un lote de un loteo, el recorrido SHALL mostrar los lotes publicados del mismo loteo y de la misma inmobiliaria, cada uno con número y estado, y con precio solo los disponibles. Una propiedad suelta se muestra sola. Desde una ubicación aproximada MUST NOT nombrarse ningún otro lote, porque la ficha de un vecino exacto diría dónde está.

#### Scenario: Elegir un lote
- **WHEN** se toca un lote o su fila
- **THEN** se resalta y se ven su número, estado, precio si está disponible y el enlace a su ficha

#### Scenario: Ocultos y otras agencias
- **WHEN** un lote está en borrador, oculto, retirado, sin permiso de exacta o es de otra inmobiliaria
- **THEN** no aparece

#### Scenario: Desde una aproximada
- **WHEN** la propiedad pedida es un lote con ubicación aproximada
- **THEN** se muestra sola, sin lista ni referencias de otros lotes

### Requirement: Imagen, relieve y controles
El mapa SHALL usar MapLibre con la imagen de Esri cuando hay clave, y si no, IGN y Sentinel-2; el relieve es el de AWS. Cada fuente MUST mostrar su crédito. La vista SHALL permitir moverse en todas direcciones, girar, inclinar, acercar y volver a la ficha, y respetar la preferencia de reducir movimiento.

#### Scenario: Sin clave
- **WHEN** no está configurada ESRI_API_KEY
- **THEN** el recorrido funciona con las fuentes abiertas

### Requirement: Ficha al costado del recorrido
El recorrido SHALL mostrar la ficha pública de lo elegido junto al mapa, leída de la misma API que la ficha; de un lote reservado o cerrado solo el aviso. En pantallas angostas empieza plegada y se abre al elegir un lote. El mapa MUST NOT alejarse de la propiedad y sus alrededores.

#### Scenario: Elegir un lote
- **WHEN** se toca un lote en la lista o en el mapa
- **THEN** se abre su ficha

### Requirement: Marcar con vista satelital
La pantalla de ubicación SHALL permitir ver el mapa satelital y ponerlo a pantalla completa mientras se marca el contorno, con el crédito de la fuente que se ve.

#### Scenario: Cambiar de fondo
- **WHEN** se elige «Ver satélite»
- **THEN** cambia el fondo y lo marcado se conserva
