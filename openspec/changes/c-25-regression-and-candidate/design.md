# Design

## Context

Los cuatro riesgos ya tienen pruebas con PostgreSQL real; faltaba saber cuáles responden a cada caso.

## Goals / Non-Goals

**Goals:** dejar a la vista qué prueba cubre cada riesgo y correrlas sobre una misma versión.

**Non-Goals:** cubrir los 43 casos, funciones nuevas y despliegue.

## Decisions

- Una tabla en Markdown con una prueba que verifica los nombres. No hace falta un guion nuevo: `infra/pruebas/integral.sh pruebas` y `pruebas/recuperacion/ensayo.sh` ya corren todo.

## Risks / Trade-offs

- [Un caso fuera de alcance podría fallar sin que se note] → son los de orden, filtros, paginado e indicadores, y muchos ya tienen pruebas que corren igual.
