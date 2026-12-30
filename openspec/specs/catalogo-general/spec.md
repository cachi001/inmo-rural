# catalogo-general Specification

## Purpose

Que un visitante vea, filtre y recorra en una sola lista lo publicado y disponible de todas las inmobiliarias activas.

## Requirements

### Requirement: Lista de todas las inmobiliarias
E04_07 SHALL devolver, sin sesión y con `Cache-Control: no-store`, las ofertas publicadas y disponibles de las agencias activas, con las mismas exclusiones y las mismas columnas públicas que E04_01. MUST NOT exponer ningún dato que E04_01 no muestre.

#### Scenario: Dos agencias
- **WHEN** dos agencias activas tienen ofertas publicadas y disponibles
- **THEN** aparecen las de las dos, ordenadas de la más nueva a la más vieja

#### Scenario: Lo que no corresponde
- **WHEN** una oferta es borrador, está oculta, retirada, reservada, vendida, alquilada, o su exacta no tiene permiso vigente, o su agencia no está activa
- **THEN** no aparece ni se cuenta

#### Scenario: Paginado entre agencias
- **WHEN** dos agencias usan la misma referencia y se pagina
- **THEN** ninguna oferta se repite ni se pierde

### Requirement: Página «Todas las propiedades»
`/propiedades` SHALL ofrecer los filtros y el mapa del catálogo de una inmobiliaria, con `noindex`, y cada tarjeta MUST nombrar su inmobiliaria y llevar a su ficha.

#### Scenario: Sin servicio
- **WHEN** la API responde 5xx, 429 o no responde
- **THEN** la página da 503 con un aviso neutro
