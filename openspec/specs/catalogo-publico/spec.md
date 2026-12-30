# catalogo-publico Specification

## Purpose

Permite a un visitante sin sesión recorrer y filtrar, en lista o en mapa, las propiedades publicadas y disponibles de una inmobiliaria, sin revelar nada que no esté aprobado.

## Requirements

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

### Requirement: Filtro por tipo, operación y zona
El catálogo SHALL filtrar por tipo, operación y texto de la zona, y MUST aplicar juntos todos los filtros pedidos.

#### Scenario: Zona sin tildes
- **WHEN** se busca «cordoba» y una oferta tiene la zona «Sierras de Córdoba»
- **THEN** la oferta aparece

#### Scenario: Símbolos en la búsqueda
- **WHEN** el texto buscado lleva `%` o `_`
- **THEN** se buscan esos caracteres tal cual

### Requirement: Filtro por superficie
El catálogo SHALL comparar la superficie con la misma clase de medida pedida, sin reemplazar una por otra. «Más de» MUST excluir el valor; «desde» y «hasta» MUST incluirlo.

#### Scenario: Más de 50 hectáreas
- **WHEN** se piden «más de 50 ha» y hay campos de 50 ha y de 50,0001 ha
- **THEN** aparece solo el segundo

#### Scenario: Desde y hasta 50 hectáreas
- **WHEN** se pide «desde 50 ha» o «hasta 50 ha»
- **THEN** el campo de 50 ha aparece en los dos casos

#### Scenario: Cubierta distinta de terreno
- **WHEN** se piden 150 m² cubiertos como mínimo y una casa tiene 120 m² cubiertos y 450 m² de terreno
- **THEN** la casa no aparece

### Requirement: Filtro por presupuesto
El catálogo SHALL comparar el importe exacto, sin redondear y sin convertir monedas. Con un tope, MUST excluir los precios a consultar y los de otra moneda o base.

#### Scenario: Total calculado
- **WHEN** el tope es USD 100.000 y un campo de 50 ha cuesta USD 2.000 por hectárea
- **THEN** el campo aparece

#### Scenario: Comparación exacta
- **WHEN** el total exacto es 150,015
- **THEN** queda fuera con un tope de 150,01 y entra con uno de 150,02

#### Scenario: Monedas distintas
- **WHEN** el tope es en USD y la oferta está en ARS
- **THEN** la oferta no aparece, cualquiera sea su importe

#### Scenario: Tope por hectárea
- **WHEN** se pide un máximo por hectárea
- **THEN** solo participan ofertas con precio por hectárea, y nunca una casa

#### Scenario: Dos topes
- **WHEN** se piden un máximo total y uno por hectárea
- **THEN** aparecen solo las ofertas que cumplen los dos

### Requirement: Filtros incompletos o contradictorios
El sistema MUST rechazar con 400 una combinación de filtros que no se puede evaluar, en lugar de ignorar una parte.

#### Scenario: Falta un dato
- **WHEN** hay un tope sin moneda, una superficie sin clase de medida o un «más de» sin mínimo
- **THEN** la respuesta es 400 y nombra el campo

#### Scenario: Rango invertido
- **WHEN** el mínimo supera al máximo, o son iguales y el mínimo es «más de»
- **THEN** la respuesta es 400

#### Scenario: Filtro inválido en la web
- **WHEN** el visitante carga un rango invertido o un número mal escrito
- **THEN** la página señala el campo, conserva lo cargado y no muestra resultados como si fueran válidos

### Requirement: Páginas sin huecos
El catálogo SHALL entregar 25 ofertas por página, hasta 100 a pedido, en un orden estable, y ofrecer la página siguiente mientras haya más.

#### Scenario: Más de una página
- **WHEN** hay más ofertas que las de una página y se recorren todas sin cambios en la cartera
- **THEN** cada oferta aparece una sola vez

#### Scenario: Página con otros filtros
- **WHEN** se usa el cursor de una búsqueda con filtros distintos
- **THEN** la respuesta es 400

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

### Requirement: Ubicación pública y nada más
El catálogo MUST NOT entregar el punto privado, la entrada ni una ubicación exacta, ni usarlos para filtrar.

#### Scenario: Punto privado dentro de la ventana
- **WHEN** la ventana contiene el punto privado de una oferta pero no su zona pública
- **THEN** la oferta no aparece

#### Scenario: Zona aproximada
- **WHEN** el visitante toca un punto del mapa
- **THEN** ve la propiedad, su enlace y la aclaración de que la zona es aproximada

### Requirement: Fallas con salida
La web SHALL separar la falla del mapa de la falla de los datos y MUST NOT presentar una falla como un catálogo vacío.

#### Scenario: Mapa caído
- **WHEN** el proveedor del mapa no responde
- **THEN** se avisa, y la lista y las fichas siguen funcionando

#### Scenario: Sin servicio
- **WHEN** la API responde 5xx o 429, o no responde a tiempo
- **THEN** la página responde 503 con un aviso neutro y `no-store`

#### Scenario: Sin resultados
- **WHEN** ninguna oferta cumple los filtros
- **THEN** la página lo dice y ofrece limpiar los filtros

#### Scenario: Inmobiliaria sin propiedades
- **WHEN** la inmobiliaria no tiene nada publicado y disponible
- **THEN** la página lo dice, sin sugerir que el problema son los filtros

### Requirement: Catálogo sin indexar
La página del catálogo MUST pedir a los buscadores que no la indexen.

#### Scenario: Cualquier estado
- **WHEN** se pide el catálogo, con resultados, vacío o sin servicio
- **THEN** la respuesta lleva `noindex`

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
