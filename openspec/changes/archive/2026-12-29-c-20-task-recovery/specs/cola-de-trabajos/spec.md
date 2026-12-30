# Spec Delta

## ADDED Requirements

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
