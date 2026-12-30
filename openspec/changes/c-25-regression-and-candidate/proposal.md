# Proposal

## Why

Antes de aceptar una versión hay que comprobar que lo que hace daño si falla esté probado sobre esa misma versión.

## What Changes

- Una tabla en `apps/api/pruebas/casos_de_aceptacion.md` con los casos de cinco riesgos y la prueba de cada uno: separación entre inmobiliarias, datos privados, bajas que no reaparecen, reservas únicas y precios.
- Una prueba que controla que las citadas existan.
- Una corrida con base real y el ensayo de recuperación, con su commit.

El resto de los 43 casos queda fuera del alcance de esta aceptación, por decisión de `m1` del 2026-12-30.

## Capabilities

### New Capabilities
- `regresion-de-candidata`: comprobar los riesgos graves sobre una versión candidata.

### Modified Capabilities

## Impact

Una tabla y una prueba en `apps/api/pruebas`. Sin migraciones ni cambios de contrato.
