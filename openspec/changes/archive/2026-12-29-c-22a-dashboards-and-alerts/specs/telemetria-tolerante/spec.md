## ADDED Requirements

### Requirement: Operación sin alertas
Los servicios MUST arrancar, atender y entregar versiones aunque Prometheus, Alertmanager o Grafana no respondan.

#### Scenario: Componentes detenidos
- **WHEN** se detienen Prometheus, Alertmanager y Grafana
- **THEN** los pedidos se atienden igual, y siguen llegando registros y trazas

#### Scenario: Entrega con la telemetría rota
- **WHEN** falla el reinicio de uno de esos componentes durante una entrega
- **THEN** la versión queda en marcha y se muestra una advertencia
