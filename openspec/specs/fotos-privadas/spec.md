# fotos-privadas Specification

## Purpose

Guardar las fotos en un almacén privado, procesarlas una sola vez en segundo plano y que solo la encargada las autorice o revoque. El original nunca se sirve.

## Requirements

### Requirement: Recibir una foto en privado
El encargado, el vendedor y el colaborador SHALL poder subir una foto con `Idempotency-Key` y `X-Revision-Id` de un borrador editable de su agencia. El contenido MUST ser un JPEG o PNG que se pueda decodificar entero, de hasta 10 MiB. El original queda en el almacén privado y el comando, el archivo y la tarea se registran en una sola transacción.

#### Scenario: Subir
- **WHEN** se sube un JPEG o PNG válido sobre un borrador editable
- **THEN** la respuesta es 201 `Archivo` `pendiente`, versión 1, con el tipo real y `no-store`

#### Scenario: Repetir la clave
- **WHEN** se repite la misma clave con el mismo contenido y la misma revisión
- **THEN** devuelve el mismo 201, sin otro archivo ni otra tarea; con otra revisión, 409

#### Scenario: Faltan cabeceras
- **WHEN** falta `Idempotency-Key` o `X-Revision-Id`
- **THEN** la respuesta es 400 y no se guarda nada

#### Scenario: Contenido no admitido
- **WHEN** el contenido no es un JPEG ni un PNG real, aunque declare serlo
- **THEN** la respuesta es 415 sin efectos; si pasa de 10 MiB, 413

#### Scenario: Revisión no editable o ajena
- **WHEN** la revisión no es un borrador, o es de otra agencia
- **THEN** la respuesta es 422 o 404, y no se guarda nada

#### Scenario: Carga cortada
- **WHEN** la base no confirma el registro
- **THEN** la respuesta es 503, no queda ningún registro y el objeto se nombra como huérfano

### Requirement: Una sola copia depurada
El trabajador SHALL preparar una sola copia por agencia, archivo y revisión de origen, codificada de nuevo y sin metadatos, y dejar el archivo `listo`. MUST confirmar solo si el intento sigue vigente y el archivo sigue `pendiente` con el mismo origen.

#### Scenario: Preparar la copia
- **WHEN** el trabajador atiende la tarea de un archivo pendiente
- **THEN** el archivo queda `listo`, versión 2, con una copia del mismo tipo y sin metadatos

#### Scenario: Intento vencido
- **WHEN** un intento vencido termina después de que otro lo retomó
- **THEN** no confirma, y al terminar el vigente queda una sola copia

#### Scenario: Revocado durante el proceso
- **WHEN** el encargado revoca mientras se prepara la copia
- **THEN** el intento no confirma, el archivo sigue `revocado` y la copia no se sirve

### Requirement: Ver solo la copia
E07_04 SHALL servir solo la copia de un archivo `listo` o `autorizado` de la agencia, con `no-store`. El original MUST no salir por ninguna ruta, y ninguna respuesta lleva claves de almacenamiento.

#### Scenario: Ver la copia
- **WHEN** se pide el contenido de un archivo listo
- **THEN** la respuesta es 200 con la copia depurada y su tipo

#### Scenario: Sin copia
- **WHEN** el archivo está pendiente, fallido o revocado, o es de otra agencia
- **THEN** la respuesta es 404

### Requirement: Autorizar y revocar
Solo el encargado SHALL autorizar, desde `listo`, o revocar, desde `pendiente`, `listo` o `autorizado`, con evidencia y la versión vigente. Revocado MUST ser terminal.

#### Scenario: Autorizar
- **WHEN** el encargado autoriza un archivo listo con evidencia
- **THEN** queda `autorizado`, con la versión siguiente y la evidencia guardada

#### Scenario: Revocar
- **WHEN** el encargado revoca
- **THEN** queda `revocado`, con la versión siguiente, y su contenido deja de servirse

#### Scenario: Otro perfil
- **WHEN** el vendedor o el colaborador autorizan o revocan
- **THEN** la respuesta es 403

#### Scenario: Evidencia vacía
- **WHEN** la evidencia está vacía o tiene solo blancos
- **THEN** la respuesta es 400 sin cambios

#### Scenario: Revocado
- **WHEN** se intenta autorizar o revocar un archivo revocado
- **THEN** la respuesta es 409 y sigue revocado

### Requirement: Respuesta perdida del almacén
Si el almacén guarda un objeto pero su respuesta se pierde, el sistema MUST NOT darlo por hecho ni duplicarlo. Repetir MUST dejar una sola copia registrada por foto.

#### Scenario: Se pierde al guardar la copia
- **WHEN** el almacén guarda la copia y el trabajador no recibe la respuesta
- **THEN** la foto sigue `pendiente`, la tarea se reintenta con su espera y queda una sola copia

#### Scenario: Se pierde al subir el original
- **WHEN** el almacén guarda el original y la API no recibe la respuesta
- **THEN** la API responde 503 y no registra nada
- **AND** al repetir con la misma clave queda una sola foto, y el objeto anterior aparece entre los huérfanos

### Requirement: Una revocación gana a una escritura tardía
Una copia que se termina de escribir después de revocar la foto MUST NOT servirse por ninguna ruta.

#### Scenario: Un intento vencido escribe después de revocar
- **WHEN** vence un intento, el encargado revoca la foto y ese intento termina de guardar la copia
- **THEN** la foto sigue `revocado`, su contenido da 404 y la copia aparece entre los huérfanos
