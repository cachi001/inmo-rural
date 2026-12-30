# regresion-de-candidata Specification

## Purpose

Comprobar sobre una versión candidata que los fallos graves están cubiertos por pruebas y que esas pruebas pasan.

## Requirements

### Requirement: Riesgos graves con prueba
La separación entre inmobiliarias, los datos privados, las bajas, las reservas y los precios MUST tener pruebas identificadas en `apps/api/pruebas/casos_de_aceptacion.md`.

#### Scenario: Una prueba citada desaparece
- **WHEN** se renombra o borra una prueba citada
- **THEN** los controles fallan

### Requirement: Un fallo frena
La versión MUST NOT darse por comprobada si alguna de esas pruebas falla o no corre.

#### Scenario: Falla una prueba de la base
- **WHEN** la corrida con base real termina con un fallo
- **THEN** la versión no se acepta
