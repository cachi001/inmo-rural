# ficha-publica Specification

## Purpose

TBD - created by archiving change c-09-first-copyable-answer. Update Purpose after archive.

## Requirements

### Requirement: Ficha mínima por agencia y referencia
El sistema SHALL mostrar, sin sesión, la ficha de una oferta publicada y disponible de una agencia activa en `/<agencia>/<referencia>`: título, zona, superficie, precio, agencia y contacto, sin fotos ni mapa. La respuesta MUST llevar `Cache-Control: no-store`.

#### Scenario: Oferta publicada
- **WHEN** alguien abre el enlace de una oferta publicada y disponible
- **THEN** ve la ficha con su contacto y la `url` es la misma que va en la respuesta copiable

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
- **WHEN** la oferta está reservada, vendida o alquilada
- **THEN** la respuesta es un `Antecedente` con la referencia, el estado y un aviso, sin datos comerciales
