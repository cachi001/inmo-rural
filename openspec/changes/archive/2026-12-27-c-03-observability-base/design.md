# Design

## Context

La API y el trabajador escriben texto plano en la salida estándar. NGINX no anota direcciones ni rutas. La API inventa un `trace_id` en cada error, sin relación con ningún registro. Los motivos están en [proposal.md](proposal.md) y el punto de partida, en `Definitiva/11-Propuesta-observabilidad.md`.

### Qué se filtra sin cuidado

Se probaron las librerías de OpenTelemetry con datos señuelo, en Python 3.14, el 2026-12-26. Con su configuración de fábrica salieron:

| Dato señuelo | Dónde apareció |
|---|---|
| Ruta y parámetros del pedido | `http.target` y `http.url` |
| Valor escrito dentro del SQL | `db.statement` |
| Texto del error | mensaje, detalle de la excepción y estado de la traza |
| Navegador | `http.user_agent` |

Además, aceptan el identificador que mande cualquier visitante, y la librería de SQLAlchemy no arranca sin `greenlet`, que el proyecto no usa.

## Goals / Non-Goals

**Goals:**

- Que con el `trace_id` de un error se encuentren su traza y sus registros.
- Que un dato no previsto se descarte, en lugar de publicarse.

**Non-Goals:**

- Medir velocidad o avisar de fallas: es C-22.
- Reemplazar el historial de negocio, que sigue en PostgreSQL.

## Recorrido

```mermaid
flowchart LR
  V["Visitante"] --> N["NGINX: crea el identificador"]
  N --> W["Web"]
  N --> A["API"]
  A --> B[("PostgreSQL")]
  T["Trabajador"] --> B
  W --> C["Collector: segundo filtro"]
  A --> C
  T --> C
  C --> J["Jaeger · 7 días"]
  C --> L["Loki · 14 días"]
```

## Decisions

### 1. NGINX crea el identificador

NGINX ya genera un `$request_id` de 32 caracteres, el mismo largo que un identificador de traza. Con él arma la cabecera `traceparent` y **reemplaza la que mande el visitante**, para que nadie elija ni repita identificadores. También lo anota en su registro.

El contrato exige que `trace_id` tenga formato UUID. Es el mismo valor, con guiones.

### 2. Lista cerrada, en dos lugares

Un filtro en el módulo común deja pasar solo estos datos, en registros y trazas:

- servicio, versión y nivel;
- plantilla de ruta, método y código HTTP;
- agencia y comando, como identificadores opacos;
- número de intento, y versión y lote de RN08;
- tipo de error, sin su texto ni su detalle.

En los registros, el mensaje es un texto fijo del código: los datos van en campos aparte. El Collector repite el filtro, por si un servicio nuevo no usa el módulo.

Se descartó una lista de datos prohibidos, porque deja pasar todo lo que nadie previó.

### 3. Una traza por transacción, sin SQL

`Grupo.transaccion`, creada en C-02, registra su duración, la espera por la conexión y si leyó o escribió. No guarda la consulta. Se descarta la librería de SQLAlchemy: exige `greenlet`, copia el SQL y abre una traza por consulta.

### 4. Envío de registros · aprobado el 2026-12-26

| Opción | A favor | En contra |
|---|---|---|
| **Desde el servicio al Collector (recomendada)** | Un solo camino para registros y trazas. No agrega servicios | Lo que falla antes de iniciar el módulo queda solo en Docker. NGINX y PostgreSQL no llegan a Loki |
| Agente Alloy, sugerido en `Definitiva/11` | Reúne la salida de todos los contenedores | Necesita acceso a Docker: quien tome el agente controla el servidor. Lee sin filtrar lo que escriba cualquier contenedor |

La recomendada no ata la aplicación a Loki, que era el motivo para sugerir Alloy: los servicios solo conocen el Collector. Los registros siguen saliendo también por la salida estándar, con tamaño limitado.

### 5. Sin telemetría, los servicios siguen

El envío es en segundo plano, con una cola de tamaño fijo: si se llena, se descarta lo que sobra. Los servicios no esperan al Collector para arrancar, y al apagarse tienen un plazo máximo para enviar lo pendiente. `OTEL_SDK_DISABLED` lo apaga por completo.

### 6. Componentes · aprobados el 2026-12-26

| Componente | Versión publicada | Para qué |
|---|---|---|
| `opentelemetry-sdk` y exportador OTLP por HTTP | 1.46.2 | Trazas y registros en Python |
| `structlog` y `pino` | 26.1.0 y 10.4.0 | Escribir los registros |
| Partes de `@opentelemetry/sdk-node` | 0.303.0 y 3.2.0 | Trazas y registros en el servidor de la web |
| OpenTelemetry Collector | 0.167.0 | Recibir, filtrar y repartir |
| Jaeger | 2.23.0 | Guardar y mostrar trazas |
| Loki | 3.7.11 | Guardar y buscar registros |

Se probaron juntos en el entorno completo. Al implementar hubo dos cambios respecto de lo aprobado, los dos para usar menos:

- **Sin `opentelemetry-instrumentation-fastapi`.** Era una versión beta y había que quitarle casi todo lo que anota. La reemplaza un módulo propio corto, `apps/api/inmorural_api/telemetria.py`.
- **Partes de `sdk-node`, no el paquete entero.** Este suma exportadores y métricas que no se usan. Se instalan directamente sus paquetes de trazas, registros y envío, del mismo proyecto.

### 7. Sin acceso desde afuera

Collector, Jaeger y Loki van en redes internas, sin puertos publicados. La base no comparte red con ellos. Para mirar Jaeger en el equipo se habilita un perfil de Compose que lo abre solo en `127.0.0.1`. Quién lo ve en un servidor se decide en C-22.

## Risks / Trade-offs

- **[Next.js o una librería cambia los datos que anota]** → lo que no está en la lista se descarta, y las pruebas con señuelos lo verifican.
- **[Alguien escribe un dato personal dentro del mensaje]** → un control de estilo rechaza mensajes armados con variables.
- **[La telemetría ocupa mucha memoria]** → cada servicio tiene su límite, y el consumo medido queda en la guía. Falta para elegir el servidor.
- **[El identificador de agencia permite agrupar su actividad]** → es opaco, `Definitiva/11` lo permite y el acceso es interno.

## Migration Plan

1. Unir C-01 y C-02, y traer `develop` a esta rama.
2. Entregar con `infra/entregar.sh`, que al final reinicia la telemetría sin condicionar la entrega.
3. Para volver atrás, usar la versión anterior. No hay cambios en la base.

## Open Questions

1. ¿Se validan las opciones de D02?
