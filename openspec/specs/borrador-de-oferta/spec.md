# borrador-de-oferta Specification

## Purpose

TBD - created by archiving change c-06-offer-draft. Update Purpose after archive.

## Requirements

### Requirement: Edición sin pisar cambios
Guardar un borrador MUST exigir la versión leída de la oferta.

#### Scenario: Dos ediciones de la misma versión
- **WHEN** dos personas guardan sobre la misma versión
- **THEN** una se guarda y la otra recibe 409 con la versión actual

#### Scenario: Conflicto en la pantalla
- **WHEN** el editor recibe el 409
- **THEN** conserva lo escrito y permite comparar con lo guardado

#### Scenario: Revisión congelada
- **WHEN** la oferta tiene una revisión enviada
- **THEN** guardar el borrador responde 409

### Requirement: Importes sin ambigüedad
La web SHALL leer importes en formato argentino y mostrar lo interpretado antes de guardar; la API MUST aceptar solo el formato canónico.

#### Scenario: Importe argentino
- **WHEN** se escribe `12.500,00`
- **THEN** se muestra «USD 12.500,00» y se guarda `12500.00`

#### Scenario: Importe ambiguo
- **WHEN** se escribe `12,500.00` o `12.50`
- **THEN** no se guarda y se pide corregirlo

### Requirement: Precio y medidas
El precio SHALL ser pendiente, a consultar o informado con moneda y base (total o por hectárea), y las superficies ofrecida, de terreno y cubierta MUST guardarse separadas.

#### Scenario: Precio por hectárea
- **WHEN** se cargan 50 ha a USD 2.000 por hectárea
- **THEN** se muestra el precio por hectárea y un total de USD 100.000

#### Scenario: Casa
- **WHEN** se carga una casa
- **THEN** la superficie cubierta y la del terreno se guardan separadas, el terreno es opcional y la pantalla no ofrece precio por hectárea

#### Scenario: Sin superficie
- **WHEN** el precio es por hectárea y falta la superficie ofrecida
- **THEN** el total figura como pendiente, nunca como cero
