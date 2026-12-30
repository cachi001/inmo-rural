# Spec Delta

## ADDED Requirements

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
