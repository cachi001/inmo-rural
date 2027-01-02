# Descripción general

## Versiones que conviene comparar

La instalación de desarrollo usa Compose. La alternativa documentada para EasyPanel separa siete servicios. Los registros de GitHub confirman pruebas en la base y en las dos ramas P20. El PR 70 cambia el contrato, el 69 incorpora el panel y el servidor. El número de OpenAPI sigue igual, por lo que el commit identifica la referencia.

El PR 71 cambia la experiencia del catálogo público sin incorporar operaciones de API ni migraciones. Su validación se registra aparte de las dos ramas de P20.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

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

Versiones de referencia de los manifiestos y las imágenes del proyecto. Para reproducir la instalación usá también los archivos de bloqueo de la revisión correspondiente.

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
| Clerk (plan Pro) | Identidad, segundo factor y contraseñas | Sin ingreso, altas ni cambios de contraseña; el permiso lo decide siempre la API | Segundo factor y recuperación reales |
| Mapas (IGN) | Mapa base | La lista sigue funcionando | Condiciones de uso comercial |
| Almacenamiento S3 | Fotos privadas y respaldos | La disponibilidad de fotos depende del almacén | Verificar destino externo de respaldos |
| Compartir del teléfono | Texto y enlace a WhatsApp u otra app | Queda copiar | Repetir la copia y el envío en teléfonos físicos |

No hay integración con portales, mensajería automática, catastro ni cobros en el piloto.

## Mapas y errores

- MapLibre con proveedor configurable. Piloto con Argenmap del IGN. Antes de producción: respuesta escrita del IGN sobre uso comercial o cambio a MapTiler Flex (USD 30 mensuales al 26/12/2026).
- Sentry no se usa en el piloto; los errores van a Loki, con alertas.

## Alojamiento

La [instalación inicial documentada](../infra/easypanel.md) usa EasyPanel en Hostinger. La capacidad contratada, las versiones activas y los costos actuales quedan por verificar. Ver [estimaciones originales y condiciones de operación](13_infraestructura_y_operacion.md).

Docker, PostGIS y el trabajador en segundo plano no entran en un hosting compartido.

## API

El [OpenAPI integrado](../Definitiva/anexos/openapi.json) registra 58 operaciones en 49 rutas bajo `/api/v1`. Seis admiten acceso sin sesión. Comparar el [inventario por operación](../docs/actualizacion/referencia.md) con el [documento de diseño](../Definitiva/04-API.md) cuando se investigue un cambio de alcance.
