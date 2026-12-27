# arranque-plataforma Specification

## Purpose

Permitir que cualquier integrante levante la plataforma completa desde cero, sepa si está lista para usarse y no pierda datos al reiniciarla.

## Requirements

### Requirement: Arranque desde un entorno limpio
La plataforma MUST arrancar con un único comando documentado en un equipo que solo tiene Docker y el repositorio, sin imágenes, volúmenes ni secretos previos.

#### Scenario: Primer arranque
- **WHEN** una persona sigue la guía en un equipo sin volúmenes ni secretos del proyecto
- **THEN** la entrada, la web, la API, el trabajador y la base quedan listos
- **AND** la base informa que la extensión espacial está disponible

#### Scenario: Otros proyectos en el mismo equipo
- **WHEN** otro proyecto ocupa los puertos 80, 443, 5432 y 8000
- **THEN** la plataforma arranca con sus puertos por defecto sin detener ni modificar ese proyecto

### Requirement: Servicio iniciado distinto de servicio listo
La API MUST informar por separado si el proceso está vivo y si puede atender pedidos.

#### Scenario: Base disponible
- **WHEN** la API está en marcha y la base responde
- **THEN** la sonda de vida y la de disponibilidad responden 200

#### Scenario: Base caída
- **WHEN** la API está en marcha y la base no responde
- **THEN** la sonda de vida responde 200
- **AND** la de disponibilidad responde 503 sin revelar direcciones, usuarios ni mensajes internos

#### Scenario: La base se recupera
- **WHEN** la base vuelve a responder
- **THEN** la sonda de disponibilidad vuelve a 200 sin reiniciar la API

### Requirement: Persistencia ante reinicios
Los datos guardados MUST conservarse al reiniciar o recrear los servicios.

#### Scenario: Reinicio de la API
- **WHEN** se guarda un dato de prueba y se recrea la API
- **THEN** el dato sigue disponible

#### Scenario: Recreación de la base
- **WHEN** se recrea el contenedor de la base sin borrar su volumen
- **THEN** el dato sigue disponible

### Requirement: Base privada
La base MUST ser accesible solo para la API y el trabajador.

#### Scenario: Acceso desde el equipo anfitrión
- **WHEN** se revisan los puertos publicados
- **THEN** solo figuran los de la entrada

#### Scenario: Acceso desde la web
- **WHEN** el servicio web intenta conectarse a la base
- **THEN** la conexión no se establece
