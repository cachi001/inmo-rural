# alertas-operativas Specification

## Purpose
Define cuándo se avisa de una falla o una demora, cómo llega el aviso y qué hacer con él.

## Requirements

### Requirement: Alertas de demora y falla
El sistema MUST avisar cuando la API o la web no responden, las lecturas o escrituras son lentas, los errores superan el límite, una tarea queda en revisión o falta la telemetría.

#### Scenario: Demora sostenida
- **WHEN** el percentil 95 de las lecturas supera el umbral durante el tiempo fijado, con el mínimo de pedidos
- **THEN** llega un aviso de lecturas lentas

#### Scenario: Un solo pedido lento
- **WHEN** hay menos pedidos que el mínimo y uno es lento
- **THEN** no llega ningún aviso

#### Scenario: Primera tarea en revisión
- **WHEN** queda en revisión la primera tarea desde el arranque
- **THEN** llega un aviso

#### Scenario: Collector detenido
- **WHEN** el Collector no entrega datos durante el tiempo fijado
- **THEN** llega el aviso de falta de telemetría

### Requirement: Normalización
El sistema MUST avisar cuando la condición de una alerta termina.

#### Scenario: Demora resuelta
- **WHEN** la velocidad vuelve a estar dentro del límite
- **THEN** llega el aviso de normalización de esa alerta

### Requirement: Aviso accionable
Cada alerta MUST indicar severidad, responsable, suplente y un procedimiento existente. Un responsable sin definir MUST mostrarse como `(TBD)`.

#### Scenario: Procedimiento
- **WHEN** llega un aviso
- **THEN** su enlace lleva a la primera acción para ese caso

### Requirement: Umbrales configurables
Los límites de demora, errores y mínimo de pedidos MUST estar en un único archivo, separados de las reglas.

#### Scenario: Ajuste
- **WHEN** se cambia un umbral y se recarga la configuración
- **THEN** la alerta usa el valor nuevo sin modificar su regla

### Requirement: Avisos agrupados
El sistema MUST agrupar avisos repetidos y MUST omitir los que son consecuencia de una caída ya avisada.

#### Scenario: Base caída
- **WHEN** la base se cae y además suben los errores
- **THEN** llega el aviso de la caída y no el de errores

### Requirement: Alertas comprobadas
Toda alerta MUST tener una prueba que la dispare y la normalice, y MUST citar solo métricas existentes.

#### Scenario: Alerta muda
- **WHEN** una alerta cita una métrica que no existe
- **THEN** la verificación falla y la nombra

### Requirement: Aviso de cola detenida
El sistema MUST avisar cuando el trabajador deja de atender la cola durante 5 minutos, aunque su proceso siga vivo.

#### Scenario: Trabajador detenido
- **WHEN** pasan 5 minutos sin latido de la cola
- **THEN** llega un aviso con la primera acción a tomar

#### Scenario: Cola trabada
- **WHEN** una tarea supera su plazo sin terminar y el proceso sigue vivo
- **THEN** el latido se corta y llega el mismo aviso

#### Scenario: Cola sin tareas
- **WHEN** no hay tareas y el trabajador funciona
- **THEN** no llega ningún aviso

#### Scenario: Consecuencia de otra caída
- **WHEN** ya se avisó que la API no está disponible o que falta la telemetría
- **THEN** no llega además el aviso de cola detenida

#### Scenario: Vuelve a funcionar
- **WHEN** el trabajador retoma la cola
- **THEN** llega el aviso de normalización

### Requirement: Aviso por tareas que esperan demasiado
Si una tarea lleva lista más de 5 minutos cuando el trabajador la toma, el sistema MUST avisar. El límite es provisorio, a confirmar con D08.

#### Scenario: La cola no da abasto
- **WHEN** el trabajador toma una tarea que llevaba lista más de 5 minutos
- **THEN** queda anotado y se activa `TareaDemorada`

#### Scenario: Cola al día
- **WHEN** las tareas se toman antes de ese límite
- **THEN** no hay aviso

### Requirement: Aviso de rechazos por cupo
El sistema MUST avisar cuando se rechaza alguna baja por falta de cupo, y cuando los rechazos de otro tipo superan el umbral en 5 minutos.

#### Scenario: Baja rechazada
- **WHEN** se rechaza una baja por falta de cupo, aunque sea la primera desde el arranque
- **THEN** llega un aviso de severidad alta

#### Scenario: Rechazos sueltos
- **WHEN** hay menos rechazos de otro tipo que el umbral
- **THEN** no llega ningún aviso

#### Scenario: Rechazos sostenidos
- **WHEN** los rechazos de otro tipo superan el umbral
- **THEN** llega un aviso que dice el tipo y no la inmobiliaria
