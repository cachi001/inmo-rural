## ADDED Requirements

### Requirement: Medidas de la cola y de la revalidación
El sistema MUST medir el latido de la cola y mostrar las tareas que la revalidación en sombra habría frenado, sin identificar agencias, personas ni comandos.

#### Scenario: La cola avanza
- **WHEN** el trabajador atiende la cola
- **THEN** la medida del latido aumenta una vez por minuto

#### Scenario: Acceso perdido en sombra
- **WHEN** la revalidación en sombra habría frenado una tarea
- **THEN** el tablero la suma y la tarea se confirma igual

#### Scenario: Decidir el paso a modo activo
- **WHEN** se abre el tablero de tareas
- **THEN** muestra cuántas tareas se habrían frenado en el período elegido
