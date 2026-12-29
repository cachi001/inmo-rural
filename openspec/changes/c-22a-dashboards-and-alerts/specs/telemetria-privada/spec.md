## ADDED Requirements

### Requirement: Métricas y avisos sin datos personales
Las métricas, los tableros y los avisos MUST excluir datos personales, textos de error e identificadores de personas, ofertas, agencias y comandos.

#### Scenario: Datos señuelo en métricas
- **WHEN** un pedido lleva un teléfono, un correo, una coordenada y un texto en la ruta, los parámetros, las cabeceras y el cuerpo
- **THEN** ninguno aparece en Prometheus, Alertmanager ni en los avisos

#### Scenario: Comprobación fallida
- **WHEN** una comprobación de estado falla con un mensaje de error
- **THEN** la métrica registra la falla sin guardar el mensaje
