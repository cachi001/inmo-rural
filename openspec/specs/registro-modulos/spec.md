# registro-modulos Specification

## Purpose

Permitir que varias personas agreguen módulos a la vez sin editar un archivo común ni generar conflictos entre sus ramas.

## Requirements

### Requirement: Registro automático de rutas
La API MUST incorporar las rutas de un módulo al existir su carpeta con el archivo de rutas acordado.

#### Scenario: Módulo nuevo
- **WHEN** se agrega la carpeta de un módulo con sus rutas
- **THEN** sus operaciones quedan publicadas sin modificar otro archivo

#### Scenario: Módulo defectuoso
- **WHEN** un módulo no se puede cargar o repite una operación existente
- **THEN** la API no arranca e informa qué módulo falla

### Requirement: Registro automático del menú
La web MUST armar su menú con las entradas que declara cada módulo, en un orden estable.

#### Scenario: Entrada nueva
- **WHEN** un módulo declara una entrada de menú
- **THEN** la entrada aparece sin modificar otro archivo

#### Scenario: Sin módulos
- **WHEN** ningún módulo declara entradas
- **THEN** la web funciona y no muestra un menú vacío
