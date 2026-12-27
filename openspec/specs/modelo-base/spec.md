# modelo-base Specification

## Purpose

Definir qué reglas del modelo hace cumplir la base por sí sola.

## Requirements

### Requirement: Correspondencia con el modelo aprobado
Las nueve tablas MUST coincidir con `modelo.dbml` en campos, obligatoriedad, claves, relaciones e índices únicos.

#### Scenario: Cotejo
- **WHEN** se compara la base migrada con el modelo
- **THEN** coinciden 101 campos, 21 relaciones y cinco índices únicos parciales

#### Scenario: Diferencia
- **WHEN** falta un campo o cambia una relación
- **THEN** el control falla y nombra la diferencia

### Requirement: Relaciones dentro de la misma agencia
Una relación entre datos de agencia MUST incluir la agencia en su clave.

#### Scenario: Oferta sobre un inmueble ajeno
- **WHEN** se crea en A una oferta sobre un inmueble de B
- **THEN** la base la rechaza

#### Scenario: Revisión pública de otra oferta
- **WHEN** una oferta señala como pública una revisión de otra oferta
- **THEN** la base la rechaza

### Requirement: Unicidad comercial
La base MUST impedir referencias repetidas en una agencia, dos ofertas abiertas del mismo inmueble y dos revisiones abiertas de la misma oferta.

#### Scenario: Referencia de una oferta retirada
- **WHEN** se crea una oferta con la referencia de otra ya retirada en la misma agencia
- **THEN** la base la rechaza

#### Scenario: Relevo de un borrador
- **WHEN** un borrador pasa a reemplazado y se crea el siguiente en la misma transacción
- **THEN** la base acepta el relevo y queda un solo borrador

### Requirement: Valores permitidos
La base MUST rechazar estados y tipos fuera de los aprobados, y medidas e importes no positivos.

#### Scenario: Estado desconocido
- **WHEN** se guarda una revisión con un estado que no existe
- **THEN** la base la rechaza

#### Scenario: Borrador incompleto
- **WHEN** se guarda un borrador sin superficie
- **THEN** la base lo acepta

### Requirement: Operaciones repetidas
La base MUST impedir dos comandos con la misma agencia, persona y clave.

#### Scenario: Reintento
- **WHEN** se registra otra vez una clave ya usada por la misma persona en la misma agencia
- **THEN** la base rechaza el duplicado
