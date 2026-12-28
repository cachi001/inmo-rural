## MODIFIED Requirements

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
