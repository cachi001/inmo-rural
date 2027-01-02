# Spec Delta

## Purpose

Medir con dos rondas comparables si la carga guiada se entiende y protege los datos.

## ADDED Requirements

### Requirement: Registro por tarea
El instrumento MUST separar cuatro intentos por persona, versión, dispositivo, resultado, actividad, esperas, errores y ayudas. MUST NOT precargar observaciones como si fueran de campo.

#### Scenario: Falta la referencia
- **WHEN** aún no hay seis personas iniciales y seis nuevas, tres de teléfono y tres de computadora en cada ronda
- **THEN** la comparación completa queda pendiente

### Requirement: Comparación y veto por integridad
El informe MUST medir autonomía por tarea, comprensión de los dos conceptos y medianas de quienes terminan. Una falla de integridad MUST impedir avanzar aunque mejoren las medianas.

#### Scenario: Carga completa
- **WHEN** las rondas están completas
- **THEN** se contrasta el tiempo activo total de quienes completaron las cuatro tareas con la referencia, con meta inicial del 20 % de reducción
- **AND** se comprueba que al menos cinco de seis terminan cada tarea sin pistas y las seis personas distinguen estados y fotos

#### Scenario: Error de integridad
- **WHEN** se registra una pérdida, cambio de unidades, foto ajena o constancia reutilizada
- **THEN** el dictamen de avance queda bloqueado hasta corregir y repetir
