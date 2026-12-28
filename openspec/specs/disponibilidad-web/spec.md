# disponibilidad-web Specification

## Purpose

Asegurar que la web diga la verdad sobre el estado del servicio y nunca reemplace datos faltantes por contenido simulado.

## Requirements

### Requirement: Lectura de prueba de punta a punta
La web MUST mostrar el estado real del servicio, leído de la API a través del recorrido completo.

#### Scenario: Servicio disponible
- **WHEN** una persona abre la página inicial y la API está lista
- **THEN** la página informa que el servicio está disponible

### Requirement: Indisponibilidad explícita
La web MUST informar la indisponibilidad cuando la API no responde, tarda demasiado o devuelve algo inválido, y MUST NOT mostrar datos simulados.

#### Scenario: API caída
- **WHEN** una persona abre la página inicial y la API está detenida
- **THEN** la página informa que el servicio no está disponible y ofrece reintentar
- **AND** no muestra datos de ejemplo ni detalles técnicos

#### Scenario: Recuperación
- **WHEN** la API vuelve y la persona reintenta
- **THEN** la página informa que el servicio está disponible

### Requirement: Web sin acceso a la base
La web MUST obtener datos solo por la API y MUST NOT recibir credenciales de la base.

#### Scenario: Revisión de la web
- **WHEN** se revisan sus dependencias, su configuración y el código que llega al navegador
- **THEN** no hay controladores, direcciones ni credenciales de la base
