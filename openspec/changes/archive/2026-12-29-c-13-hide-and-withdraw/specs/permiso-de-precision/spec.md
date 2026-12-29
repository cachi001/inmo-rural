# permiso-de-precision

## ADDED Requirements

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

## REMOVED Requirements

### Requirement: La exacta todavía no se publica

**Reason**: era un freno hasta tener cómo protegerla de inmediato, que llega con este change.

**Migration**: rige «Publicar una exacta con permiso vigente». No hay exactas publicadas que convertir.
