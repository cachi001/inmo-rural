## ADDED Requirements

### Requirement: Aviso de cola detenida
El sistema MUST avisar cuando el trabajador deja de atender la cola durante 5 minutos, aunque su proceso siga vivo.

#### Scenario: Trabajador detenido
- **WHEN** pasan 5 minutos sin latido de la cola
- **THEN** llega un aviso con la primera acción a tomar

#### Scenario: Cola trabada
- **WHEN** una tarea supera su plazo sin terminar y el proceso sigue vivo
- **THEN** el latido se corta y llega el mismo aviso

#### Scenario: Cola sin tareas
- **WHEN** no hay tareas y el trabajador funciona
- **THEN** no llega ningún aviso

#### Scenario: Consecuencia de otra caída
- **WHEN** ya se avisó que la API no está disponible o que falta la telemetría
- **THEN** no llega además el aviso de cola detenida

#### Scenario: Vuelve a funcionar
- **WHEN** el trabajador retoma la cola
- **THEN** llega el aviso de normalización
