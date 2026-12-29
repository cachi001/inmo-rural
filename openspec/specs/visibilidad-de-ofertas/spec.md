# visibilidad-de-ofertas Specification

## Purpose
Define quién puede ocultar, proteger, mostrar y retirar una oferta, y qué ve el público en cada caso.

## Requirements

### Requirement: Solo el encargado cambia la visibilidad
E02_13 MUST aceptar solo a un encargado activo de la agencia, con motivo, clave y versión esperada. Todo cambio MUST quedar en el historial con quién, cuándo y el motivo.

#### Scenario: Otro perfil
- **WHEN** un vendedor o un colaborador pide un cambio de visibilidad
- **THEN** la respuesta es 403 y no cambia nada

#### Scenario: Otra agencia
- **WHEN** se pide sobre una oferta de otra agencia
- **THEN** la respuesta es 404

#### Scenario: Motivo vacío
- **WHEN** el motivo no tiene ninguna letra ni número
- **THEN** la respuesta es 400

#### Scenario: Versión vieja
- **WHEN** la oferta cambió desde que se leyó
- **THEN** la respuesta es 409 y no cambia nada

#### Scenario: Repetir un pedido ya hecho
- **WHEN** se repite con la misma clave, aunque la oferta haya cambiado después
- **THEN** la respuesta es 200 con la oferta como está ahora y sin otro evento

### Requirement: Ocultar sin depender de las reglas
Ocultar SHALL aplicarse a una publicada, esté disponible, reservada o cerrada, sin consultar RN08. MUST conservar la disponibilidad y la reserva.

#### Scenario: Ocultar con RN08 caído
- **WHEN** RN08 no responde y el encargado oculta, protege o retira
- **THEN** la respuesta es 200

#### Scenario: Ocultar una reservada
- **WHEN** se oculta una publicada con reserva activa
- **THEN** queda oculta y la reserva sigue activa

#### Scenario: Estado no admitido
- **WHEN** se oculta un borrador, una oculta o una retirada
- **THEN** la respuesta es 422 y no cambia nada

### Requirement: Proteger la ubicación
Proteger SHALL aplicarse a una publicada u oculta, aunque tenga reserva o una revisión enviada, y MUST conservar ambas. Desde ahí rige una barrera, que MUST terminar solo al mostrar una revisión aprobada después, aproximada y sin llegada.

#### Scenario: Proteger una publicada
- **WHEN** el encargado protege la ubicación
- **THEN** la oferta queda oculta y con barrera, en un solo cambio de versión

#### Scenario: Mostrar la protegida
- **WHEN** se intenta mostrar la misma revisión que se protegió
- **THEN** la respuesta es 422 con el código `ubicacion_protegida`

#### Scenario: Aprobar una sucesora exacta
- **WHEN** rige la barrera y se aprueba una revisión con ubicación exacta
- **THEN** la respuesta es 422 y la barrera sigue

#### Scenario: Aprobar una sucesora aproximada
- **WHEN** se aprueba una revisión aproximada, o sin ubicación cargada
- **THEN** la oferta sigue oculta y con barrera, y ya se puede mostrar

#### Scenario: Exacta después de la aproximada
- **WHEN** ya se aprobó la aproximada, todavía no se mostró y se aprueba una exacta
- **THEN** la respuesta es 422 con el código `ubicacion_protegida`

#### Scenario: Levantar la barrera
- **WHEN** el encargado muestra la sucesora aproximada
- **THEN** queda publicada y la barrera termina

#### Scenario: Liberar o cerrar no la levantan
- **WHEN** se libera la reserva de una protegida
- **THEN** sigue oculta y con barrera

### Requirement: Mostrar exige que todo siga vigente
Mostrar SHALL aplicarse a una oculta disponible o reservada, y MUST comprobar RN08, el total, el permiso de difusión, el permiso de ubicación y la barrera sobre la revisión publicada.

#### Scenario: Mostrar
- **WHEN** todo sigue vigente
- **THEN** la oferta queda publicada y su enlace vuelve a funcionar

#### Scenario: RN08 caído
- **WHEN** RN08 no responde
- **THEN** la respuesta es 503 y la oferta sigue oculta

#### Scenario: Total fuera de rango
- **WHEN** el total supera el máximo del contrato
- **THEN** la respuesta es 422 y la oferta sigue oculta

#### Scenario: Oferta cerrada
- **WHEN** se intenta mostrar una vendida o alquilada
- **THEN** la respuesta es 422

### Requirement: Retirar es definitivo
Retirar SHALL aplicarse a un borrador, una publicada o una oculta sin reserva activa. Una retirada MUST NOT cambiar más de visibilidad ni liberar su referencia.

#### Scenario: Con reserva activa
- **WHEN** se retira una reservada
- **THEN** la respuesta es 422 con el código `reserva_activa`

#### Scenario: Retirar una cerrada
- **WHEN** se retira una vendida o alquilada
- **THEN** queda retirada y el cierre y sus importes se conservan

#### Scenario: Descartar un borrador
- **WHEN** se retira un borrador que nunca se publicó y tiene datos cargados
- **THEN** queda retirado, con el motivo en el historial

#### Scenario: Borrador en revisión
- **WHEN** se retira un borrador con una revisión enviada
- **THEN** la respuesta es 422 con el código `revision_en_decision`

#### Scenario: Borrador sin datos
- **WHEN** se retira un borrador que no tiene ninguna revisión
- **THEN** la respuesta es 422 con el código `sin_respaldo`

#### Scenario: Cambiar una retirada
- **WHEN** se intenta ocultar, mostrar, proteger o retirar una retirada
- **THEN** la respuesta es 422

### Requirement: Pantallas de visibilidad
El detalle de la propiedad SHALL ofrecer a cada perfil solo lo que puede hacer en ese estado, y MUST decir cuándo una propiedad no se ve en el sitio y qué falta para volver a mostrarla.

#### Scenario: Vendedor con una oculta
- **WHEN** un vendedor abre una propiedad oculta o retirada
- **THEN** ve que no se puede ofrecer y no ve las acciones del encargado

#### Scenario: Permiso vencido
- **WHEN** la ubicación exacta publicada ya no tiene permiso vigente
- **THEN** el detalle avisa que no se ve en el sitio y cómo resolverlo

#### Scenario: No se puede comprobar
- **WHEN** lo publicado es exacto y la vista previa responde 503
- **THEN** el detalle avisa que no pudo comprobar si se ve
