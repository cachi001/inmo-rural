## ADDED Requirements

### Requirement: Identificadores reservados
El alta MUST rechazar como identificador de inmobiliaria el primer tramo de una página propia: `administracion`, `api`, `ingresar`, `lugares`, `nosotros`, `panel`, `propiedades`, `registrar`, `salud`, `sumar`.

#### Scenario: Nombre de una página
- **WHEN** se aprueba o registra una inmobiliaria con identificador `propiedades`
- **THEN** la API responde conflicto en el campo `slug`
