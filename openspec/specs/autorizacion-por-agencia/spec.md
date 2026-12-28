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

### Requirement: Perfiles de la inmobiliaria
Cada vínculo MUST tener uno de los perfiles encargado, vendedor o colaborador, y sus permisos MUST valer solo en esa agencia.

#### Scenario: Colaborador carga y consulta
- **WHEN** un colaborador pide las propiedades con sus precios o carga un borrador
- **THEN** se admite

#### Scenario: Colaborador intenta cerrar
- **WHEN** un colaborador intenta publicar, responder, reservar, vender o manejar usuarios
- **THEN** responde 403

#### Scenario: Vínculos anteriores
- **WHEN** se migra una base con perfiles responsable o dueño, operador o soporte
- **THEN** quedan como encargado, vendedor y colaborador

### Requirement: Cuenta de administración
El arranque MUST dejar registrada una cuenta de administración de la plataforma, sin acceso a la cartera de ninguna agencia.

#### Scenario: Arranque repetido
- **WHEN** el sistema arranca otra vez
- **THEN** la cuenta sigue siendo una sola

#### Scenario: Pedido de cartera
- **WHEN** la administración pide datos de la cartera de una agencia
- **THEN** responde como si no existiera

#### Scenario: La API no se la puede dar
- **WHEN** la API intenta leer o escribir quién administra
- **THEN** la base lo rechaza
