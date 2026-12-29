# respuesta-copiable

## ADDED Requirements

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
