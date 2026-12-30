# respuesta-copiable Specification

## Purpose

TBD - created by archiving change c-09-first-copyable-answer. Update Purpose after archive.

## Requirements

### Requirement: Preparar una respuesta
El encargado y el vendedor SHALL poder preparar el texto de una oferta publicada y disponible enviando solo la oferta y su `version_comercial`. El texto MUST tener título, referencia, zona, operación, estado, superficie, precio y el enlace de la ficha, sin saludo ni destinatario. La preparación vence a los 30 minutos.

#### Scenario: Preparar
- **WHEN** se prepara con la versión comercial vigente
- **THEN** la respuesta es 201 `preparada`, versión 1, con texto y `url`, y `no-store`

#### Scenario: Versión desfasada
- **WHEN** la versión comercial enviada no es la vigente
- **THEN** la respuesta es 409 sin contenido

#### Scenario: Oferta no elegible
- **WHEN** la oferta es borrador, oculta, reservada o cerrada
- **THEN** la respuesta es 422 sin contenido

#### Scenario: Repetir la clave
- **WHEN** se repite la misma clave con la misma intención y la preparación sigue vigente
- **THEN** devuelve el mismo 201, sin crear otra ni reiniciar el plazo; con otra intención, 409

#### Scenario: Campos no declarados
- **WHEN** el pedido trae destinatario, canal, saludo u otro campo
- **THEN** la respuesta es 400 y no se crea nada

#### Scenario: Colaborador
- **WHEN** el colaborador prepara
- **THEN** la respuesta es 403

### Requirement: Vigencia calculada al leer
Una preparación MUST seguir vigente solo si no venció, la oferta sigue publicada y disponible con la misma `version_comercial` y revisión pública, y la agencia está activa. Si no, se lee `caducada` sin texto ni `url`, sin escribir en la base.

#### Scenario: La oferta cambió
- **WHEN** se aprueba otra revisión después de preparar
- **THEN** recuperarla da `caducada` sin contenido

#### Scenario: Venció
- **WHEN** pasaron los 30 minutos
- **THEN** se lee `caducada` y la fila no cambia

### Requirement: Solo el autor
Solo quien preparó la respuesta MUST poder verla, copiarla o cancelarla.

#### Scenario: Otra persona u otra agencia
- **WHEN** otra persona de la misma agencia, o alguien de otra, la pide o la usa
- **THEN** la respuesta es 404

### Requirement: Copiar o cancelar
Copiar SHALL revalidar la vigencia con la preparación bloqueada y `X-Version-Esperada`, pasarla a `habilitada` y devolver el mismo texto y el enlace. Cancelar la pasa a `cancelada` sin contenido.

#### Scenario: Copiar
- **WHEN** se copia una preparación vigente con su versión
- **THEN** la respuesta es 200 `habilitada`, versión 2, con el texto idéntico y `enlace` igual a `url`

#### Scenario: Copiar algo que cambió
- **WHEN** la oferta cambió, se ocultó o la preparación venció o se canceló
- **THEN** la respuesta es 409 sin contenido, también repitiendo la misma clave

#### Scenario: Habilitada que caduca
- **WHEN** una habilitada pierde vigencia
- **THEN** se lee `caducada` y ya no entrega texto

### Requirement: Pantalla «Responder consultas»
La web SHALL ofrecer las ofertas publicadas y disponibles, mostrar el texto preparado y copiarlo recién cuando la API confirma la copia.

#### Scenario: Copiar desde la pantalla
- **WHEN** se elige una oferta y se toca «Copiar respuesta»
- **THEN** se copia al portapapeles el texto que devolvió la API y se ve «Copiado ✓»

#### Scenario: La propiedad dejó de ofrecerse
- **WHEN** se vuelve a preparar una propiedad que ya no está publicada y disponible
- **THEN** la pantalla lo avisa y no pasa a otra propiedad por su cuenta

#### Scenario: La oferta cambió antes de preparar
- **WHEN** la API responde 409 al preparar
- **THEN** la pantalla ofrece «Preparar de nuevo», que vuelve a leer la cartera

#### Scenario: La oferta cambió
- **WHEN** la API responde 409 al copiar
- **THEN** la pantalla avisa «La propiedad cambió: prepará la respuesta de nuevo» y no copia nada

### Requirement: La respuesta caduca al dejar de verse la oferta
Una respuesta preparada o ya habilitada MUST caducar cuando la oferta se oculta, se protege, se retira o pierde el permiso de su ubicación exacta. Una caducada MUST NOT devolver texto ni enlace.

#### Scenario: Ocultar después de preparar
- **WHEN** se oculta, se protege o se retira la oferta después de preparar la respuesta
- **THEN** leerla da `caducada` sin texto ni enlace, y copiarla se rechaza

#### Scenario: Volver a mostrar no la revive
- **WHEN** la oferta se vuelve a mostrar
- **THEN** la respuesta anterior sigue caducada y hay que preparar otra

#### Scenario: Vence el permiso
- **WHEN** vence el permiso de la ubicación exacta después de preparar
- **THEN** la respuesta caduca y no se puede preparar otra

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
