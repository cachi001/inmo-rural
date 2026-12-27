# entrega-verificable Specification

## Purpose

Dar evidencia de que cada versión funciona antes de unirla y de que puede retirarse sin perder datos.

## Requirements

### Requirement: Controles en cada pull request
Cada pull request a `develop` o `main` MUST ejecutar estilo, tipos, pruebas, contrato, escaneo de secretos y arranque limpio.

#### Scenario: Cambio correcto
- **WHEN** se abre un pull request que cumple todo
- **THEN** los controles terminan en verde

#### Scenario: Cambio con error
- **WHEN** falla un control
- **THEN** el pull request queda en rojo e identifica el control

### Requirement: Dependencias reproducibles
Las dependencias y las imágenes base MUST quedar fijadas, y la instalación MUST fallar si el archivo de bloqueo no coincide.

#### Scenario: Bloqueo desactualizado
- **WHEN** una dependencia declarada no coincide con el archivo de bloqueo
- **THEN** la instalación falla

### Requirement: Reversión ensayada
La plataforma MUST poder volver a la versión anterior sin perder los datos guardados.

#### Scenario: Volver atrás
- **WHEN** se reemplaza la versión A por la B y luego se vuelve a la A
- **THEN** los servicios de la versión A quedan listos
- **AND** se conserva el dato guardado antes del reemplazo
