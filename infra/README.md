# Levantar el proyecto

Hace falta Docker con Compose y el repositorio. Nada más: Python, Node y las dependencias viven en las imágenes.

## Arranque

Desde la raíz:

```powershell
docker compose -f infra/compose.yml up --build --wait
```

Abrí <https://coevo.localhost:8443>. La primera vez el navegador avisa que no conoce el certificado: es el de tu equipo, creado en el arranque. Aceptalo para seguir.

Si un antivirus como Kaspersky muestra su propia pantalla de «sitio no confiable», es por el mismo motivo. Podés continuar solo para `coevo.localhost`; no hace falta desactivarlo.

| Para | Comando |
|---|---|
| Ver el estado | `docker compose -f infra/compose.yml ps` |
| Ver los registros | `docker compose -f infra/compose.yml logs -f api` |
| Detener sin perder datos | `docker compose -f infra/compose.yml down` |
| **Borrar todos los datos y las claves** | `docker compose -f infra/compose.yml down -v` |

La base no publica puertos. Para consultarla:

```powershell
docker compose -f infra/compose.yml exec base psql -U coevo
```

### Opciones

Se definen como variables de entorno antes de arrancar.

| Variable | Por defecto | Para qué |
|---|---|---|
| `COEVO_PUERTO_HTTPS` | 8443 | Puerto del sitio |
| `COEVO_PUERTO_HTTP` | 8080 | Puerto que redirige a HTTPS |
| `COEVO_NOMBRE` | `coevo.localhost` | Nombre del sitio |
| `COEVO_ORIGENES` | vacío | Otros orígenes que pueden llamar a la API, separados por comas |
| `COEVO_VERSION` | `local` | Etiqueta de las imágenes |
| `COMPOSE_PROJECT_NAME` | `coevo` | Separa los datos de dos copias de trabajo |

## Datos sintéticos

Todavía no hay tablas. C-02 agrega las migraciones y los datos de dos agencias en `apps/api/coevo_api/db/`, y completa acá cómo cargarlos. **Nunca uses datos reales** antes de la autorización del piloto.

## Agregar un módulo

| Parte | Qué crear | Qué pasa |
|---|---|---|
| API | `apps/api/coevo_api/<modulo>/__init__.py` y `rutas.py` con `router` | Se publica bajo `/api/v1` |
| Menú | `apps/web/<modulo>/menu.ts` con `menu` | Aparece en el menú |
| Pantallas | `apps/web/app/<ruta>/page.tsx` | Next.js la publica |

Cada operación declara su `operation_id`, igual al del [contrato](../Definitiva/anexos/openapi.json). Si no figura ahí, la integración falla. La zona que una ficha nombra como `apps/api/ofertas/` es `apps/api/coevo_api/ofertas/`.

## Controles

Son los mismos que corren en cada pull request. En Windows, desde Git Bash:

```bash
bash infra/controles.sh python
bash infra/controles.sh web
bash infra/controles.sh secretos
bash infra/pruebas/integral.sh
```

El último levanta un entorno temporal en los puertos 18080 y 18443, prueba caídas, persistencia y reversión, y lo borra. No toca tus datos.

Si cambia el contrato, regenerá el cliente con `sh infra/generar-cliente.sh`.

## Claves

El primer arranque crea una clave al azar y un certificado en volúmenes de Docker, que solo se montan en los servicios que los usan. No pasan por la carpeta del proyecto. Las claves externas, como la de Clerk, se definen en su ficha.

## Volver a la versión anterior

Las imágenes se etiquetan con `COEVO_VERSION`; conviene usar el SHA del commit. En PowerShell:

```powershell
$env:COEVO_VERSION = "<sha anterior>"
docker compose -f infra/compose.yml up --wait --no-build
```

Los datos se conservan. Desde C-02, volver atrás también exige que las migraciones sean compatibles con la versión anterior.
