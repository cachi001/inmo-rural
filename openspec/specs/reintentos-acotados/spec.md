# reintentos-acotados Specification

## Purpose

Que una falla se reintente con límite y nunca pase desapercibida.

## Requirements

### Requirement: Reintento con espera
Una tarea que falla MUST volver a estar disponible después de una espera creciente.

#### Scenario: Falla pasajera
- **WHEN** falla el primer intento y el segundo funciona
- **THEN** la tarea queda completa, con un solo efecto

### Requirement: Límite de intentos
Al agotar los intentos, la tarea MUST pasar a `revision` y no volver a tomarse sola.

#### Scenario: Intentos agotados
- **WHEN** falla el último intento
- **THEN** queda en `revision`, se registra como error y no se informa éxito

#### Scenario: Tarea que interrumpe al trabajador
- **WHEN** cada intento termina con el trabajador caído
- **THEN** los intentos también se cuentan y la tarea llega a `revision`

### Requirement: Resultado incierto
Si no se sabe si una tarea tuvo efecto, MUST pasar a `revision` sin reintentarse.

#### Scenario: Efecto dudoso
- **WHEN** la tarea avisa que su resultado es incierto
- **THEN** queda en `revision` en ese mismo intento

### Requirement: Error sin datos personales
Un error MUST registrarse con su tipo, sin su texto, aunque termine el proceso.

#### Scenario: Error con un dato privado
- **WHEN** una tarea falla con un teléfono en el texto del error
- **THEN** el teléfono no aparece en los registros ni en la salida del trabajador

### Requirement: Detención ordenada
Al detenerse, el trabajador MUST dejar de tomar tareas y terminar dentro de su plazo.

#### Scenario: Cambio de versión con una tarea en curso
- **WHEN** se reemplaza el trabajador mientras procesa
- **THEN** la tarea se completa o vuelve a tomarse, con un solo efecto
