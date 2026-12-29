# disponibilidad-de-ofertas Specification

## Purpose

Permite comprometer y dar por terminado el negocio de una oferta, de modo que lo reservado o cerrado deje de ofrecerse.

## Requirements

### Requirement: Reservar
El encargado o el vendedor SHALL poder reservar una oferta publicada y disponible. MUST existir como máximo una reserva activa por oferta, y la reserva MUST NOT vencer sola.

#### Scenario: Reserva correcta
- **WHEN** un vendedor confirma la reserva de una oferta publicada y disponible
- **THEN** la oferta pasa a reservada y la reserva queda activa a su nombre

#### Scenario: Dos personas a la vez
- **WHEN** dos personas reservan la misma oferta con la misma versión
- **THEN** una lo logra y la otra recibe 409

#### Scenario: Estado que no lo admite
- **WHEN** se reserva una oferta en borrador, oculta, retirada, ya reservada o cerrada
- **THEN** la respuesta es 422 y no cambia nada

### Requirement: Liberar
Solo el encargado SHALL poder liberar una reserva activa, con un motivo. La oferta MUST volver a disponible conservando su visibilidad.

#### Scenario: Liberar una oculta
- **WHEN** el encargado libera la reserva de una oferta oculta
- **THEN** queda disponible y sigue oculta

#### Scenario: Vendedor
- **WHEN** un vendedor intenta liberar
- **THEN** la respuesta es 403

#### Scenario: Motivo vacío
- **WHEN** el motivo no tiene letras ni números
- **THEN** la respuesta es 400

### Requirement: Cerrar una venta o un alquiler
Solo el encargado SHALL poder cerrar, con el tipo que corresponde a la operación y una fecha no futura. Cerrar con reserva MUST consumirla en el mismo paso. Cada oferta MUST tener como máximo un cierre.

#### Scenario: Cierre con reserva
- **WHEN** se cierra una oferta reservada, publicada u oculta
- **THEN** queda vendida o alquilada, la reserva queda consumida y la visibilidad no cambia

#### Scenario: Cierre directo
- **WHEN** se cierra sin reserva una oferta publicada y disponible
- **THEN** se registra el cierre sin crear una reserva

#### Scenario: Cierre directo no admitido
- **WHEN** se cierra sin reserva una oferta que no está publicada y disponible
- **THEN** la respuesta es 422

#### Scenario: Tipo o fecha incorrectos
- **WHEN** se registra una venta sobre un alquiler, una fecha futura o una anterior al 2000-01-01 en hora argentina
- **THEN** la respuesta es 422

### Requirement: Lo comprometido no se ofrece
Una oferta reservada, vendida o alquilada MUST NOT presentarse como ofrecible.

#### Scenario: Vista previa
- **WHEN** se pide la vista previa de una oferta que no está disponible
- **THEN** no se arma la ficha

#### Scenario: Cambios de datos en una cerrada
- **WHEN** se intenta editar o aprobar una oferta vendida o alquilada
- **THEN** la respuesta es 422

### Requirement: Corregir datos de una reservada
Una oferta reservada SHALL admitir editar, enviar y aprobar una revisión sin dejar de estar reservada.

#### Scenario: Aprobar desde la pantalla
- **WHEN** el encargado aprueba una revisión completa y autorizada de una oferta reservada
- **THEN** se publica la revisión nueva y la oferta sigue reservada

### Requirement: Reofertar con referencia nueva
Desde una oferta cerrada o retirada, solo el encargado SHALL poder crear otra para el mismo inmueble, con referencia nueva, en borrador, con precio pendiente y sin reservas ni permisos heredados. La anterior MUST quedar intacta.

#### Scenario: Reoferta correcta
- **WHEN** se reoferta una oferta vendida con una referencia libre
- **THEN** existe una oferta nueva que recuerda su origen y la vendida no cambia

#### Scenario: Referencia usada
- **WHEN** la referencia ya existe en la inmobiliaria, incluso retirada
- **THEN** la respuesta es 409

#### Scenario: Oferta abierta
- **WHEN** se reoferta una oferta disponible o reservada que no está retirada
- **THEN** la respuesta es 422

### Requirement: Historial comercial
El encargado y el vendedor SHALL poder ver las reservas y el cierre de una oferta, sin importes.

#### Scenario: Sin importes
- **WHEN** se consulta el historial de una venta con importe cargado
- **THEN** la respuesta solo dice si el importe está pendiente

#### Scenario: Colaborador
- **WHEN** un colaborador lo consulta
- **THEN** la respuesta es 403

### Requirement: Conciliar una reserva
La consulta por clave de una reserva confirmada MUST devolver el identificador de la reserva, el código 200 y la versión resultante de la oferta.

#### Scenario: Respuesta perdida
- **WHEN** el autor consulta la clave de una reserva confirmada
- **THEN** recibe esos tres datos

### Requirement: Repetir un pedido ya hecho
Repetir una reserva, una liberación o un cierre con la misma clave e intención MUST devolver el mismo recurso sin repetir el efecto, aunque la versión de la oferta haya avanzado. La respuesta muestra el recurso como está en ese momento.

#### Scenario: La oferta cambió antes del reintento
- **WHEN** se perdió la respuesta de una reserva, la oferta cambió y se repite el mismo pedido
- **THEN** la respuesta es 200 con el identificador de la reserva original

#### Scenario: Cancelar después de un corte
- **WHEN** la persona cancela la ventana sin saber si el pedido se hizo
- **THEN** la página se vuelve a leer y un nuevo intento igual usa la misma clave

### Requirement: Separación por inmobiliaria
Las reservas y los cierres MUST ser visibles y modificables solo desde su inmobiliaria.

#### Scenario: Otra inmobiliaria
- **WHEN** alguien de otra inmobiliaria pide una oferta, reserva o cierre ajeno
- **THEN** la respuesta es 404 y no cambia nada
