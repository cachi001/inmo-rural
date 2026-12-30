## MODIFIED Requirements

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
