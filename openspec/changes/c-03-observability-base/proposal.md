# Proposal

## Why

Hoy, si un pedido falla o tarda, no hay forma de saber en qué etapa. Los registros quedan sueltos en cada contenedor y el `trace_id` que devuelve la API no lleva a ningún lado. C-03 permite seguir un pedido de punta a punta sin guardar datos personales, antes de que las fichas de negocio agreguen datos que proteger. Cubre B85 y M9.

## What Changes

- Un módulo común de telemetría para la API y el trabajador, con registros en JSON mediante structlog. La web usa pino en su servidor.
- Un identificador único por pedido, creado en NGINX. Es el mismo en los registros, en la traza y en el error que ve el usuario.
- Trazas de cada pedido y de cada transacción con la base, enviadas a Jaeger.
- Envío real de los registros a Loki.
- Una lista cerrada de datos permitidos. Lo que no está en ella se descarta antes de salir del servicio.
- Si la telemetría se cae, los servicios siguen y su memoria no crece sin límite.
- Trazas por 7 días y registros por 14.

**Fuera de alcance:** métricas, Prometheus, Grafana, Alertmanager, tableros y alertas (C-22); seguir un pedido hasta su trabajo en segundo plano, que se completa con la cola (C-05); telemetría del navegador; Sentry, descartado para el piloto.

## Capabilities

### New Capabilities

- `telemetria-privada`: qué datos pueden salir en registros y trazas.
- `trazas-correlacionadas`: seguir un pedido con un solo identificador.
- `registros-centralizados`: guardar y buscar los registros de todos los servicios.
- `telemetria-tolerante`: seguir funcionando sin la telemetría.

### Modified Capabilities

Ninguna en `openspec/specs/`: las de C-01 y C-02 todavía no se archivaron.

## Impact

- **Código:** `infra/telemetria/`, zona de la ficha. El módulo va en `packages/comun/` y no en `apps/api/telemetria/`, porque también lo usa el trabajador. Se tocan `apps/api`, `apps/worker`, `apps/web/comun`, `infra/compose.yml` e `infra/entrada/`.
- **Dependencias:** structlog y pino, ya aprobadas. OpenTelemetry está aprobado como herramienta; faltan aprobar los paquetes de `design.md`, decisión 6.
- **API:** el contrato no cambia. `trace_id` conserva su formato.
- **Equipo:** frena a C-04, C-05 y C-22.
- **Rama:** parte de C-02 en `6064fed`, todavía sin unir. C-03 no se une antes que C-02.
- **Pendiente:** cómo se envían los registros, los paquetes nuevos y D02.
