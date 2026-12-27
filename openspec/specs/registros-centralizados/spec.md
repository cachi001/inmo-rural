# registros-centralizados Specification

## Purpose

Buscar en un solo lugar los registros de todos los servicios.

## Requirements

### Requirement: Registros con el mismo formato
La API, el trabajador y el servidor web MUST escribir registros en JSON con servicio, versión, nivel e identificador cuando exista.

#### Scenario: Comparación entre servicios
- **WHEN** cada servicio escribe un registro
- **THEN** todos tienen los mismos campos obligatorios

### Requirement: Llegada comprobada
Los registros MUST llegar a Loki y poder encontrarse por su identificador.

#### Scenario: Búsqueda por identificador
- **WHEN** se hace un pedido y se busca su identificador en Loki
- **THEN** aparece el registro del servicio que lo atendió

### Requirement: Conservación limitada
Las trazas MUST borrarse a los 7 días y los registros operativos a los 14.

#### Scenario: Configuración vigente
- **WHEN** se consulta la configuración activa de Jaeger y Loki
- **THEN** los plazos son los aprobados y el borrado está activado

### Requirement: Acceso interno
Los componentes de telemetría MUST NOT publicar puertos ni compartir red con la base.

#### Scenario: Entorno normal
- **WHEN** se levanta el entorno sin perfiles adicionales
- **THEN** solo la entrada publica puertos
