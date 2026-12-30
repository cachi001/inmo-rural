# canales-de-publicacion Specification

## Purpose

TBD - created by archiving change c-24a-commercial-circuit-and-guide. Update Purpose after archive.

## Requirements

### Requirement: Canales de la inmobiliaria
El encargado SHALL poder cargar y editar hasta dos canales de su inmobiliaria, cada uno con nombre, titular, suplente y plazo. El titular y el suplente MUST ser encargados o vendedores activos. El sistema MUST NOT conectarse al canal ni publicar en él.

#### Scenario: Canal completo
- **WHEN** el encargado carga un canal con titular, suplente y plazo
- **THEN** el canal queda listo y recibe las bajas pendientes

#### Scenario: Tercer canal
- **WHEN** ya hay dos canales y se intenta cargar otro
- **THEN** se rechaza y los dos existentes no cambian

#### Scenario: Cambiar el nombre con bajas pendientes
- **WHEN** se cambia el nombre de un canal con bajas sin confirmar
- **THEN** se rechaza y se indica el campo; sus responsables y su plazo sí se pueden cambiar

#### Scenario: Misma persona
- **WHEN** se elige a la misma persona como titular y suplente
- **THEN** se rechaza y se indica el campo

#### Scenario: Colaborador como responsable
- **WHEN** se elige a un colaborador como titular o suplente
- **THEN** se rechaza y se indica el campo

#### Scenario: Otro perfil
- **WHEN** un vendedor o un colaborador intenta cargar o editar un canal
- **THEN** la API lo rechaza con 403; el vendedor puede ver los canales y el colaborador no

#### Scenario: Otra inmobiliaria
- **WHEN** se pide un canal de otra inmobiliaria
- **THEN** la respuesta es 404

### Requirement: Canal sin responsable
El sistema MUST NOT guardar un canal sin titular, suplente o plazo. Si uno de los dos deja de estar activo, el canal MUST quedar bloqueado: sus bajas siguen a la vista y no se pueden confirmar.

#### Scenario: Se va el titular
- **WHEN** la persona que es titular o suplente se suspende, se da de baja o pasa a colaborador
- **THEN** el canal queda bloqueado y dice a quién reemplazar

#### Scenario: Se completa
- **WHEN** el encargado asigna a la persona que faltaba
- **THEN** el canal queda listo y sus bajas pendientes se pueden confirmar
