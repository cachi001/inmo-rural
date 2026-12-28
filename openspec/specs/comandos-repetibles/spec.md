# comandos-repetibles Specification

## Purpose

TBD - created by archiving change c-06-offer-draft. Update Purpose after archive.

## Requirements

### Requirement: Repetir sin duplicar
Toda escritura MUST llevar una clave; la misma clave con la misma intención MUST NOT repetir el efecto.

#### Scenario: Reintento
- **WHEN** se repite un alta con la misma clave y el mismo contenido
- **THEN** se devuelve el mismo recurso y no hay otro

#### Scenario: Clave reutilizada
- **WHEN** se usa la misma clave con otro contenido
- **THEN** la respuesta es 409

### Requirement: Conciliar un resultado incierto
El autor SHALL poder consultar por su clave cómo terminó un pedido.

#### Scenario: Respuesta perdida
- **WHEN** el autor consulta la clave de un pedido confirmado
- **THEN** recibe el recurso y la versión resultante

#### Scenario: Clave ajena
- **WHEN** otra persona consulta esa clave
- **THEN** la respuesta es 404
