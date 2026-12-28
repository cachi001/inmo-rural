# InmoRural · Propuesta de observabilidad para el piloto R14-S6

**Propuesta para decidir.** No cambia la especificación R14-S6 ni autoriza el piloto. Redactada el 26 de diciembre de 2026 a partir de lectura de código, configuración y guías de despliegue de la rama `main` de [MatyAlts/AI-Native-V5](https://github.com/MatyAlts/AI-Native-V5) (commit `9fe16ad2`, del mismo día). No se ejecutó ningún servicio ni se inspeccionó un servidor.

## Recomendación

Tomar de AI-Native-V5 el esquema **OpenTelemetry → Collector → Prometheus, Jaeger y Loki → Grafana, con Alertmanager**, su módulo común de instrumentación y sus reglas de privacidad. Corregir desde el primer día cuatro brechas observadas allí: despliegue incompleto, logs que no llegan a Loki, alertas sin métrica y falta de una prueba que lo detecte.

**Ese esquema completo sólo corre en el entorno de desarrollo de V5.** Su producción en EasyPanel no tiene Collector, Prometheus ni Grafana: según su guía de despliegue, se trabaja con logs y Sentry. Es un buen diseño de partida, pero no está probado allí en producción.

R14-S6 ya pide OpenTelemetry, Prometheus, Grafana y alertas (tareas B85, B91, B92 y B93). Esta propuesta agrega cómo resolverlo.

## 1. Qué usa AI-Native-V5

| Capa | Solución | Dónde está en ese proyecto |
| --- | --- | --- |
| Instrumentación | Un paquete común que cada servicio invoca al arrancar: trazas, métricas, logs JSON con `trace_id` y Sentry | `packages/observability` |
| Automática | FastAPI, httpx, SQLAlchemy y Redis; contexto W3C `traceparent` | Mismo paquete |
| Recolección | OpenTelemetry Collector por OTLP, con límite de memoria y lotes | `infrastructure/observability/otel-collector-config.yaml` |
| Almacenamiento (desarrollo) | Prometheus (métricas), Jaeger (trazas), Loki (logs) | `infrastructure/docker-compose.dev.yml` |
| Visualización (desarrollo) | Grafana con fuentes y 5 tableros versionados | `infrastructure/grafana/provisioning` |
| Alertas (definidas) | Reglas de Prometheus y Alertmanager por correo, con severidad e inhibición | `infrastructure/observability` |
| Errores | Sentry en backend y frontend, opcional y configurado para no enviar datos personales | `packages/observability`, `packages/ui/src/sentry.ts` |
| Salud | Comprobaciones comunes de base, Redis y HTTP para `/health/ready` | `health.py` |
| Decisión | OpenTelemetry como estándar (ADR-013) | `docs/adr/013-opentelemetry-observabilidad.md` |

## 2. Qué copiar y qué corregir

### Copiar

- **Un solo módulo de instrumentación** para API y trabajador.
- **Lista cerrada de etiquetas** en las métricas, sin identificadores por persona ni por registro.
- **Privacidad cerrada por defecto** en Sentry: sin datos personales, sin cuerpos de pedidos, sin variables locales, sin Session Replay.
- **Tableros y fuentes como archivos** versionados en el repositorio.
- **Severidad, agrupación e inhibición** de alertas, con enlace a un procedimiento.
- **Validación de arranque:** fuera de desarrollo, un servicio con configuración insegura no arranca y el log nombra las variables sin mostrar valores (`arranque.py`). Sirve para exigir también la configuración de telemetría.
- **Apagado por variable** (`OTEL_SDK_DISABLED`) y funcionamiento normal si la telemetría falta.

### Corregir

| Observado en V5 | Efecto | Qué hacer en InmoRural |
| --- | --- | --- |
| Producción (EasyPanel) no tiene Collector, Prometheus ni Grafana; las métricas salen y no llegan a ningún lado. El compose de producción sólo declara Alertmanager, aunque su cabecera anuncia el resto | En producción no hay métricas, trazas ni alertas por métricas | Desplegar el circuito completo en el ensayo y probarlo antes de dar por cumplida B92 |
| Los servicios escriben logs a la salida estándar y no hay agente que los envíe; el Collector espera logs por OTLP | Loki no recibe los logs de la aplicación | Agregar un agente (Grafana Alloy) o exportar logs por OTLP, y probar una búsqueda por `trace_id` |
| Alertas sobre `ctr_dlq_size`, `redis_stream_length` y `analytics_quartiles_below_threshold_total`, que no aparecen en el código de los servicios | Esas alertas probablemente nunca se disparen | Cada alerta nace con su métrica y una prueba que la dispare |
| Las alertas de latencia usan `http_server_duration_seconds`; la instrumentación HTTP de OpenTelemetry suele publicar milisegundos | Posible alerta muda. Falta confirmarlo contra el Prometheus real | Verificar en integración que toda métrica citada en una regla exista |
| El compose define `OTEL_EXPORTER_OTLP_ENDPOINT`, pero la guía de despliegue y los servicios usan `OTEL_ENDPOINT` | Cambiar la variable del compose no cambiaría el destino | Usar sólo las variables estándar de OpenTelemetry |

## 3. Arquitectura propuesta

```mermaid
flowchart LR
  N["NGINX"] --> C
  W["Web Next.js"] --> C
  A["API"] --> C["OpenTelemetry Collector"]
  T["Trabajador"] --> C
  C --> P["Prometheus"]
  C --> J["Jaeger"]
  C --> L["Loki"]
  P --> M["Alertmanager"] --> R["Guardia y suplente"]
  P --> G["Grafana"]
  J --> G
  L --> G
  W -. "errores, si se aprueba" .-> S["Sentry"]
  A -. "errores, si se aprueba" .-> S
```

Si el Collector se cae, las operaciones continúan y los búferes tienen límite (criterio de B85). Grafana, Prometheus y Jaeger quedan sin exposición pública.

## 4. Qué se registra y qué no

**Atributos permitidos en trazas y logs:** `trace_id`, servicio, versión desplegada, plantilla de ruta, código HTTP, código opaco de agencia, identificador opaco de comando, número de intento y versión y lote de RN08.

**Etiquetas permitidas en métricas:** servicio, plantilla de ruta, método, código HTTP, agencia, tipo de trabajo y resultado. Ningún identificador de oferta, persona, comando ni referencia.

**Prohibido en cualquier señal (B85):** teléfono, token, mensaje o texto preparado, coordenadas privadas, correo, motivos y folios, datos de compradores y URL con parámetros.

El historial de negocio (RN42) sigue en PostgreSQL. La telemetría no lo reemplaza ni acredita reservas, cierres o bajas.

## 5. Métricas, tableros y alertas

Los nombres son propuestos. **Los umbrales no se fijan aquí:** salen de la [ficha de carga D02](anexos/ficha-carga-D02.csv) y de los [límites D08](anexos/limites-recuperacion-D08.csv).

| Tablero | Señales |
| --- | --- |
| Entrega | Pedidos, errores y p50, p95 y p99 por ruta; 429 y 503 por agencia |
| Base de datos | Conexiones, espera del pool, duración de consultas y cancelaciones |
| Trabajos | `inmorural_queue_depth`, `inmorural_queue_oldest_seconds`, `inmorural_job_attempts_total`, `inmorural_job_lease_lost_total` |
| Reglas y publicación | `inmorural_rn08_info` (versión y lote), `inmorural_rn08_errors_total`, revisiones bloqueadas por 422 |
| Continuidad | Antigüedad del último respaldo y de la última restauración verificada, estado de la telemetría |

| Alerta | Condición | Severidad | Primera acción |
| --- | --- | --- | --- |
| Dato de otra agencia o privado entregado | Cualquier caso detectado | Crítica | Detener el piloto (RN47) |
| Oferta retirada u oculta entregada | Cualquier caso detectado | Crítica | Detener el piloto (RN47) |
| Primario inaccesible | Falla sostenida | Crítica | Interrumpir entregas y pasar a manual |
| Baja demorada bajo carga | Supera el límite D02 | Crítica | Liberar capacidad reservada para bajas |
| RN08 no evalúa o difiere entre API y trabajador | Cualquier diferencia | Alta | Bloquear enviar, aprobar y mostrar; volver al lote sano |
| Cola envejecida o intentos agotados | Supera el límite D02 | Alta | Conciliar antes de reintentar |
| Errores o latencia por ruta | Supera el límite D02 | Media | Buscar la etapa en la traza |
| Sin telemetría | Collector o servicio sin datos | Alta | Restituir; las operaciones siguen |

Las dos primeras no se deducen de la latencia ni de los errores HTTP: requieren comprobaciones propias en la API y pruebas sintéticas entre las dos agencias.

Cada alerta debe tener responsable, suplente, canal y procedimiento. Sin ellos, B93 no puede medirse.

## 6. Adaptación técnica

La API y el trabajador de InmoRural serán en **Python** (definido el 26 de diciembre de 2026; la sección de arquitectura de R14-S6 no lo fija). Los dos usan **structlog** para los logs en JSON, con `trace_id`, `span_id`, servicio y los atributos permitidos de la sección 4.

Se puede partir de `packages/observability` de V5, ajustando la lista de atributos y sumando el envío de logs a Loki, que allí no encontré. structlog escribe los logs, pero no los envía.

La web en Next.js usa **pino** para los logs en JSON de su código de servidor, con el mismo `trace_id` y los mismos atributos permitidos. Se registran sólo campos permitidos; `redact` es una protección adicional, porque no filtra datos escritos dentro del texto de un mensaje. El navegador y el entorno Edge quedan fuera y necesitan otro tratamiento.

Separar **vida** (`/health/live`) de **disponibilidad** (`/health/ready`): una réplica sin SQL sale del tráfico que lo necesita.

Retención inicial, tomada del ADR-013 de V5 y sujeta a acuerdo: trazas 7 días, métricas 30 días y logs operativos 14 días.

## 7. Plan dentro de los 14 sprints

| Sprint | Tarea de S6 | Entrega de observabilidad | Se da por hecha cuando |
| --- | --- | --- | --- |
| R03 | B85 (27 h) | Módulo común, Collector, Jaeger, Loki, salud y lista de atributos | Una petición se sigue hasta SQL y trabajo, sin datos privados |
| R10 | B91 (27 h) | Métricas de cupos y rechazos por agencia | La saturación de A no impide operar a B |
| R12 | B92 (24 h) | Prometheus, Grafana, Alertmanager, tableros y alertas | Cada alerta se disparó y normalizó al menos una vez |
| R12 | B93, B94 | Ensayos de saturación y recuperación usando los tableros | Tiempos comparados con D02 y D08 |

B85, B91 y B92 suman 78 horas ya presupuestadas, que también cubren trabajo ajeno a esta propuesta (por ejemplo, los cupos de B91). El agente de logs, Sentry y las comprobaciones de alertas **no están estimados**. Tampoco se midió si el conjunto entra en el entorno de USD 124 mensuales.

### Pruebas de aceptación propuestas

1. Apagar el Collector: las operaciones siguen y la memoria no crece sin límite.
2. Enviar valores señuelo (teléfono, coordenada, texto) y confirmar que no aparecen en trazas, logs, métricas ni Sentry.
3. Buscar en Loki y Jaeger con el mismo `trace_id`.
4. Fallar la integración si una regla cita una métrica inexistente.
5. Disparar cada alerta y adjuntar aviso, responsable, tiempos y normalización.

## 8. Decisiones a tomar

| Decisión | Opciones | Sugerencia |
| --- | --- | --- |
| Sentry | Usarlo, o dejar errores sólo en Loki | Decidirlo con D02: envía datos a un tercero y un mensaje de excepción puede contener texto del usuario |
| Alcance inicial | Circuito completo, o sólo Prometheus y Grafana | Completo en el ensayo: B85 pide correlacionar petición, SQL y trabajo |
| Envío de logs | Agente Alloy, u OTLP desde la aplicación | Alloy, para no acoplar la aplicación a Loki |
| Aviso de alertas | Correo, u otro canal | Un canal que la guardia atienda; validar correo antes de confiar en él |
| Quién opera | InmoRural o el titular del servicio | Definirlo antes de B92 |
