## ADDED Requirements

### Requirement: Un cambio de otra sesión bloquea la salida
Tras una reserva, un retiro o una revisión publicada con otro precio hechos desde otra sesión, copiar y compartir MUST NOT entregar texto ni enlace de la preparación anterior.

#### Scenario: Reserva, retiro o precio desde otro teléfono
- **WHEN** una preparación está vigente y otra sesión reserva, retira o publica otro precio
- **THEN** E04_06 responde 409 sin contenido y la pantalla no copia ni comparte

### Requirement: Conciliar un resultado incierto
Si preparar o copiar termina sin respuesta confiable, la web SHALL consultar ET_01 con la clave original antes de ofrecer un reintento. MUST NOT crear un segundo efecto ni recuperar un texto que perdió vigencia.

#### Scenario: Se pierde la respuesta de una copia confirmada
- **WHEN** ET_01 informa el comando como confirmado
- **THEN** la web repite el pedido con la misma clave y entrega solo lo que la API revalide

#### Scenario: ET_01 no conoce la clave
- **WHEN** ET_01 responde 404
- **THEN** no se da por fallida: «Reintentar» usa la misma clave

#### Scenario: Caducó mientras tanto
- **WHEN** el comando estaba confirmado y la oferta cambió después
- **THEN** no se entrega texto y se pide preparar de nuevo
