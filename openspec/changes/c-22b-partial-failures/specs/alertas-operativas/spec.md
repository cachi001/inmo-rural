# Spec Delta

## ADDED Requirements

### Requirement: Aviso de rechazos por cupo
El sistema MUST avisar cuando se rechaza alguna baja por falta de cupo, y cuando los rechazos de otro tipo superan el umbral en 5 minutos.

#### Scenario: Baja rechazada
- **WHEN** se rechaza una baja por falta de cupo, aunque sea la primera desde el arranque
- **THEN** llega un aviso de severidad alta

#### Scenario: Rechazos sueltos
- **WHEN** hay menos rechazos de otro tipo que el umbral
- **THEN** no llega ningún aviso

#### Scenario: Rechazos sostenidos
- **WHEN** los rechazos de otro tipo superan el umbral
- **THEN** llega un aviso que dice el tipo y no la inmobiliaria
