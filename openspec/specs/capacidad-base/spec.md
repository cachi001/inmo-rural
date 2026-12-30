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
La API MUST separar los cupos de lectura y escritura, y reservar una conexión para bajas, reservas, cierres y permiso de fotos. Cada tipo de pedido MUST usar solo sus conexiones, también al comprobar el permiso.

#### Scenario: Lecturas agotadas
- **WHEN** las consultas ocupan todo el cupo de lectura
- **THEN** una escritura termina dentro de su plazo

#### Scenario: Lecturas y escrituras agotadas
- **WHEN** las consultas y los demás guardados ocupan todos sus cupos
- **THEN** una baja comprueba el permiso y termina dentro de su plazo

### Requirement: Espera acotada
La espera por una conexión MUST tener un plazo y un máximo de pedidos en cola. Los pedidos en espera MUST NOT ocupar la capacidad de atender otros pedidos.

#### Scenario: Exceso de lecturas
- **WHEN** se supera el máximo en cola o vence el plazo
- **THEN** el exceso se rechaza con un error reconocible, sin ocupar el cupo de escritura

#### Scenario: Colas llenas
- **WHEN** todas las colas están llenas
- **THEN** un pedido que no usa la base responde sin esperar turno

### Requirement: Presupuesto medido
El proyecto MUST documentar las conexiones en el pico, incluido el cambio de versión, y el margen medido.

#### Scenario: Revisión del presupuesto
- **WHEN** se compara el documento con la prueba de saturación
- **THEN** los máximos coinciden con la configuración y el margen con lo medido
