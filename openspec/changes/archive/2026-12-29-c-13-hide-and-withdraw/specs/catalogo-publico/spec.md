## MODIFIED Requirements

### Requirement: Solo lo publicado y disponible
El catálogo SHALL incluir únicamente ofertas publicadas y disponibles de la agencia pedida, con el contenido de su última revisión aprobada. MUST excluir las que tienen ubicación exacta sin un permiso vigente del propietario, igual que la ficha pública. La respuesta MUST llevar `Cache-Control: no-store`.

#### Scenario: Oferta que no corresponde mostrar
- **WHEN** una oferta es borrador, está oculta, retirada, reservada, vendida o alquilada
- **THEN** no aparece ni se cuenta en la lista ni en el mapa

#### Scenario: Dos agencias
- **WHEN** se pide el catálogo de una agencia y otra tiene ofertas publicadas
- **THEN** solo aparecen las de la agencia pedida

#### Scenario: Agencia inexistente o suspendida
- **WHEN** la agencia no existe o no está activa
- **THEN** la respuesta es 404, sin decir el motivo

#### Scenario: Cambio sin aprobar
- **WHEN** hay una revisión nueva sin aprobar
- **THEN** el catálogo sigue mostrando y filtrando por la última aprobada

#### Scenario: Total fuera de rango
- **WHEN** el total redondeado de una oferta supera 9999999999999999.99
- **THEN** la oferta no aparece en la lista ni en el mapa

#### Scenario: Exacta sin permiso vigente
- **WHEN** el permiso de la ubicación exacta venció o se dio de baja
- **THEN** la oferta no aparece ni se cuenta en la lista ni en el mapa, igual que su ficha, que responde 404
