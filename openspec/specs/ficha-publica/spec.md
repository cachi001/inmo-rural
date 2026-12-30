# ficha-publica Specification

## Purpose

Lo que ve sin sesión quien recibe el enlace de una oferta: la ficha, los avisos según su estado y cómo consultar, sin exponer datos privados.

## Requirements

### Requirement: Ficha por agencia y referencia
El sistema SHALL mostrar, sin sesión, la ficha de una oferta publicada y disponible de una agencia activa en `/<agencia>/<referencia>`: agencia, estado, título, zona, precio con su unidad, medidas, características y destacados informados, ubicación pública, contacto y las fotos en orden con la portada primero. Sin fotos, se muestra el resto igual. La respuesta MUST llevar `Cache-Control: no-store`.

#### Scenario: Oferta publicada
- **WHEN** alguien abre el enlace de una oferta publicada y disponible
- **THEN** ve la ficha con su contacto y la `url` es la misma que va en la respuesta copiable

#### Scenario: Con fotos
- **WHEN** la revisión publicada tiene fotos autorizadas
- **THEN** la ficha las muestra en orden, la primera como portada, cada una con texto alternativo

#### Scenario: Datos sin informar
- **WHEN** falta una característica opcional o la zona en el mapa
- **THEN** esa parte no aparece y el resto de la ficha se muestra igual

#### Scenario: Cambio sin aprobar
- **WHEN** hay una revisión nueva todavía sin aprobar
- **THEN** la ficha sigue mostrando la última aprobada

#### Scenario: Sin servicio
- **WHEN** la API responde 5xx o 429, o no responde a tiempo
- **THEN** la página responde 503 con un aviso neutro y `no-store`, nunca 500 ni 404

#### Scenario: Pico de visitas
- **WHEN** las visitas sin sesión agotan el cupo de lectura pública
- **THEN** el exceso recibe 429 en la API y el panel sigue leyendo

#### Scenario: Total fuera de rango
- **WHEN** el total redondeado supera 9999999999999999.99
- **THEN** la respuesta es 404 y no se entrega la ficha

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

### Requirement: Consultar a la inmobiliaria
La ficha SHALL ofrecer el contacto de la inmobiliaria con la referencia incluida, sin pedir ni guardar datos del visitante.

#### Scenario: Consulta por WhatsApp
- **WHEN** la inmobiliaria tiene WhatsApp y el visitante toca «Consultar»
- **THEN** se abre WhatsApp con un mensaje que nombra la propiedad y su referencia

#### Scenario: Número con 0, 15 o 54
- **WHEN** el WhatsApp se cargó como `(0261) 15-555 0110` o `54 9 261 555 0110`
- **THEN** se abre el mismo celular argentino que con `261 555 0110`

#### Scenario: Sin WhatsApp que sirva
- **WHEN** la inmobiliaria solo tiene correo, o su WhatsApp no es un número reconocible
- **THEN** se abre un correo con la referencia en el asunto

#### Scenario: Inmobiliaria anterior sin esos datos
- **WHEN** no tiene WhatsApp ni correo cargados
- **THEN** se muestra su contacto como texto

### Requirement: Sin indexar
Las páginas públicas de una oferta MUST pedir a los buscadores que no las indexen.

#### Scenario: Cualquier estado
- **WHEN** se pide la ficha, el QR o un aviso
- **THEN** la respuesta lleva `noindex`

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
