## RENAMED Requirements

- FROM: `### Requirement: Ficha mínima por agencia y referencia`
- TO: `### Requirement: Ficha por agencia y referencia`

## MODIFIED Requirements

### Requirement: Ficha por agencia y referencia
El sistema SHALL mostrar, sin sesión, la ficha de una oferta publicada y disponible de una agencia activa en `/<agencia>/<referencia>`: agencia, estado, título, zona, precio con su unidad, medidas, características informadas, ubicación pública y contacto, todavía sin fotos. La respuesta MUST llevar `Cache-Control: no-store`.

#### Scenario: Oferta publicada
- **WHEN** alguien abre el enlace de una oferta publicada y disponible
- **THEN** ve la ficha con su contacto y la `url` es la misma que va en la respuesta copiable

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

## ADDED Requirements

### Requirement: Zona en el mapa
La ficha SHALL mostrar en un mapa solo la zona pública aprobada, aclarando que es aproximada, y MUST NOT entregar el punto privado ni la entrada.

#### Scenario: Zona aprobada
- **WHEN** la revisión publicada tiene una zona pública
- **THEN** el mapa marca ese punto con el texto «Zona aproximada»

#### Scenario: Mapa caído
- **WHEN** el proveedor del mapa no responde
- **THEN** se avisa que el mapa no está disponible y el resto de la ficha se usa igual

### Requirement: Consultar a la inmobiliaria
La ficha SHALL ofrecer el contacto de la inmobiliaria con la referencia incluida, sin pedir ni guardar datos del visitante.

#### Scenario: Consulta por WhatsApp
- **WHEN** la inmobiliaria tiene WhatsApp y el visitante toca «Consultar»
- **THEN** se abre WhatsApp con un mensaje que nombra la propiedad y su referencia

#### Scenario: Sin WhatsApp
- **WHEN** la inmobiliaria solo tiene correo
- **THEN** se abre un correo con la referencia en el asunto

#### Scenario: Inmobiliaria anterior sin esos datos
- **WHEN** no tiene WhatsApp ni correo cargados
- **THEN** se muestra su contacto como texto

### Requirement: Sin indexar
Las páginas públicas de una oferta MUST pedir a los buscadores que no las indexen.

#### Scenario: Cualquier estado
- **WHEN** se pide la ficha, el QR o un aviso
- **THEN** la respuesta lleva `noindex`
