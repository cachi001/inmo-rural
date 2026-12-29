# ubicacion-privada Specification

## Purpose

Guarda dónde está una propiedad para el equipo de su agencia y muestra al visitante solo una zona aproximada elegida a mano, sin exponer el punto privado ni la entrada.

## Requirements

### Requirement: Puntos independientes por revisión
Cada revisión SHALL tener a lo sumo una ubicación, con punto privado, punto público y entrada independientes entre sí. Guardar uno MUST NOT mover ni deducir otro.

#### Scenario: Mover el punto privado
- **WHEN** se guarda otro punto privado con la misma zona y la misma entrada
- **THEN** la zona y la entrada quedan iguales

#### Scenario: Coordenadas inválidas
- **WHEN** se envía una longitud o latitud fuera de rango, o un campo no declarado
- **THEN** la respuesta es 400, no se guarda nada y el error no repite las coordenadas

### Requirement: Consulta privada de la ubicación
El sistema SHALL devolver la ubicación completa solo al equipo de la agencia dueña, sin caché.

#### Scenario: Equipo de la agencia
- **WHEN** el encargado, el vendedor o el colaborador consultan la ubicación de una revisión
- **THEN** reciben los puntos guardados y la versión de la oferta, con `Cache-Control: no-store`

#### Scenario: Otra agencia
- **WHEN** alguien de otra agencia consulta o cambia esa ubicación
- **THEN** la respuesta es 404

#### Scenario: Sin ubicación cargada
- **WHEN** la revisión existe y no tiene ubicación
- **THEN** la respuesta es 200 con precisión `zona`, sin puntos, sin llegada y sin entrada confirmada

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

### Requirement: Zona pública lejos de los puntos privados
Con precisión aproximada, guardar MUST rechazar un punto público a menos de 1.000 metros del punto privado o de la entrada.

#### Scenario: Zona demasiado cerca
- **WHEN** el punto público está a 999 metros del punto privado o de la entrada
- **THEN** la respuesta es 422 con el código `zona_cercana` y no se guarda nada

#### Scenario: Zona a distancia suficiente
- **WHEN** el punto público está a 1.000 metros o más de los dos
- **THEN** se guarda

### Requirement: La entrada la confirma el encargado
El vendedor y el colaborador SHALL poder proponer la ubicación y la entrada. Solo el encargado MUST poder confirmar la entrada o permitir la llegada.

#### Scenario: Propuesta del vendedor
- **WHEN** el vendedor guarda una entrada sin confirmar
- **THEN** la respuesta es 200 y la entrada queda sin confirmar

#### Scenario: Propuesta sobre una entrada confirmada
- **WHEN** el vendedor o el colaborador guardan otro cambio sin mover la entrada que confirmó el encargado
- **THEN** la respuesta es 200 y la entrada sigue confirmada, con la misma persona y fecha

#### Scenario: Mover una entrada confirmada
- **WHEN** el vendedor o el colaborador guardan otra entrada
- **THEN** la respuesta es 200 y la entrada queda sin confirmar

#### Scenario: Confirmación sin permiso
- **WHEN** el vendedor o el colaborador envían la entrada confirmada o la llegada permitida
- **THEN** la respuesta es 403 y no cambia nada

#### Scenario: Confirmación del encargado
- **WHEN** el encargado confirma una entrada
- **THEN** queda quién la confirmó y cuándo

### Requirement: Solo se edita un borrador
La ubicación MUST poder cambiarse solo mientras la revisión es un borrador, con la versión leída de la oferta y una clave de intento.

#### Scenario: Revisión enviada
- **WHEN** se guarda la ubicación de una revisión enviada, aprobada o cerrada
- **THEN** la respuesta es 422 con el código `revision_no_editable`

#### Scenario: Dos ediciones a la vez
- **WHEN** dos personas guardan sobre la misma versión
- **THEN** una se guarda y la otra recibe 409 con la versión actual

#### Scenario: Reintento
- **WHEN** se repite el mismo pedido con la misma clave
- **THEN** no se guarda dos veces

### Requirement: Cambiar la ubicación invalida el permiso de difusión
Guardar una ubicación distinta en un borrador MUST borrar su permiso de difusión `autorizada`.

#### Scenario: Ubicación distinta
- **WHEN** el borrador tenía permiso y se guarda otra ubicación
- **THEN** no se puede aprobar hasta confirmar de nuevo el permiso

#### Scenario: Misma ubicación
- **WHEN** se guarda la misma ubicación
- **THEN** el permiso se conserva

### Requirement: La ubicación aproximada pasa a la revisión siguiente
Al abrir otra revisión para editar una oferta publicada o corregir una devuelta, el sistema SHALL copiar la ubicación de la revisión anterior, con la entrada sin confirmar, sin llegada y sin permiso de precisión.

#### Scenario: Cambio de precio de una publicada
- **WHEN** se edita el precio de una oferta publicada con ubicación aproximada
- **THEN** la revisión nueva tiene los mismos puntos y la entrada sin confirmar

#### Scenario: Anterior exacta
- **WHEN** la revisión anterior tenía ubicación exacta
- **THEN** la nueva queda aproximada y sin punto público

#### Scenario: Relevo de un borrador
- **WHEN** el encargado reemplaza el borrador de otra persona
- **THEN** la revisión nueva empieza sin ubicación

### Requirement: Marcar la ubicación en el mapa o a mano
La web SHALL permitir marcar cada punto en un mapa o escribir sus coordenadas, y MUST mostrar qué va a ver el visitante antes de guardar.

#### Scenario: Mapa sin servicio
- **WHEN** el mapa base no carga
- **THEN** la pantalla lo avisa y permite escribir las coordenadas y guardar

#### Scenario: Conflicto
- **WHEN** guardar recibe un 409
- **THEN** la pantalla conserva lo marcado y ofrece guardar lo propio o quedarse con lo guardado
