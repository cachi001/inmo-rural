# recuperacion-de-tareas Specification

## Purpose

Resolver las tareas que necesitan a una persona y ver las fotos que quedaron a medias, sin repetir efectos ni salir de una agencia.

## Requirements

### Requirement: Ver las tareas en revisión
Quien opera el sistema MUST poder listar las tareas en `revision` de una agencia, sin datos personales.

#### Scenario: Hay tareas en revisión
- **WHEN** se piden las tareas en revisión de una agencia
- **THEN** aparecen su identificador, tipo, recurso, comando, intentos y antigüedad
- **AND** no aparece ninguna de otra agencia

#### Scenario: No hay ninguna
- **WHEN** la agencia no tiene tareas en revisión
- **THEN** se informa que no hay y no se considera un error

### Requirement: Reintentar una tarea en revisión
Quien opera el sistema MUST poder devolver a la cola una tarea en `revision`, de a una.

#### Scenario: Se reintenta y completa
- **WHEN** se corrige la causa y se reintenta la tarea
- **THEN** vuelve a la cola con intentos nuevos, se completa y deja un solo efecto

#### Scenario: La tarea no está en revisión
- **WHEN** se reintenta una tarea pendiente, en curso, completa o de otra agencia
- **THEN** no cambia nada y se informa que no se pudo

#### Scenario: Dos reintentos a la vez
- **WHEN** dos personas reintentan la misma tarea
- **THEN** solo uno la devuelve a la cola

### Requirement: Un intento anterior nunca confirma
Un intento previo al reintento MUST NOT poder confirmar después, aunque siga en marcha.

#### Scenario: Despierta un intento trabado
- **WHEN** un intento queda trabado, la tarea pasa a revisión y se reintenta, y después el primero intenta confirmar
- **THEN** el primero no confirma y el efecto es solo el del intento nuevo

### Requirement: Ver las fotos a medias
Quien opera el sistema MUST poder listar los archivos `fallido` de una agencia y los objetos que ningún archivo registra, sin borrarlos.

#### Scenario: Fotos con problemas
- **WHEN** se piden las fotos a medias de una agencia
- **THEN** aparecen los archivos `fallido` y los objetos huérfanos de esa agencia
- **AND** no se modifica ni se borra nada

#### Scenario: Almacén caído
- **WHEN** el almacén no responde
- **THEN** se informa la falla y no se presenta una lista incompleta como si fuera completa
