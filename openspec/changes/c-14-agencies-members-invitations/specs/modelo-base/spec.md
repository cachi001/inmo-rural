# Spec Delta

## MODIFIED Requirements

### Requirement: Correspondencia con el modelo aprobado
Las doce tablas MUST coincidir con `modelo.dbml` en campos, obligatoriedad, claves, relaciones e índices únicos.

#### Scenario: Cotejo
- **WHEN** se compara la base migrada con el modelo
- **THEN** coinciden 144 campos, 29 relaciones y seis índices únicos parciales

#### Scenario: Diferencia
- **WHEN** falta un campo o cambia una relación
- **THEN** el control falla y nombra la diferencia
