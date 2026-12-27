# cola-de-trabajos Specification

## Purpose

Guardar tareas para después y que cada una tenga un solo efecto.

## Requirements

### Requirement: Tarea guardada con el cambio
La API MUST guardar la tarea en la misma transacción que el cambio que la origina.

#### Scenario: El cambio se deshace
- **WHEN** la transacción falla después de agregar la tarea
- **THEN** no queda ni el cambio ni la tarea

#### Scenario: Intención repetida
- **WHEN** se agrega otra vez la misma tarea para el mismo comando y recurso
- **THEN** sigue habiendo una sola

### Requirement: Un solo trabajador por tarea
Una tarea MUST tener un único intento vigente.

#### Scenario: Dos trabajadores a la vez
- **WHEN** dos trabajadores intentan tomar la misma tarea
- **THEN** uno la toma y el otro no la procesa

#### Scenario: Intento vencido
- **WHEN** vence el plazo, otro trabajador retoma la tarea y el primero intenta confirmar
- **THEN** el primero no confirma y no deja efecto

#### Scenario: Vencido sin reemplazo
- **WHEN** vence el plazo y nadie retomó la tarea
- **THEN** el intento tampoco puede confirmar

### Requirement: Efecto y confirmación juntos
El resultado de una tarea y su estado `completo` MUST guardarse en la misma transacción.

#### Scenario: Corte al confirmar
- **WHEN** el trabajador se interrumpe antes de confirmar
- **THEN** no queda efecto y la tarea vuelve a tomarse al vencer

### Requirement: Separación por agencia
El trabajador MUST leer y escribir solo en la agencia de la tarea que atiende.

#### Scenario: Consulta sin agencia
- **WHEN** el trabajador consulta tareas sin fijar una agencia
- **THEN** no obtiene ninguna

#### Scenario: Búsqueda entre agencias
- **WHEN** busca la próxima tarea
- **THEN** recibe solo el identificador de la agencia y el de la tarea

#### Scenario: Agencia suspendida
- **WHEN** se suspende una agencia con tareas pendientes o en curso
- **THEN** no se toman las pendientes y la que está en curso no confirma

### Requirement: Seguimiento por comando
La API y el trabajador MUST registrar el comando de cada tarea, sin datos personales.

#### Scenario: Buscar por comando
- **WHEN** se busca un comando
- **THEN** aparecen el pedido que creó la tarea y cada intento
