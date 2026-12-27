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

Dos agencias inventadas, `ensayo-norte` y `ensayo-sur`, con la referencia `campo-1` repetida a propósito. Con el entorno en marcha:

```powershell
docker compose -f infra/compose.yml run --rm --build datos
```

Se puede repetir: agrega lo que falte y no modifica lo existente. Si la base tiene una agencia ajena al juego, no carga nada. Los datos están en `apps/api/datos_sinteticos/` y no entran en las imágenes que se despliegan.

**Nunca uses datos reales** antes de la autorización del piloto.

## Base de datos

El arranque crea los usuarios de la base y aplica las migraciones antes de iniciar la API.

| Usuario | Quién lo usa | Conexiones |
|---|---|---|
| `coevo` | Superusuario. Solo la preparación y la consulta manual | Lo que queda libre |
| `coevo_migraciones` | Migraciones y datos sintéticos | 3 |
| `coevo_api` | API | 18 |
| `coevo_trabajador` | Trabajador | 2 |

### Antes de elegir agencia

- Con `persona` y sin agencia, la transacción lee los vínculos activos propios, sus agencias activas y el registro de esa persona.
- `agencia_por_slug(slug)` devuelve el identificador de una agencia activa, o nada.
- `persona_por_identidad(emisor, sujeto)` devuelve el identificador de quien inició sesión. La usan la API y plataforma.
- Plataforma tiene su rol, `coevo_plataforma`, que todavía no inicia sesión.

### Consultar datos de una agencia

La base solo muestra filas de la agencia fijada en la transacción. En la API se hace siempre así:

```python
from coevo_api.db.grupos import Lectura


@router.get("/agencias/{agenciaId}/ofertas", operation_id="E02_05")
def listar(agenciaId: UUID, lectura: Lectura) -> ...:
    # Antes: comprobar que la persona puede actuar en esta agencia.
    with lectura.transaccion(agencia=agenciaId, persona=persona_id) as conexion:
        ...
```

`Lectura` no permite escribir; para eso está `Escritura`. Sin agencia, la consulta vuelve vacía y la escritura falla. **La base separa agencias, pero no decide permisos**: eso lo hace la API antes de abrir la transacción.

El superusuario ve todo. Para comprobar el aislamiento, no uses `psql -U coevo`.

### Agregar una migración

1. Creá `apps/api/coevo_api/db/migraciones/versions/v0002_<tema>.py`, con `revision = "0002"` y `down_revision = "0001"`. Los números son correlativos.
2. Toda tabla nueva lleva `agencia_id`, seguridad por fila activada y forzada, su política y sus permisos. Si falta la protección, las pruebas la nombran y fallan.
3. Primero agregá y en una entrega posterior quitá: la versión anterior tiene que seguir funcionando.
4. Para modificar datos existentes, recorré las agencias y fijá cada una. Sin agencia fijada, el cambio no alcanza ninguna fila y **no da error**.

### Presupuesto de conexiones

| Parte | Por réplica | Máximo, con dos réplicas |
|---|---|---|
| API: lectura | 5 | 10 |
| API: escritura | 3 | 6 |
| API: control de estado | 1 | 2 |
| Trabajador | 1 | 2 |
| Migraciones | — | 3 |
| **Total** | | **23** |

La base admite 40, así que quedan 17 para administrar. Medido con los tres usuarios al máximo: 25 en uso y 15 libres, contando la medición. Durante un cambio de versión sin carga, el pico fue de 5.

Hasta 10 pedidos esperan una conexión de cada grupo, durante 2 segundos como máximo. El resto recibe un 429. Los números están en `apps/api/coevo_api/db/grupos.py`, `usuarios.py` y `infra/compose.yml`; se cambian juntos.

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

El primer arranque crea un certificado y una clave al azar por usuario de la base. Cada una vive en su propio volumen de Docker, que solo se monta donde se usa. No pasan por la carpeta del proyecto. Las claves externas, como la de Clerk, se definen en su ficha.

## Cambiar de versión y volver atrás

Las imágenes se etiquetan con `COEVO_VERSION`; conviene usar el SHA del commit. Desde Git Bash:

```bash
bash infra/entregar.sh <version>
```

Aplica las migraciones, prueba la versión nueva sin enviarle pedidos y, si queda lista, reemplaza la actual. Si algo falla, la actual sigue atendiendo. El resultado se anota en `infra/entregas.log`, que no se versiona.

**Para volver atrás, usá el mismo comando con la versión anterior.** Los datos se conservan y el esquema no retrocede. El reemplazo deja el servicio sin responder por unos segundos: 9 y 17 en dos mediciones locales.

La vuelta a una versión de C-01 es distinta, porque su entorno no tiene estos usuarios: usá también el `infra/compose.yml` de esa versión.
