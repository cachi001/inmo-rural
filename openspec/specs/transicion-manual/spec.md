# transicion-manual Specification

## Purpose

TBD - created by archiving change c-24b-transition-and-rollback. Update Purpose after archive.

## Requirements

### Requirement: Ensayo con inventario conocido
El ensayo SHALL usar once referencias inventadas y dos canales, con titular, suplente y plazo, conciliadas entre el sistema y la planilla antes de empezar.

#### Scenario: Conciliación inicial
- **WHEN** se compara el inventario con la planilla
- **THEN** las once referencias coinciden, y la que tiene una duda no se ofrece

### Requirement: Operación según la guía
Una persona SHALL poder repetir alta, cambio y baja en los dos canales siguiendo solo la guía. MUST anotarse la hora de cada paso.

#### Scenario: Baja con constancia
- **WHEN** se reserva una referencia anunciada en los dos canales
- **THEN** cada canal tiene su constancia, con responsable y hora

#### Scenario: Comprobante faltante
- **WHEN** en un canal no se puede comprobar que el aviso se bajó
- **THEN** esa baja sigue pendiente

### Requirement: Paso a la planilla y vuelta
Con el sistema detenido, la operación SHALL seguir en la planilla, y al volver MUST cargarse primero las bajas. Nada dado de baja vuelve a ofrecerse.

#### Scenario: Paso a manual
- **WHEN** el sistema deja de responder
- **THEN** se pasa a la planilla antes de los 30 minutos y queda la hora

#### Scenario: Vuelta
- **WHEN** se cargan las bajas anotadas mientras el sistema no andaba
- **THEN** ninguna de esas referencias figura en el catálogo y se puede confirmar cada baja con la constancia anotada

#### Scenario: Diferencia al volver
- **WHEN** la planilla y el sistema no coinciden en una referencia
- **THEN** no se ofrece hasta aclararlo

### Requirement: Evidencia de AC3
El ensayo SHALL dejar un acta con las once referencias, los dos canales, cada constancia o pendiente, los tiempos y los valores de D07 usados, sin datos personales reales.

#### Scenario: Acta completa
- **WHEN** termina el ensayo
- **THEN** quien no estuvo puede saber qué se bajó, qué quedó pendiente y qué falló
