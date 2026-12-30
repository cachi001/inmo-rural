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

### Requirement: Límite de intentos por tarea
Cada tarea MUST tener su propio límite de intentos, y su número de intento MUST NOT volver atrás.

#### Scenario: Límite inicial
- **WHEN** una tarea falla cinco veces
- **THEN** queda en `revision` y no se informa éxito

#### Scenario: Después de un reintento
- **WHEN** se reintenta una tarea que agotó sus cinco intentos
- **THEN** el siguiente es el sexto, admite hasta cinco más y repite las esperas desde la primera

### Requirement: Revalidar el acceso al confirmar
Antes de confirmar, el trabajador MUST comprobar que la persona que pidió la tarea tenga una membresía activa en esa agencia.

#### Scenario: Acceso vigente
- **WHEN** la persona conserva su acceso
- **THEN** la tarea se confirma

#### Scenario: Acceso perdido con la comprobación activa
- **WHEN** el acceso se suspende o se revoca durante la tarea y la comprobación está activa
- **THEN** no queda efecto y la tarea pasa a `revision` sin reintentarse

### Requirement: Modo sombra de la revalidación
La comprobación del acceso MUST empezar en modo sombra: registra lo que habría frenado, sin cambiar el resultado.

#### Scenario: Acceso perdido en modo sombra
- **WHEN** la persona perdió su acceso y la comprobación está en modo sombra
- **THEN** la tarea se confirma igual que antes
- **AND** queda un registro con agencia, comando e intento, sin datos de la persona

#### Scenario: La comprobación falla en modo sombra
- **WHEN** la comprobación no se puede hacer
- **THEN** se registra y no impide confirmar

#### Scenario: Configuración desconocida
- **WHEN** el modo configurado no es ninguno de los previstos
- **THEN** el trabajador no arranca y nombra la variable

### Requirement: Recuperación ante cortes
Un corte del trabajador, de la base o del almacén, en cualquier paso, MUST dejar la tarea recuperable y con un solo efecto.

#### Scenario: Corte del trabajador
- **WHEN** el trabajador se corta antes o después de guardar la copia, sin haber confirmado
- **THEN** otro intento la completa y queda una sola copia registrada

#### Scenario: Corte del almacén
- **WHEN** el almacén no responde y después vuelve
- **THEN** la tarea espera, se reintenta sola y se completa

### Requirement: Latido de la cola
El trabajador MUST registrar periódicamente que su cola avanza, y dejar de hacerlo si queda trabada.

#### Scenario: Cola en marcha
- **WHEN** el trabajador atiende o espera tareas con normalidad
- **THEN** deja un registro por minuto

#### Scenario: Cola trabada
- **WHEN** el proceso vive pero una tarea supera su plazo sin terminar
- **THEN** deja de registrar el latido

### Requirement: Turnos entre agencias
El trabajador MUST alternar entre las agencias activas que tengan tareas listas. Dentro de una agencia MUST atender primero la más antigua.

#### Scenario: Una agencia con muchas tareas
- **WHEN** A tiene 300 tareas listas y B agrega una
- **THEN** la de B se atiende después de, como máximo, una más de A

#### Scenario: Tres agencias
- **WHEN** A y B tienen muchas tareas listas y C agrega una
- **THEN** la de C se atiende en la misma vuelta, sin esperar a que terminen A ni B

#### Scenario: Una sola agencia con tareas
- **WHEN** solo A tiene tareas listas
- **THEN** se atienden seguidas, sin esperas por las demás

#### Scenario: Tareas que fallan
- **WHEN** todas las tareas de A fallan o agotaron sus intentos
- **THEN** B conserva su turno, sin esperas agregadas

#### Scenario: Cambio de versión
- **WHEN** durante una entrega conviven el trabajador anterior y el nuevo
- **THEN** los dos toman tareas y cada una tiene un solo efecto
