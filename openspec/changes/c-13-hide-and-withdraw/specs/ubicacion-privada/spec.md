# ubicacion-privada

## MODIFIED Requirements

### Requirement: El público ve solo la zona
Toda respuesta pública y la vista previa MUST incluir de la ubicación solo la precisión y el punto público de la revisión aprobada o previsualizada. La entrada SHALL salir, como llegada, solo si la precisión es exacta, el permiso está vigente y el encargado permitió la llegada.

#### Scenario: Oferta publicada con ubicación
- **WHEN** alguien abre la ficha de una oferta aproximada con los tres puntos cargados
- **THEN** recibe la precisión y el punto público, sin el punto privado, la entrada, la llegada ni el contorno

#### Scenario: Sin punto público
- **WHEN** la revisión publicada no tiene punto público
- **THEN** la ficha se entrega sin ubicación y con el nombre de la zona

#### Scenario: Reservada o cerrada
- **WHEN** la oferta está reservada, vendida o alquilada
- **THEN** la respuesta no trae ubicación
