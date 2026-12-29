# equipo-de-agencia Specification

## Purpose

Que el encargado maneje quién trabaja en su inmobiliaria y con qué perfil, sin depender de la plataforma y sin quedar nunca sin encargado.

## Requirements

### Requirement: Sumar una persona
El encargado SHALL poder sumar a una persona con nombre, correo y perfil. El vínculo MUST quedar activo solo en su inmobiliaria.

#### Scenario: Persona sin cuenta
- **WHEN** el correo no tiene cuenta
- **THEN** se crea la cuenta y se entrega una contraseña temporal

#### Scenario: Persona con cuenta
- **WHEN** el correo es el correo verificado de una cuenta existente
- **THEN** se la vincula sin cambiar su contraseña, su nombre ni sus otros vínculos, y se avisa que entra con la que ya usa

#### Scenario: Correo sin verificar
- **WHEN** el correo figura sin verificar en una cuenta existente
- **THEN** responde 422 y no la vincula

#### Scenario: Correo que nadie confirmó
- **WHEN** la cuenta la creó otra inmobiliaria y la persona nunca confirmó el correo
- **THEN** se lo trata como sin verificar

#### Scenario: Primer ingreso sin terminar en otra inmobiliaria
- **WHEN** la persona todavía no cambió la contraseña temporal que le dio otra inmobiliaria en la que sigue
- **THEN** responde 422 y no la vincula

#### Scenario: Primer ingreso sin terminar y sin vínculos
- **WHEN** ya no está en ninguna inmobiliaria y nunca cambió su contraseña temporal
- **THEN** se la vincula con una contraseña temporal nueva y la anterior deja de servir

#### Scenario: Persona que ya está en el equipo
- **WHEN** ya tiene un vínculo no revocado en esa inmobiliaria
- **THEN** responde 409 y no cambia nada

#### Scenario: Vendedor o colaborador
- **WHEN** intentan sumar a alguien
- **THEN** responde 403

### Requirement: Cambios en el equipo
El encargado SHALL poder cambiar el perfil, suspender, reactivar y revocar un vínculo, siempre con motivo. Cada cambio MUST regir desde el pedido siguiente.

#### Scenario: Revocación
- **WHEN** se revoca a una persona que tiene la sesión abierta
- **THEN** su pedido siguiente en esa inmobiliaria se rechaza

#### Scenario: Vínculo revocado
- **WHEN** se intenta reactivar un vínculo revocado
- **THEN** responde 409; para volver, se suma de nuevo a la persona

#### Scenario: Persona de otra inmobiliaria
- **WHEN** el encargado pide cambiar un vínculo ajeno
- **THEN** responde 404, igual que si no existiera

### Requirement: Último encargado
Una inmobiliaria activa MUST conservar al menos un encargado activo.

#### Scenario: Quitar al último
- **WHEN** se suspende, revoca o cambia de perfil al único encargado activo
- **THEN** responde 422 y no cambia nada

#### Scenario: Dos bajas a la vez
- **WHEN** los dos únicos encargados se quitan mutuamente al mismo tiempo
- **THEN** una baja vale y la otra responde 422

### Requirement: Consulta del equipo
El encargado y el vendedor SHALL poder ver a los integrantes de su inmobiliaria. El detalle de un vínculo MUST quedar solo para el encargado.

#### Scenario: Dos inmobiliarias
- **WHEN** el encargado de una consulta su equipo
- **THEN** no aparece nadie que solo esté en la otra

#### Scenario: Colaborador
- **WHEN** un colaborador pide la lista
- **THEN** responde 403
