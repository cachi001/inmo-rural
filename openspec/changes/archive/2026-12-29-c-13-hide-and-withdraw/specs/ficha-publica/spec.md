# ficha-publica

## ADDED Requirements

### Requirement: Una sola regla de visibilidad
Toda lectura pública MUST tomar de una única regla de la base si una oferta se ve, deja un antecedente, está retirada o no existe para el público.

#### Scenario: Ocultar corta el enlace
- **WHEN** se oculta o se protege una propiedad y alguien abre un enlace ya compartido
- **THEN** la respuesta es 404

#### Scenario: Retirar corta el enlace
- **WHEN** se retira una propiedad, aunque hubiera estado vendida o alquilada
- **THEN** la respuesta es 410 sin contenido, y la misma referencia de otra agencia sigue igual

### Requirement: Ubicación exacta en la ficha
La ficha SHALL mostrar el punto público de una exacta solo con permiso vigente, y la entrada como llegada solo si el encargado la permitió. El punto privado MUST NOT salir nunca.

#### Scenario: Con permiso vigente
- **WHEN** alguien abre la ficha de una exacta con permiso vigente y sin llegada permitida
- **THEN** ve el punto público, dicho como exacto, y ninguna entrada

#### Scenario: Con llegada permitida
- **WHEN** además el encargado permitió la llegada
- **THEN** ve también la entrada confirmada y puede copiar sus coordenadas

#### Scenario: Permiso vencido o de baja
- **WHEN** el permiso ya no está vigente
- **THEN** la respuesta es 404, también si estaba reservada o cerrada, y el catálogo de la inmobiliaria deja de listarla

#### Scenario: Retirada con permiso vencido
- **WHEN** la oferta está retirada y su permiso venció
- **THEN** la respuesta es 410

## MODIFIED Requirements

### Requirement: Lo no visible no se revela
La lectura pública MUST pasar por una función acotada de la base que devuelve columnas fijas, nunca por las tablas de la agencia.

#### Scenario: Borrador, oculta o inexistente
- **WHEN** la oferta es borrador u oculta, o la agencia o la referencia no existen o la agencia no está activa
- **THEN** la respuesta es 404 y la web muestra «No encontramos esta página», en español y sin decir el motivo

#### Scenario: Otra agencia
- **WHEN** se pide la referencia de una agencia bajo el nombre de otra
- **THEN** la respuesta es 404

#### Scenario: Retirada
- **WHEN** la oferta se retiró
- **THEN** la respuesta es 410 sin contenido y la web muestra un aviso neutro

#### Scenario: Reservada o cerrada
- **WHEN** la oferta está visible y reservada, vendida o alquilada, y no perdió el permiso de su ubicación exacta
- **THEN** la respuesta es un `Antecedente` con la referencia, el estado y un aviso, sin datos comerciales

### Requirement: Zona en el mapa
La ficha SHALL mostrar en un mapa solo la ubicación pública aprobada. De una aproximada MUST aclarar que lo es y MUST NOT entregar la entrada; de una exacta con permiso vigente, la entrada sale solo con la llegada permitida. El punto privado MUST NOT entregarse nunca.

#### Scenario: Zona aprobada
- **WHEN** la revisión publicada tiene una zona pública aproximada
- **THEN** el mapa marca ese punto con el texto «Zona aproximada»

#### Scenario: Exacta autorizada
- **WHEN** la revisión publicada es exacta y su permiso está vigente
- **THEN** el mapa marca el punto con el texto «Ubicación exacta, autorizada por el propietario»

#### Scenario: Mapa caído
- **WHEN** el proveedor del mapa no responde
- **THEN** se avisa que el mapa no está disponible y el resto de la ficha se usa igual
