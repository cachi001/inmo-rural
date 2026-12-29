# Spec Delta

## ADDED Requirements

### Requirement: Tiempo de la búsqueda
Con el inventario y la carga del ensayo, el catálogo SHALL responder en hasta 800 ms en el percentil 95, con menos del 1 % de errores. Un 429 MUST contarse como error.

#### Scenario: Ensayo con dos inmobiliarias desiguales
- **WHEN** 20 usuarios recorren a la vez los catálogos de una inmobiliaria con 10.000 ofertas publicadas y de otra con 50, con y sin filtros, por páginas y por ventana
- **THEN** cada inmobiliaria cumple el tiempo y el margen de errores
- **AND** quedan registrados p50, p95, p99, filas, versión, entorno y duración

#### Scenario: Costo de una página
- **WHEN** se pide la primera página sin filtros ni ventana de la inmobiliaria grande
- **THEN** la base lee las ofertas en el orden de la lista y se detiene al completar la página, sin recorrer todo lo publicado

#### Scenario: Costo de la ventana
- **WHEN** se pide una ventana geográfica chica
- **THEN** la base usa el índice espacial del punto público
- **AND** el índice no contiene el punto privado, la entrada ni una ubicación exacta

### Requirement: Una baja no aparece
El catálogo SHALL dejar de incluir una oferta desde el primer pedido posterior a que se confirme su baja, en la lista y en la ventana del mapa.

#### Scenario: Oculta, protegida o retirada
- **WHEN** se oculta, se protege o se retira una oferta que estaba en la página
- **THEN** el pedido siguiente no la incluye, con ventana y sin ella, ni la cuenta en `sin_punto`

#### Scenario: Permiso de precisión vencido
- **WHEN** vence o se revoca el permiso de una oferta con ubicación exacta
- **THEN** el pedido siguiente no la incluye

#### Scenario: Baja entre dos páginas
- **WHEN** se da de baja la última oferta de una página y después se pide la siguiente con ese cursor
- **THEN** la página sigue desde el mismo lugar, sin saltear ni repetir las demás

## MODIFIED Requirements

### Requirement: Mapa y lista con el mismo resultado
La web SHALL mostrar en el mapa las mismas ofertas que en la lista y conservar los filtros y la página al cambiar de vista. La API SHALL informar cuántas ofertas no tienen zona solo cuando se pide una ventana geográfica.

#### Scenario: Cambio de vista
- **WHEN** el visitante filtra y pasa de la lista al mapa y vuelve
- **THEN** ve las mismas ofertas con los mismos filtros

#### Scenario: Ofertas sin zona marcada
- **WHEN** alguna oferta de la página no tiene zona pública
- **THEN** el mapa dice cuántas no se muestran, y siguen en la lista

#### Scenario: Ventana del mapa
- **WHEN** se pide a la API una ventana geográfica
- **THEN** devuelve solo ofertas con zona pública adentro e informa cuántas no tienen zona

#### Scenario: Pedido sin ventana
- **WHEN** se pide el catálogo sin ventana geográfica
- **THEN** la respuesta no trae `sin_punto`
