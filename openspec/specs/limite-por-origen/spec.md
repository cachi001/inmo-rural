# limite-por-origen Specification

## Purpose

Que un solo origen no pueda dejar sin capacidad pública a las demás personas.

## Requirements

### Requirement: Tope por origen en lo público
La entrada MUST limitar los pedidos simultáneos de un mismo origen a catálogos y fichas, por debajo de la capacidad total de la API, y también a las fotos públicas. El exceso MUST recibir 429 sin llegar a la API.

#### Scenario: Nombres inventados
- **WHEN** un origen pide a la vez muchas veces los catálogos de inmobiliarias que no existen
- **THEN** recibe 429 por el exceso y otro origen ve un catálogo real

#### Scenario: Visita normal
- **WHEN** 20 visitas llegan juntas desde un mismo origen
- **THEN** ninguna recibe 429

#### Scenario: Galería completa
- **WHEN** se piden juntas las 30 fotos de una ficha
- **THEN** responden todas
