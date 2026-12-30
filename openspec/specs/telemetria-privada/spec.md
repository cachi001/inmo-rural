# telemetria-privada Specification

## Purpose

Que ningún registro ni traza guarde datos personales o privados.

## Requirements

### Requirement: Lista cerrada de datos
Los servicios MUST enviar solo los datos de la lista aprobada y descartar el resto antes de que salgan.

#### Scenario: Datos señuelo
- **WHEN** un pedido lleva un teléfono, un correo, una coordenada y un texto en la ruta, los parámetros, las cabeceras y el cuerpo
- **THEN** ninguno aparece en los registros, en Loki ni en Jaeger

#### Scenario: Dato no previsto
- **WHEN** el código agrega un dato que no está en la lista
- **THEN** ese dato no se envía y el resto del registro sí

### Requirement: Errores sin contenido
Un error MUST registrarse con su tipo, sin su texto, su detalle ni los valores de la consulta.

#### Scenario: Error con datos
- **WHEN** falla una operación y el texto del error contiene un dato señuelo
- **THEN** el registro nombra el tipo de error y el señuelo no aparece en ningún lado

### Requirement: Segundo filtro
El Collector MUST aplicar la misma lista a todo lo que recibe.

#### Scenario: Servicio sin el módulo común
- **WHEN** un servicio envía directamente un dato fuera de la lista
- **THEN** el dato no llega a Loki ni a Jaeger

### Requirement: Métricas y avisos sin datos personales
Las métricas, los tableros y los avisos MUST excluir datos personales, textos de error e identificadores de personas, ofertas, agencias y comandos.

#### Scenario: Datos señuelo en métricas
- **WHEN** un pedido lleva un teléfono, un correo, una coordenada y un texto en la ruta, los parámetros, las cabeceras y el cuerpo
- **THEN** ninguno aparece en Prometheus, Alertmanager ni en los avisos

#### Scenario: Comprobación fallida
- **WHEN** una comprobación de estado falla con un mensaje de error
- **THEN** la métrica registra la falla sin guardar el mensaje
