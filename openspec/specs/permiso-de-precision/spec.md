# permiso-de-precision Specification

## Purpose

Comprueba que una ubicación exacta tenga el permiso vigente del propietario, para esa entrada y esa revisión, antes de aceptarla.

## Requirements

### Requirement: Alta del permiso por procedimiento interno
El permiso SHALL registrarse con un comando interno, a nombre de un encargado activo de la agencia, sobre un borrador con entrada propuesta. MUST NOT existir una ruta de la API que lo registre.

#### Scenario: Alta válida
- **WHEN** se registra con constancia, inicio y fin, y la versión actual de la oferta
- **THEN** queda una sola constancia para la revisión, con la entrada leída de la base, y sube la versión de la oferta

#### Scenario: Persona sin permiso
- **WHEN** la persona no es un encargado activo de esa agencia
- **THEN** el comando falla y no guarda nada

#### Scenario: Segunda constancia
- **WHEN** la revisión ya tiene una constancia distinta
- **THEN** el comando falla: hace falta otra revisión

#### Scenario: Salida del comando
- **WHEN** el comando termina, bien o mal
- **THEN** su salida y sus registros no contienen coordenadas, la constancia ni el motivo

### Requirement: Baja del permiso
El mismo procedimiento SHALL permitir dar de baja el permiso con un motivo. La baja MUST ser definitiva.

#### Scenario: Baja
- **WHEN** se da de baja un permiso vigente
- **THEN** quedan la fecha, la persona y el motivo, y esa revisión ya no acepta la exacta

### Requirement: Exacta solo con permiso vigente
Guardar una ubicación exacta MUST exigir un permiso de esa agencia, revisión y entrada, ya iniciado, sin vencer y sin baja, según la hora del servidor.

#### Scenario: Permiso vigente
- **WHEN** el encargado guarda la exacta con la entrada respaldada y confirmada
- **THEN** la respuesta es 200

#### Scenario: Permiso ausente o no vigente
- **WHEN** falta el permiso, no empezó, venció, tiene baja o es de otra entrada
- **THEN** la respuesta es 422 con el código `permiso_precision` y no se guarda nada

#### Scenario: Cuerpo incompleto
- **WHEN** se envía exacta sin entrada o sin confirmarla, o llegada sin exactitud
- **THEN** la respuesta es 400

### Requirement: Una entrada respaldada no se mueve
Con una constancia registrada, guardar otra entrada en la misma revisión MUST rechazarse.

#### Scenario: Mover la entrada respaldada
- **WHEN** cualquier perfil guarda otra entrada, o la quita
- **THEN** la respuesta es 422 con el código `entrada_respaldada`

### Requirement: Publicar una exacta con permiso vigente
Enviar, aprobar o mostrar una revisión exacta MUST exigir un permiso ya iniciado, sin vencer y sin baja, según la hora del servidor.

#### Scenario: Permiso vigente
- **WHEN** se envía y se aprueba una exacta con permiso vigente
- **THEN** queda publicada

#### Scenario: Permiso perdido antes de aprobar
- **WHEN** el permiso vence o se da de baja entre el envío y la aprobación
- **THEN** la respuesta es 422 con el código `permiso_precision` y no cambia nada

### Requirement: Baja sobre lo publicado
Dar de baja el permiso de la revisión publicada SHALL ocultar la oferta y poner la barrera en la misma operación, también con reserva activa y sin depender de RN08.

#### Scenario: Baja de una publicada
- **WHEN** se da de baja el permiso de la exacta publicada, aunque ya esté oculta
- **THEN** la oferta queda oculta y protegida, con un solo cambio de versión

#### Scenario: Baja de una retirada
- **WHEN** se da de baja el permiso de una oferta retirada
- **THEN** sigue retirada y su enlace sigue dando 410

#### Scenario: Baja de un borrador
- **WHEN** el permiso es de un borrador y lo publicado es otra revisión
- **THEN** lo publicado no cambia

### Requirement: Vencimiento por fecha
Al llegar la fecha de fin, la exacta MUST dejar de verse sin esperar a ningún proceso, y MUST tratarse como protegida.

#### Scenario: Reemplazar una vencida
- **WHEN** se aprueba una versión aproximada sobre una publicada con el permiso vencido
- **THEN** queda oculta y con la protección anotada en el historial, hasta que el encargado la muestre

#### Scenario: Otra exacta sobre una vencida
- **WHEN** se intenta aprobar otra exacta mientras la publicada está vencida
- **THEN** la respuesta es 422
