# tableros-operativos Specification

## Purpose
Define qué muestran los tableros y quién puede abrirlos.

## Requirements

### Requirement: Tableros versionados
El proyecto MUST incluir en el repositorio los tableros Entrega, Base de datos, Tareas y Estado de la telemetría, que cargan sin pasos manuales.

#### Scenario: Primer uso
- **WHEN** se abre Grafana en un entorno nuevo
- **THEN** los cuatro tableros están disponibles con sus fuentes conectadas

#### Scenario: Demora
- **WHEN** una ruta responde más lento
- **THEN** el tablero Entrega muestra sus percentiles 50, 95 y 99 en aumento

### Requirement: Acceso local y de solo lectura
Los tableros MUST abrirse a pedido, solo desde el propio equipo, sin permitir cambios.

#### Scenario: Acceso desde afuera
- **WHEN** alguien intenta abrir Grafana, Prometheus o Alertmanager desde otro equipo o desde el contenedor de la web
- **THEN** no hay conexión

### Requirement: Sin métricas inexistentes
Toda métrica citada en un tablero MUST existir.

#### Scenario: Nombre equivocado
- **WHEN** un tablero cita una métrica que el sistema no publica
- **THEN** la verificación falla y la nombra
