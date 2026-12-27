# capacidad-base Specification

## Purpose

Que un pico de consultas no impida escribir ni administrar la base.

## Requirements

### Requirement: Límite de conexiones por usuario
Cada usuario de la base MUST tener un máximo de conexiones, y la suma MUST dejar lugar para administrar.

#### Scenario: Usuarios al máximo
- **WHEN** todos los servicios usan su máximo durante un cambio de versión
- **THEN** todavía se puede abrir una conexión de administración

### Requirement: Escrituras con cupo reservado
La API MUST separar los cupos de lectura y escritura.

#### Scenario: Lecturas agotadas
- **WHEN** las consultas ocupan todo el cupo de lectura
- **THEN** una escritura termina dentro de su plazo

### Requirement: Espera acotada
La espera por una conexión MUST tener un plazo y un máximo de pedidos en cola.

#### Scenario: Exceso de lecturas
- **WHEN** se supera el máximo en cola o vence el plazo
- **THEN** el exceso se rechaza con un error reconocible, sin ocupar el cupo de escritura

### Requirement: Presupuesto medido
El proyecto MUST documentar las conexiones en el pico, incluido el cambio de versión, y el margen medido.

#### Scenario: Revisión del presupuesto
- **WHEN** se compara el documento con la prueba de saturación
- **THEN** los máximos coinciden con la configuración y el margen con lo medido
