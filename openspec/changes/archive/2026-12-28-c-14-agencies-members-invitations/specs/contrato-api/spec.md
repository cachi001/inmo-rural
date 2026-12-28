# Spec Delta

## MODIFIED Requirements

### Requirement: Correspondencia con el contrato
Cada operación publicada bajo `/api/v1` MUST existir en el contrato con la misma ruta, método e identificador.

#### Scenario: Operación fuera del contrato
- **WHEN** un módulo publica una operación que el contrato no declara
- **THEN** la integración falla y nombra la operación

#### Scenario: Casos de contrato
- **WHEN** se validan los 208 casos contra los esquemas del contrato
- **THEN** cada caso resulta válido o inválido según lo que declara
