# telemetria-tolerante Specification

## Purpose

Que una falla de la telemetría no afecte el servicio.

## Requirements

### Requirement: Operación sin telemetría
Los servicios MUST arrancar, atender y apagarse aunque la telemetría no responda.

#### Scenario: Collector caído
- **WHEN** se detiene el Collector mientras se atienden pedidos
- **THEN** los pedidos siguen respondiendo, sin errores ni demoras apreciables

#### Scenario: Arranque sin telemetría
- **WHEN** los servicios arrancan con la telemetría detenida
- **THEN** quedan listos igual

#### Scenario: Apagado sin telemetría
- **WHEN** se apaga un servicio con envíos pendientes y el Collector caído
- **THEN** termina dentro de su plazo

### Requirement: Memoria limitada
Lo pendiente de envío MUST tener un tamaño máximo; al superarlo, se descarta.

#### Scenario: Caída prolongada
- **WHEN** se generan más datos que el máximo con el Collector caído
- **THEN** el exceso se descarta y la cola no crece

### Requirement: Recuperación
El envío MUST reanudarse sin reiniciar los servicios.

#### Scenario: Collector recuperado
- **WHEN** el Collector vuelve a responder
- **THEN** los pedidos nuevos aparecen en Jaeger y Loki

### Requirement: Consumo documentado
El proyecto MUST limitar la memoria de cada componente y documentar la medida.

#### Scenario: Elección del servidor
- **WHEN** se consulta la guía
- **THEN** indica el límite y el consumo medido de cada componente

### Requirement: Operación sin alertas
Los servicios MUST arrancar, atender y entregar versiones aunque Prometheus, Alertmanager o Grafana no respondan.

#### Scenario: Componentes detenidos
- **WHEN** se detienen Prometheus, Alertmanager y Grafana
- **THEN** los pedidos se atienden igual, y siguen llegando registros y trazas

#### Scenario: Entrega con la telemetría rota
- **WHEN** falla el reinicio de uno de esos componentes durante una entrega
- **THEN** la versión queda en marcha y se muestra una advertencia
