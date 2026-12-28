# autorizacion-por-agencia Specification

## Purpose

Que nadie actúe en una agencia sin permiso.

## Requirements

### Requirement: Control por agencia y acción
Cada pedido privado MUST comprobar agencia activa, vínculo activo y perfil, sin herencia entre perfiles.

#### Scenario: Agencia ajena
- **WHEN** una persona pide algo de una agencia donde no tiene vínculo
- **THEN** responde 404, igual que si no existiera

#### Scenario: Perfil insuficiente
- **WHEN** el perfil no permite la acción
- **THEN** responde 403 y no cambia nada

#### Scenario: Agencia suspendida
- **WHEN** se suspende la agencia
- **THEN** sus acciones privadas se rechazan

### Requirement: Baja inmediata
Una revocación MUST regir en el pedido siguiente, con la sesión todavía abierta.

#### Scenario: Revocación
- **WHEN** se revoca un vínculo y la persona pide de nuevo
- **THEN** se rechaza

### Requirement: Permiso decidido por la API
La web MUST NOT ser la que decide un permiso.

#### Scenario: Pedido directo
- **WHEN** se llama a la API sin pasar por la web
- **THEN** rigen las mismas comprobaciones
