# Proposal

## Why

El proyecto está especificado y diseñado, pero no tiene código. C-01 crea la base común que necesitan las otras 24 fichas: un entorno que cualquiera levanta desde cero y una integración que avisa cuando algo se rompe. Cubre B10 y B11 y los controles S03 y S06.

## What Changes

- Monorepo con `apps/web`, `apps/api`, `apps/worker`, `packages/` e `infra/`.
- Docker Compose con NGINX, web, API, trabajador y PostgreSQL con PostGIS. Solo NGINX publica puertos.
- API en FastAPI bajo `/api/v1`, con errores en el formato `Fallo` del contrato y sondas que distinguen servicio iniciado de servicio listo.
- Web en Next.js sin acceso a la base. Si la API no responde, muestra indisponibilidad y no inventa datos.
- Cliente TypeScript generado desde `Definitiva/anexos/openapi.json`.
- Registro automático de rutas y de menú: un módulo se agrega creando su carpeta.
- HTTPS, HSTS, CORS cerrado y CSP. Secretos fuera del repositorio y de las imágenes, con escaneo.
- Integración continua con Ruff, tipos, pruebas, contrato, escaneo y arranque limpio.
- Reversión ensayada a la versión anterior, sin perder datos.

**Fuera de alcance:** tablas, migraciones y datos sintéticos (C-02), telemetría (C-03), ingreso con Clerk (C-04), cola de trabajos (C-05), reglas de negocio, despliegue en un VPS y datos reales.

## Capabilities

### New Capabilities

- `arranque-plataforma`: levantar los servicios desde cero, conocer su estado y conservar los datos.
- `contrato-api`: versión, formato de error y correspondencia entre la API, el contrato y el cliente.
- `registro-modulos`: incorporar rutas y entradas de menú sin tocar archivos comunes.
- `disponibilidad-web`: qué muestra la web cuando la API responde y cuando no.
- `seguridad-transporte`: cifrado, orígenes permitidos y cabeceras.
- `manejo-secretos`: dónde viven las claves y cómo se detecta una filtración.
- `entrega-verificable`: controles de cada cambio y vuelta a la versión anterior.

### Modified Capabilities

Ninguna. Es el primer cambio del proyecto.

## Impact

- **Código:** carpetas nuevas `apps/`, `packages/`, `infra/` y `.github/workflows/`. La zona de la ficha no nombra `apps/`, pero su alcance pide crearlo.
- **API:** el contrato no cambia. Las sondas quedan fuera de `/api/v1`.
- **Equipo:** frena a C-02. Hasta que se una, nadie más puede empezar.
- **Configuración compartida:** agrega el integrante `m1` a `.active-stack/team.json` y las habilidades de OpenSpec.
- **Pendiente:** D02. Se programa con sus opciones provisionales, pero la ficha no se cierra sin la validación del responsable técnico.
