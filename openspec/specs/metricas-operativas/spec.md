# metricas-operativas Specification

## Purpose
Define qué se mide del servicio y de las tareas, sin datos personales ni identificadores.

## Requirements

### Requirement: Métricas de pedidos, base y tareas
El sistema MUST medir cantidad, errores y duración de los pedidos por ruta, la espera de conexión a la base, y las tareas atendidas, fallidas y enviadas a revisión.

#### Scenario: Pedido atendido
- **WHEN** la API atiende un pedido
- **THEN** la métrica de su plantilla de ruta suma ese pedido con su duración y su código

#### Scenario: Tarea en revisión
- **WHEN** una tarea agota sus intentos o tiene un resultado incierto
- **THEN** aumenta la cantidad de tareas enviadas a revisión

### Requirement: Estado sin tráfico
El sistema MUST comprobar periódicamente si la API y la web responden, aunque nadie las use.

#### Scenario: Base caída sin visitantes
- **WHEN** la base deja de responder y no llega ningún pedido
- **THEN** la comprobación de la API indica la falla

### Requirement: Etiquetas acotadas
Las métricas MUST usar solo servicio, etapa, plantilla de ruta, método, código y resultado, y MUST tener un máximo de combinaciones.

#### Scenario: Dirección inexistente
- **WHEN** un visitante pide muchas direcciones distintas que no existen
- **THEN** no se crea una serie por cada una

### Requirement: Conservación de métricas
Las métricas MUST conservarse 30 días.

#### Scenario: Plazo configurado
- **WHEN** se consulta la configuración activa
- **THEN** indica 30 días

### Requirement: Medidas de la cola y de la revalidación
El sistema MUST medir el latido de la cola y mostrar las tareas que la revalidación en sombra habría frenado, sin identificar agencias, personas ni comandos.

#### Scenario: La cola avanza
- **WHEN** el trabajador atiende la cola
- **THEN** la medida del latido aumenta una vez por minuto

#### Scenario: Acceso perdido en sombra
- **WHEN** la revalidación en sombra habría frenado una tarea
- **THEN** el tablero la suma y la tarea se confirma igual

#### Scenario: Decidir el paso a modo activo
- **WHEN** se abre el tablero de tareas
- **THEN** muestra cuántas tareas se habrían frenado en el período elegido
