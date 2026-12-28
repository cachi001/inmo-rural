## ADDED Requirements

### Requirement: Perfiles de la inmobiliaria
Cada vínculo MUST tener uno de los perfiles dueño, vendedor o colaborador, y sus permisos MUST valer solo en esa agencia.

#### Scenario: Colaborador carga y consulta
- **WHEN** un colaborador pide las propiedades con sus precios o carga un borrador
- **THEN** se admite

#### Scenario: Colaborador intenta cerrar
- **WHEN** un colaborador intenta publicar, responder, reservar, vender o manejar usuarios
- **THEN** responde 403

#### Scenario: Vínculos anteriores
- **WHEN** se migra una base con perfiles responsable, operador o soporte
- **THEN** quedan como dueño, vendedor y colaborador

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
