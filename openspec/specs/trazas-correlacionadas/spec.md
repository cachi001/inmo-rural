# trazas-correlacionadas Specification

## Purpose

Seguir un pedido completo con un solo identificador.

## Requirements

### Requirement: Identificador único
La entrada MUST crear un identificador por pedido, y los servicios MUST usarlo en registros, trazas y errores.

#### Scenario: Error informado por un usuario
- **WHEN** se busca el `trace_id` que devolvió un error
- **THEN** se encuentran su traza en Jaeger y sus registros en Loki

#### Scenario: API caída
- **WHEN** la API no responde y contesta la entrada
- **THEN** el `trace_id` de la respuesta está en el registro de la entrada

### Requirement: Identificador propio
La entrada MUST NOT aceptar el identificador que envíe un visitante.

#### Scenario: Cabecera ajena
- **WHEN** un visitante manda su propia cabecera `traceparent`
- **THEN** el pedido recibe un identificador nuevo

### Requirement: Etapas visibles
La traza de un pedido MUST distinguir el tiempo total, la espera por una conexión y la transacción con la base.

#### Scenario: Consulta lenta
- **WHEN** un pedido demora por la base
- **THEN** la traza muestra esa etapa como la más larga, sin mostrar la consulta

### Requirement: Contrato sin cambios
El `trace_id` MUST conservar el formato del contrato.

#### Scenario: Respuesta de error
- **WHEN** la API o la entrada devuelven un error
- **THEN** la respuesta cumple el esquema `Fallo`
