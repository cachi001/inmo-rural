## MODIFIED Requirements

### Requirement: Ficha mínima por agencia y referencia
El sistema SHALL mostrar, sin sesión, la ficha de una oferta publicada y disponible de una agencia activa en `/<agencia>/<referencia>`: fotos en orden con la portada primero, título, zona, superficie, precio, agencia y contacto, sin mapa. Sin fotos, la ficha se muestra solo con el texto. La respuesta MUST llevar `Cache-Control: no-store`.

#### Scenario: Oferta publicada
- **WHEN** alguien abre el enlace de una oferta publicada y disponible
- **THEN** ve la ficha con su contacto y la `url` es la misma que va en la respuesta copiable

#### Scenario: Con fotos
- **WHEN** la revisión publicada tiene fotos autorizadas
- **THEN** la ficha las muestra en orden, la primera como portada, cada una con texto alternativo

#### Scenario: Sin servicio
- **WHEN** la API responde 5xx o 429, o no responde a tiempo
- **THEN** la página responde 503 con un aviso neutro y `no-store`, nunca 500 ni 404

#### Scenario: Pico de visitas
- **WHEN** las visitas sin sesión agotan el cupo de lectura pública
- **THEN** el exceso recibe 429 en la API y el panel sigue leyendo

#### Scenario: Total fuera de rango
- **WHEN** el total redondeado supera 9999999999999999.99
- **THEN** la respuesta es 404 y no se entrega la ficha
