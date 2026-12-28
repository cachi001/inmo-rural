# Spec Delta

## ADDED Requirements

### Requirement: Solicitudes reservadas a la plataforma
La base SHALL permitir a la API agregar solicitudes de alta y MUST NOT permitirle leerlas ni cambiarlas.

#### Scenario: Lectura desde la API
- **WHEN** el usuario de la API consulta las solicitudes, con o sin agencia fijada
- **THEN** la base lo rechaza

### Requirement: Accesos temporales por agencia
La base SHALL mostrar a una agencia solo los accesos temporales que emitió, y a cada persona solo el suyo. Una agencia MUST NOT emitirlos para quien no tiene vínculo con ella.

#### Scenario: Persona ajena
- **WHEN** una agencia emite un acceso para alguien que no es de su equipo
- **THEN** la base lo rechaza

#### Scenario: Acceso vencido
- **WHEN** la persona intenta quitar su acceso después del vencimiento
- **THEN** la base no lo quita

### Requirement: Comandos de plataforma
El usuario de plataforma MUST ver solo los comandos de la persona que administra.

#### Scenario: Comando de una inmobiliaria
- **WHEN** consulta los comandos de una agencia
- **THEN** no recibe los de su equipo

## MODIFIED Requirements

### Requirement: Plataforma sin acceso a la cartera
El usuario de plataforma SHALL poder resolver solicitudes, dar de alta una agencia con su primer encargado, listar las agencias con sus datos de contacto, su encargado inicial y su estado, y cambiar su estado. MUST NOT leer inmuebles, ofertas, revisiones ni el equipo.

#### Scenario: Consulta de la cartera
- **WHEN** el usuario de plataforma consulta ofertas
- **THEN** la base rechaza la consulta por falta de permiso

#### Scenario: Lista de agencias
- **WHEN** la administración pide las agencias
- **THEN** recibe nombre, dirección web, localidad, WhatsApp, correo, encargado inicial, estado y si su acceso está pendiente, sin equipo ni cartera
