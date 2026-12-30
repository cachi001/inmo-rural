# portada-publica Specification

## Purpose

Que un visitante llegue a las propiedades desde la portada y conozca InmoRural y cómo sumar su inmobiliaria.

## Requirements

### Requirement: Portada
`/` SHALL mostrar el buscador (zona, tipo, superficie), las propiedades en venta más nuevas de todas las inmobiliarias, «Sobre nosotros» y la invitación a inmobiliarias.

#### Scenario: Buscar
- **WHEN** se envía el buscador
- **THEN** se abre `/propiedades` con esos filtros

#### Scenario: Sin propiedades o sin servicio
- **WHEN** no hay propiedades o la API no responde
- **THEN** la portada sigue funcionando y lo dice, sin dar 500

### Requirement: Páginas, menú y pie
`/nosotros` y `/sumar` SHALL seguir las maquetas de C-04, y las páginas públicas SHALL compartir menú y pie, usables a 390 px.

#### Scenario: Textos sin promesas que no se cumplen
- **WHEN** se leen la portada y «Nosotros»
- **THEN** no prometen contorno ni relieve
