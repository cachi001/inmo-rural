# recuperacion-integral Specification

## Purpose

TBD - created by archiving change c-23-integral-recovery. Update Purpose after archive.

## Requirements

### Requirement: Recuperar todo junto
Quien opera el sistema MUST poder recuperar base, fotos, permisos y cola de un mismo momento, en un entorno que arranca en modo conciliación.

#### Scenario: Se pierde el servidor
- **WHEN** se recupera con las claves custodiadas en un servidor nuevo
- **THEN** están la base, las fotos, los permisos y las tareas hasta lo último archivado
- **AND** nada es público y el trabajador no corre

#### Scenario: Falta una foto reciente
- **WHEN** la base nombra una foto que no llegó a copiarse
- **THEN** la recuperación sigue, la nombra y no permite reabrir mientras esa foto esté publicada

#### Scenario: Otra versión
- **WHEN** las imágenes no corresponden a la migración restaurada
- **THEN** no se puede reabrir y se dice qué no coincide

### Requirement: Poner en servicio con respaldo
El entorno recuperado MUST tener un destino de respaldo propio, con una copia completa, antes de reabrir.

#### Scenario: Sin destino nuevo
- **WHEN** se intenta reabrir sin una copia completa en un destino propio
- **THEN** no se abre
- **AND** el destino anterior queda sin cambios

### Requirement: La cola no repite ni revive efectos
Al volver a trabajar, la cola MUST NOT duplicar un efecto ni confirmar sobre algo revocado.

#### Scenario: Tarea ya hecha antes de la falla
- **WHEN** la cola restaurada repite una tarea cuyo efecto ya estaba
- **THEN** queda un solo efecto

#### Scenario: Foto revocada en la conciliación
- **WHEN** corre una tarea pendiente de una foto ya revocada
- **THEN** la foto sigue revocada y sin copia pública

#### Scenario: Falla parcial durante la recuperación
- **WHEN** el almacén o el trabajador se cortan y vuelven
- **THEN** las tareas terminan o pasan a revisión, sin perderse, y una inmobiliaria no frena a la otra

### Requirement: Medir contra los límites acordados
El ensayo MUST medir pérdida, paso a manual y recuperación hasta la reapertura, y compararlos con D08.

#### Scenario: Dentro de los límites
- **WHEN** termina el ensayo
- **THEN** informa las tres medidas, la versión y el resultado, sin datos personales

#### Scenario: Límite superado o sin acordar
- **WHEN** una medida supera su límite, o D08 no lo fijó
- **THEN** el ensayo no se da por aprobado
