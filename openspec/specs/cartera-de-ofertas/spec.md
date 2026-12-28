# cartera-de-ofertas Specification

## Purpose

TBD - created by archiving change c-06-offer-draft. Update Purpose after archive.

## Requirements

### Requirement: Alta de inmueble y oferta
El sistema SHALL permitir a encargado, vendedor y colaborador cargar un inmueble y abrir su oferta como borrador, con referencia única por inmobiliaria. Un loteo MUST NOT abrir oferta.

#### Scenario: Alta con datos faltantes
- **WHEN** se carga una propiedad solo con tipo, referencia y operación
- **THEN** queda como borrador y no figura en público

#### Scenario: Referencia repetida
- **WHEN** se usa una referencia ya usada en la misma inmobiliaria
- **THEN** la respuesta es 409 y no se crea nada

#### Scenario: Oferta sobre un loteo
- **WHEN** se abre una oferta sobre un inmueble de tipo loteo
- **THEN** la respuesta es 422

### Requirement: Aislamiento por inmobiliaria
Toda lectura y escritura MUST limitarse a la inmobiliaria del pedido y a las personas con vínculo activo en ella.

#### Scenario: Recurso de otra inmobiliaria
- **WHEN** una persona de A pide o modifica un inmueble, oferta, revisión o comando de B
- **THEN** la respuesta es 404 y B no cambia

### Requirement: Cartera y lectura
El sistema SHALL listar inmuebles y ofertas internas por páginas, con un resumen de cada oferta, y leer cada una con su versión.

#### Scenario: Buscar en la cartera
- **WHEN** la persona busca por nombre o referencia, o filtra por estado o tipo
- **THEN** ve solo las propiedades de su inmobiliaria que coinciden

#### Scenario: Cartera vacía
- **WHEN** la inmobiliaria no tiene propiedades
- **THEN** la pantalla lo dice y ofrece cargar la primera
