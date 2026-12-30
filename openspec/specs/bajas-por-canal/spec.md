# bajas-por-canal Specification

## Purpose

TBD - created by archiving change c-24a-commercial-circuit-and-guide. Update Purpose after archive.

## Requirements

### Requirement: Baja pendiente por canal
Cuando una propiedad que se ofrecía se reserva, se cierra, se oculta, se protege o se retira, el sistema SHALL mostrar una baja pendiente en cada canal que ya existía. Confirmar la baja interna o la de un canal MUST NOT dar por hecha la de otro.

#### Scenario: Reserva
- **WHEN** se reserva una propiedad y hay dos canales
- **THEN** quedan dos bajas pendientes, cada una con su responsable y su vencimiento

#### Scenario: Una confirmada
- **WHEN** se confirma la baja en un solo canal
- **THEN** la del otro sigue pendiente

#### Scenario: Reservada y después vendida
- **WHEN** una reservada con sus bajas confirmadas se vende
- **THEN** las bajas siguen confirmadas

#### Scenario: Ocultar o retirar
- **WHEN** el encargado oculta, protege o retira una propiedad que se ofrecía
- **THEN** quedan las bajas pendientes de sus canales

#### Scenario: Nunca se ofreció
- **WHEN** se descarta un borrador que no se había publicado
- **THEN** no queda ninguna baja pendiente

#### Scenario: Canal nuevo
- **WHEN** se carga un canal después de vender una propiedad
- **THEN** esa venta no pide una baja en el canal nuevo

#### Scenario: Vuelve a ofrecerse
- **WHEN** se libera la reserva, o se muestra una oculta, y más tarde deja de ofrecerse
- **THEN** las bajas quedan otra vez pendientes y las anteriores se conservan en el historial

### Requirement: Constancia
Solo el titular o el suplente del canal SHALL poder confirmar una baja, con una constancia escrita. MUST guardarse quién la confirmó y cuándo.

#### Scenario: Con constancia
- **WHEN** el titular o el suplente escribe la constancia y confirma
- **THEN** la baja queda confirmada con su nombre, la fecha y la constancia

#### Scenario: Canal con otro nombre
- **WHEN** se cambia el nombre de un canal que ya tiene bajas confirmadas
- **THEN** cada constancia sigue mostrando el nombre que tenía al confirmarla

#### Scenario: Sin constancia
- **WHEN** la constancia está vacía o solo tiene espacios o signos
- **THEN** se rechaza y la baja sigue pendiente

#### Scenario: Nunca se anunció ahí
- **WHEN** la propiedad no estaba en ese canal
- **THEN** se confirma con el motivo «No estaba publicada» y su constancia

#### Scenario: Otra persona
- **WHEN** confirma alguien que no es titular ni suplente, aunque sea el encargado
- **THEN** la API lo rechaza con 403

#### Scenario: Dos a la vez
- **WHEN** el titular y el suplente confirman la misma baja
- **THEN** queda una sola y el segundo ve quién la confirmó

### Requirement: Vencimiento
Una baja sin confirmar al cumplirse el plazo del canal SHALL mostrarse como vencida, sin confirmarse sola y sin enviar avisos.

#### Scenario: Plazo cumplido
- **WHEN** pasa el plazo y no hay constancia
- **THEN** figura primera en la lista, como vencida, con el titular y el suplente

### Requirement: Datos reservados
Las bajas y sus constancias MUST NOT aparecer en páginas públicas, registros, métricas ni trazas.

#### Scenario: Ficha pública
- **WHEN** un visitante abre la ficha de una propiedad reservada
- **THEN** no ve canales, responsables ni constancias
