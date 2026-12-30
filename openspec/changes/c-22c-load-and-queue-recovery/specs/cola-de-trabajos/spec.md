# Spec Delta

## ADDED Requirements

### Requirement: Turnos entre agencias
El trabajador MUST alternar entre las agencias activas que tengan tareas listas. Dentro de una agencia MUST atender primero la más antigua.

#### Scenario: Una agencia con muchas tareas
- **WHEN** A tiene 300 tareas listas y B agrega una
- **THEN** la de B se atiende después de, como máximo, una más de A

#### Scenario: Tres agencias
- **WHEN** A y B tienen muchas tareas listas y C agrega una
- **THEN** la de C se atiende en la misma vuelta, sin esperar a que terminen A ni B

#### Scenario: Una sola agencia con tareas
- **WHEN** solo A tiene tareas listas
- **THEN** se atienden seguidas, sin esperas por las demás

#### Scenario: Tareas que fallan
- **WHEN** todas las tareas de A fallan o agotaron sus intentos
- **THEN** B conserva su turno, sin esperas agregadas

#### Scenario: Cambio de versión
- **WHEN** durante una entrega conviven el trabajador anterior y el nuevo
- **THEN** los dos toman tareas y cada una tiene un solo efecto
