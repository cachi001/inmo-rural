# Descripción general

## Stack

| Capa | Tecnología |
|---|---|
| Web | Next.js y TypeScript; pino |
| API y trabajador | Python con FastAPI, SQLAlchemy, Alembic y Pydantic; structlog |
| Base de datos | PostgreSQL con PostGIS y seguridad por fila |
| Entrada | NGINX, con Docker |
| Regla RN08 | Función en Python durante el piloto; ZEN vuelve después |
| Mapas | MapLibre con Argenmap |
| Archivos | Almacén privado compatible con S3 |
| Observación | OpenTelemetry, Prometheus, Grafana, Loki, Jaeger, Alertmanager |

## Versiones

Consultadas ese día en npm, PyPI y Docker. **Falta probarlas juntas** en el primer armado.

| Componente | Versión |
|---|---|
| Python | 3.14 |
| Node.js | 26 |
| Next.js / React | 16.5.3 / 19.3.1 |
| TypeScript | 6.0.3 |
| PostgreSQL / PostGIS | 18 / 3.6 |
| FastAPI / SQLAlchemy | 0.168.5 / 2.1.10 |
| Alembic / Pydantic / psycopg | 1.20.1 / 2.14.4 / 3.3.11 |
| structlog / pino | 26.1.0 / 10.4.0 |
| MapLibre GL / @clerk/nextjs | 6.23.1 / 7.15.3 |


## Arquitectura

```mermaid
flowchart LR
  U["Panel y catálogo"] --> N["NGINX"]
  N --> W["Web Next.js"]
  N --> A["API Python"]
  W --> A
  K["Clerk"] --> A
  A --> D[("PostgreSQL + PostGIS")]
  T["Trabajador Python"] --> D
  A --> O["Almacén privado"]
  T --> O
  A --> M["Telemetría"]
  T --> M
```

La web no accede a la base. Redis es opcional y solo entra si una medición lo justifica.

## Integraciones externas

| Servicio | Uso | Si falla | Pendiente |
|---|---|---|---|
| Clerk (plan Pro) | Identidad, segundo factor y correo de invitación | Sin acceso privado ni invitaciones nuevas; el permiso lo decide siempre la API | Probar la invitación |
| Mapas (IGN) | Mapa base | La lista sigue funcionando | Condiciones de uso comercial |
| Almacenamiento S3 | Fotos privadas y respaldos | No se entregan fotos; ficha de texto si está autorizada | Proveedor |
| Compartir del teléfono | Texto y enlace a WhatsApp u otra app | Queda copiar | Se construye en C-19 |

No hay integración con portales, mensajería automática, catastro ni cobros en el piloto.

## Mapas y errores

- MapLibre con proveedor configurable. Piloto con Argenmap del IGN. Antes de producción: respuesta escrita del IGN sobre uso comercial o cambio a MapTiler Flex (USD 30 mensuales al 26/12/2026).
- Sentry no se usa en el piloto; los errores van a Loki, con alertas.

## Alojamiento

En un VPS, con proveedor y plan (TBD); ver [13](13_infraestructura_y_operacion.md). Como referencia, el entorno de S6 se estimó en USD 124 mensuales.

Docker, PostGIS y el trabajador en segundo plano no entran en un hosting compartido.

## API

49 operaciones bajo `/api/v1`: [contrato](../Definitiva/04-API.md) y [OpenAPI](../Definitiva/anexos/openapi.json).
