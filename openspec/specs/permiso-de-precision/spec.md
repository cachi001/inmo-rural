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

### Requirement: La exacta todavía no se publica
Hasta que exista la protección de ubicación (C-13), una revisión con ubicación exacta MUST NOT poder enviarse, aprobarse ni mostrarse.

#### Scenario: Enviar o aprobar una exacta
- **WHEN** se envía o aprueba una revisión exacta, aunque tenga permiso vigente
- **THEN** la respuesta es 422 con el código `ubicacion_exacta`

#### Scenario: Lectura pública
- **WHEN** la revisión publicada figura como exacta por cualquier motivo
- **THEN** la ficha no incluye ubicación
