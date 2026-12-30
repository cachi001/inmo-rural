# Spec Delta

## ADDED Requirements

### Requirement: Aviso por tareas que esperan demasiado
Si una tarea lleva lista más de 5 minutos cuando el trabajador la toma, el sistema MUST avisar. El límite es provisorio, a confirmar con D08.

#### Scenario: La cola no da abasto
- **WHEN** el trabajador toma una tarea que llevaba lista más de 5 minutos
- **THEN** queda anotado y se activa `TareaDemorada`

#### Scenario: Cola al día
- **WHEN** las tareas se toman antes de ese límite
- **THEN** no hay aviso
