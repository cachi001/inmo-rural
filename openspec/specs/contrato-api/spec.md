# contrato-api Specification

## Purpose

Mantener la API, el contrato aprobado y el cliente de la web siempre de acuerdo, para que cada parte evolucione sin romper a la otra.

## Requirements

### Requirement: API versionada
Las operaciones de negocio MUST publicarse bajo `/api/v1`.

#### Scenario: Ruta inexistente
- **WHEN** se pide una ruta desconocida bajo `/api/v1`
- **THEN** la respuesta es 404 con el formato de error del contrato

### Requirement: Formato de error único
Todo error de la API MUST cumplir el esquema `Fallo` del contrato, incluido un identificador de traza, y MUST NOT revelar detalles internos.

#### Scenario: Datos inválidos
- **WHEN** un pedido incluye un campo no declarado
- **THEN** la respuesta es 400 con formato `Fallo` y nombra el campo

#### Scenario: Error inesperado
- **WHEN** ocurre una falla no prevista
- **THEN** la respuesta es 500 con formato `Fallo`, sin traza de código ni datos de la base

### Requirement: Correspondencia con el contrato
Cada operación publicada bajo `/api/v1` MUST existir en el contrato con la misma ruta, método e identificador.

#### Scenario: Operación fuera del contrato
- **WHEN** un módulo publica una operación que el contrato no declara
- **THEN** la integración falla y nombra la operación

#### Scenario: Casos de contrato
- **WHEN** se validan los 208 casos contra los esquemas del contrato
- **THEN** cada caso resulta válido o inválido según lo que declara

### Requirement: Cliente generado
El cliente de la web MUST generarse desde el contrato y MUST NOT editarse a mano.

#### Scenario: Cliente desactualizado
- **WHEN** el cliente guardado difiere del que genera el contrato vigente
- **THEN** la integración falla e indica el comando para regenerarlo

### Requirement: Datos de la ficha pública
El esquema `Ficha` SHALL admitir `whatsapp`, `correo`, `uso_actual`, `acceso`, `agua` y `mejoras`, todos opcionales, sin quitar ni cambiar los campos existentes.

#### Scenario: Cliente anterior
- **WHEN** un cliente que no conoce los campos nuevos lee una ficha
- **THEN** los campos que ya usaba conservan su nombre y su forma
