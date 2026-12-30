# circuito-comercial Specification

## Purpose

TBD - created by archiving change c-24a-commercial-circuit-and-guide. Update Purpose after archive.

## Requirements

### Requirement: Circuito en dos teléfonos
El circuito completo SHALL comprobarse con un campo, una casa y un lote, dos inmobiliarias y dos teléfonos, con datos inventados.

#### Scenario: Del alta a la reserva
- **WHEN** se carga con fotos, aprueba, busca, responde, comparte y reserva cada propiedad
- **THEN** cada paso queda registrado con su resultado y ninguna inmobiliaria ve datos de la otra

#### Scenario: Reserva desde el otro teléfono
- **WHEN** se reserva en un teléfono mientras el otro tiene una respuesta preparada
- **THEN** el segundo no la puede copiar

#### Scenario: Respuesta contra catálogo
- **WHEN** se compara la respuesta con el catálogo de la inmobiliaria y con el general
- **THEN** coinciden precio, superficie, zona y disponibilidad

#### Scenario: Reservada en los catálogos
- **WHEN** se reserva la propiedad
- **THEN** sale de los dos catálogos, su enlace y su QR muestran el aviso, y quedan sus bajas por canal

#### Scenario: Enlace después de retirar
- **WHEN** se retira la propiedad y se abre el enlace o una foto anterior
- **THEN** no se ve ningún dato; cualquier filtración impide aceptar la entrega

### Requirement: Guía y planilla de control
La operación SHALL poder seguirse sin el sistema con una guía y una planilla que fijen fuente, referencia, canal, titular, suplente, plazo, horario, escalamiento y constancia.

#### Scenario: Pasar a manual
- **WHEN** el sistema deja de estar disponible
- **THEN** la guía indica cómo congelar, seguir con la planilla y conciliar antes de volver

#### Scenario: Una baja no se pierde
- **WHEN** se vuelve de la planilla al sistema
- **THEN** ninguna propiedad dada de baja vuelve a ofrecerse
