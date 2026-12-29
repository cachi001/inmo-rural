# importes-de-cierre Specification

## Purpose

Guarda el importe de una venta como dato privado del encargado, separado del precio publicado y con historial de correcciones.

## Requirements

### Requirement: Importe opcional y solo de ventas
El importe SHALL ser opcional al cerrar una venta, positivo, en USD y menor a 1.000 millones. Un alquiler MUST NOT admitir importe de venta.

#### Scenario: Venta sin importe
- **WHEN** se cierra una venta sin monto
- **THEN** el cierre queda registrado con el importe pendiente, nunca en cero

#### Scenario: Alquiler con importe
- **WHEN** se envía un importe al cerrar un alquiler o sobre un cierre de alquiler
- **THEN** el pedido se rechaza y no se guarda nada

### Requirement: Correcciones con historial
Cada carga o corrección MUST agregar una versión con motivo y conservar las anteriores. Vale la de número más alto.

#### Scenario: Corrección
- **WHEN** el encargado corrige un importe
- **THEN** ve el nuevo y los anteriores, en orden

#### Scenario: Versión vieja
- **WHEN** dos correcciones parten de la misma versión del cierre
- **THEN** una se guarda y la otra recibe 409

#### Scenario: Repetir una corrección
- **WHEN** se repite una corrección ya guardada con la misma clave, aunque haya otra posterior
- **THEN** la respuesta es 200 con el historial actual y no se agrega otra versión

### Requirement: Privacidad del importe
Solo el encargado SHALL consultar o cargar importes. El importe MUST NOT aparecer en otras respuestas, registros, métricas ni trazas.

#### Scenario: Vendedor
- **WHEN** un vendedor pide o carga importes
- **THEN** la respuesta es 403
