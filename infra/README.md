# Levantar el proyecto

Hace falta Docker con Compose y el repositorio. Nada más: Python, Node y las dependencias viven en las imágenes.

Para subir al servidor con EasyPanel, sin Compose: [easypanel.md](easypanel.md).

## Arranque

Desde la raíz:

```powershell
docker compose -f infra/compose.yml up --build --wait
```

Abrí <https://inmorural.localhost:8443>. La primera vez el navegador avisa que no conoce el certificado: es el de tu equipo, creado en el arranque. Aceptalo para seguir.

Si un antivirus como Kaspersky muestra su propia pantalla de «sitio no confiable», es por el mismo motivo. Podés continuar solo para `inmorural.localhost`; no hace falta desactivarlo.

| Para | Comando |
|---|---|
| Ver el estado | `docker compose -f infra/compose.yml ps` |
| Ver los registros | `docker compose -f infra/compose.yml logs -f api` |
| Detener sin perder datos | `docker compose -f infra/compose.yml down` |
| **Borrar todos los datos y las claves** | `docker compose -f infra/compose.yml down -v` |

La base no publica puertos. Para consultarla:

```powershell
docker compose -f infra/compose.yml exec base psql -U inmorural
```

### Opciones

**No hace falta definir ninguna.** Para levantar el proyecto alcanza con el comando de arriba. Estas son para casos puntuales, como un puerto que ya está ocupado.

| Variable | Por defecto | Para qué |
|---|---|---|
| `INMORURAL_PUERTO_HTTPS` | 8443 | Puerto del sitio |
| `INMORURAL_PUERTO_HTTP` | 8080 | Puerto que redirige a HTTPS |
| `INMORURAL_NOMBRE` | `inmorural.localhost` | Nombre del sitio |
| `INMORURAL_SITIO` | la dirección del sitio, con su puerto | Comienzo del enlace de cada ficha, con `https://`. En un servidor en el puerto 443, sin el puerto |
| `INMORURAL_ORIGENES` | vacío | Otros orígenes que pueden llamar a la API, separados por comas |
| `INMORURAL_VERSION` | `local` | Etiqueta de las imágenes |
| `INMORURAL_PUERTO_JAEGER` | 16686 | Puerto de Jaeger, cuando se abre |
| `INMORURAL_PUERTO_GRAFANA` | 13000 | Puerto de Grafana, cuando se abre |

`COMPOSE_PROJECT_NAME` es una variable propia de Docker, no del proyecto. Solo sirve si en **la misma computadora** querés correr dos copias a la vez sin que compartan datos.

## Datos sintéticos

Dos agencias inventadas, `ensayo-norte` y `ensayo-sur`, con la referencia `campo-1` repetida a propósito. Con el entorno en marcha:

```powershell
docker compose -f infra/compose.yml run --rm --build datos
```

Se puede repetir: agrega lo que falte y no modifica lo existente. Si la base tiene una agencia ajena al juego, no carga nada. Los datos están en `apps/api/datos_sinteticos/` y no entran en las imágenes que se despliegan.

Son solo para probar: no los cargues en una base donde ya haya inmobiliarias reales (el comando se niega).

## Base de datos

El arranque crea los usuarios de la base y aplica las migraciones antes de iniciar la API.

| Usuario | Quién lo usa | Conexiones |
|---|---|---|
| `inmorural` | Superusuario. La preparación (usuarios y extensión PostGIS), los respaldos y la consulta manual | Lo que queda libre |
| `inmorural_migraciones` | Migraciones y datos sintéticos | 3 |
| `inmorural_api` | API | 22 |
| `inmorural_trabajador` | Trabajador | 2 |
| `inmorural_plataforma` | API, solo en operaciones de administración | 2 |

### Antes de elegir agencia

- Con `persona` y sin agencia, la transacción lee los vínculos activos propios, sus agencias activas y el registro de esa persona.
- `agencia_por_slug(slug)` devuelve el identificador de una agencia activa, o nada.
- `persona_por_identidad(emisor, sujeto)` devuelve el identificador de quien inició sesión. La usan la API y plataforma.
- `Plataforma` (en `db/grupos.py`) entra con `inmorural_plataforma`: ve las solicitudes y el contacto de cada inmobiliaria, no su equipo ni su cartera. Usalo solo después de `exigir_administrador`, y fijá `persona`: sin ella no ve ni sus propios comandos.

### Consultar datos de una agencia

La base solo muestra filas de la agencia fijada en la transacción. En la API se hace siempre así:

```python
from inmorural_api.db.grupos import Lectura


@router.get("/agencias/{agenciaId}/ofertas", operation_id="E02_05")
def listar(agenciaId: UUID, lectura: Lectura) -> ...:
    # Antes: comprobar que la persona puede actuar en esta agencia.
    with lectura.transaccion(agencia=agenciaId, persona=persona_id) as conexion:
        ...
```

`Lectura` no permite escribir; para eso está `Escritura`. Sin agencia, la consulta vuelve vacía y la escritura falla. **La base separa agencias, pero no decide permisos**: eso lo hace la API antes de abrir la transacción.

El superusuario ve todo. Para comprobar el aislamiento, no uses `psql -U inmorural`.

### Agregar una migración

1. Creá `apps/api/inmorural_api/db/migraciones/versions/vNNNN_<tema>.py`, con el número siguiente a la última y `down_revision` apuntando a ella. Los números son correlativos; si otra ficha se unió antes, renumerá la tuya.
2. Toda tabla nueva lleva `agencia_id`, seguridad por fila activada y forzada, su política y sus permisos. Si falta la protección, las pruebas la nombran y fallan.
3. Primero agregá y en una entrega posterior quitá: la versión anterior tiene que seguir funcionando.
4. Para modificar datos existentes, recorré las agencias y fijá cada una. Sin agencia fijada, el cambio no alcanza ninguna fila y **no da error**.

### Permiso para una ubicación exacta

Lo registra quien opera el servidor, cuando un encargado ya verificó la constancia del propietario. No hay pantalla ni ruta. La revisión tiene que ser un borrador con la entrada marcada.

La constancia (el folio, no el documento) entra por la entrada estándar, para que no quede en el historial. El comando la espera; terminá con Ctrl+D (en PowerShell, Ctrl+Z y Enter):

```bash
docker compose -f infra/compose.yml exec -T api python -m inmorural_api.ubicacion.permiso alta \
  --agencia <id> --revision <id> --persona <id de persona del encargado> --version <versión de la oferta> \
  --clave <uuid nuevo> --desde 2027-01-01T00:00:00-03:00 --hasta 2027-07-01T00:00:00-03:00
```

Para darlo de baja, `baja` con los mismos datos, sin fechas y con el motivo en lugar de la constancia. La baja es definitiva: para volver a respaldar hace falta otra revisión.

- Si no llega la respuesta, repetí con **la misma clave**: no se registra dos veces.
- Responde la versión nueva de la oferta o el motivo del rechazo, nunca coordenadas ni la constancia.
- Con el permiso vigente se publica la ubicación exacta y, si hay contorno, también se muestra en el recorrido 3D (M25). La constancia tiene que cubrir las dos cosas.

### Presupuesto de conexiones

| Parte | Por réplica | Máximo, con dos réplicas |
|---|---|---|
| API: lecturas del panel | 4 | 8 |
| API: guardados, cargas de fotos y cuentas | 2 | 4 |
| API: bajas, reservas y cierres | 1 | 2 |
| API: catálogo y ficha, sin sesión | 2 | 4 |
| API: fotos públicas | 1 | 2 |
| API: control de estado | 1 | 2 |
| API: administración | 1 | 2 |
| Trabajador | 1 | 2 |
| Migraciones | — | 3 |
| **Total** | | **29** |

La base admite 40, así que quedan 11 para administrar. Es la suma de los máximos: no se volvió a medir desde que se sumó la ficha pública. La medición anterior, con un máximo de 25, dio 27 en uso contando la propia. Durante un cambio de versión sin carga, el pico fue de 5.

Los números están en `apps/api/inmorural_api/db/grupos.py`, `usuarios.py` y `infra/compose.yml`; se cambian juntos.

### Cupos por inmobiliaria

Antes de ocupar un hilo o una conexión, cada pedido espera su turno. Ninguna inmobiliaria ocupa más de la mitad de un tipo, y ninguna persona más de la mitad de lo que le toca a su inmobiliaria. Al liberarse un lugar, pasa la que menos tiene en curso. El exceso recibe un 429 con `Retry-After`.

| Tipo | En curso (por inmobiliaria) | En espera (por inmobiliaria) | Plazo |
|---|---|---|---|
| Catálogo y ficha | 2 (1) | 40 (20) | 2 s |
| Fotos públicas | 4 (2) | 60 (30) | 5 s |
| Lecturas del panel | 4 (2) | 120 (60) | 5 s |
| Guardados | 2 (1) | 20 (10) | 2 s |
| Bajas: ocultar, proteger, mostrar, retirar, reservar, cerrar, y autorizar o revocar una foto | 1 | 20 (10) | 2 s |
| Cargas de fotos, contadas antes de recibir el archivo | 10 (5) | — | — |
| Análisis de una foto cargada | 1 | 10 (5) | 10 s, y da 503 |
| Altas y contraseñas, que esperan a Clerk | 1 | 6 (3) | 15 s |
| Consultas y estado de agencias, de plataforma | 1 | 20 (10) | 2 s |

- Los números son por réplica, provisorios hasta medir en el servidor definitivo, y están en `apps/api/inmorural_api/limites/tipos.py`.
- Una operación nueva cae en lecturas o guardados según su método. Si no pide sesión, hay que sumarla a `SIN_SESION`: una prueba lo controla.
- NGINX admite 100 pedidos a la vez por dirección de origen (`infra/entrada/`).
- Los rechazos se cuentan por tipo en `inmorural_cupos_rechazados_total`, sin decir de qué inmobiliaria son. La alerta la define C-22b.

## Agregar un módulo

| Parte | Qué crear | Qué pasa |
|---|---|---|
| API | `apps/api/inmorural_api/<modulo>/__init__.py` y `rutas.py` con `router` | Se publica bajo `/api/v1` |
| Menú | `apps/web/<modulo>/menu.ts` con `menu` | Aparece en el menú |
| Pantallas | `apps/web/app/<ruta>/page.tsx` | Next.js la publica |

Cada operación declara su `operation_id`, igual al del [contrato](../Definitiva/anexos/openapi.json). Si no figura ahí, la integración falla. La zona que una ficha nombra como `apps/api/ofertas/` es `apps/api/inmorural_api/ofertas/`.

## Tareas en segundo plano

> El trabajador busca tareas solo cuando hay algún tipo registrado en `TAREAS` (`apps/worker/inmorural_worker/__main__.py`). Desde C-11a atiende `preparar_copia`, la copia depurada de cada foto.

La API agrega una tarea dentro de la transacción del cambio, así se guardan los dos o ninguno:

```python
from inmorural_api.trabajos import encolar

with escritura.transaccion(agencia=agencia_id, persona=persona_id) as conexion:
    ...  # el cambio
    encolar(
        conexion, agencia=agencia_id, comando=comando_id, tipo="preparar_copia", recurso=archivo_id
    )
```

Cada tipo de tarea define dos pasos, según `Tarea` en `apps/worker/inmorural_worker/cola/`:

- `preparar` hace lo lento, sin transacción. Puede correr más de una vez, así que cada intento escribe en un lugar propio.
- `confirmar` guarda el resultado, en una transacción corta. Solo corre si el intento sigue vigente.

Si no se puede saber si hubo efecto, la tarea lanza `ResultadoIncierto`. Un tipo nuevo también requiere cambiar el modelo aprobado y su regla en la base.

| Estado | Qué significa |
|---|---|
| `pendiente` | Espera su turno o su próximo intento |
| `procesando` | Alguien la tomó. Si pasan 2 minutos sin terminar, otro la retoma |
| `completo` | Terminó, con un solo efecto |
| `revision` | Agotó sus intentos (5 al empezar), su resultado es incierto o quien la pidió perdió el acceso. No se reintenta sola |

Busca con `proximo_trabajo(ultima)`, la única lectura entre agencias: devuelve el identificador de la agencia y el de la tarea, y solo la puede usar el trabajador. **Las agencias con tareas listas se turnan** (C-22c): sigue la que viene después de la última atendida, y dentro de cada una va primero la tarea más antigua. Así, lo que una acumula no demora a las demás. El trabajador recuerda la última en memoria; al reiniciarse, la vuelta empieza de nuevo. `proximo_trabajo()`, sin argumento, es la de la versión anterior y queda para la entrega. Registrar un tipo en `TAREAS` alcanza para que empiece a atenderlo.

### Resolver lo que quedó a medias

Una tarea en `revision` aparece como error en los registros, con su agencia y su comando. Se resuelve desde el servidor:

```bash
docker compose -f infra/compose.yml exec -T worker python -m inmorural_worker.recuperacion tareas <agencia>
docker compose -f infra/compose.yml exec -T worker python -m inmorural_worker.recuperacion reintentar <agencia> <tarea>
docker compose -f infra/compose.yml exec -T worker python -m inmorural_worker.recuperacion fotos <agencia>
```

1. Buscá la causa en los registros y corregila. Si no, la tarea vuelve a `revision`.
2. Reintentá. La tarea recibe cinco intentos más y **su contador sigue subiendo**: así un intento viejo que quedó trabado no puede confirmar.

**No cambies el estado a mano en la base.** `fotos` lista los archivos fallidos y los objetos sin registro, y no borra nada. Una carga en curso también aparece sin registro hasta que se confirma: volvé a mirar más tarde. El comando no anota quién lo usó.

### Acceso de quien pidió la tarea

Antes de confirmar, el trabajador mira si esa persona sigue activa en la agencia. `INMORURAL_REVALIDAR_ACCESO` decide qué hace si no:

| Valor | Qué hace |
|---|---|
| `sombra`, por defecto | Confirma igual y registra «La revalidación en sombra habría frenado una tarea» |
| `activa` | No confirma y la deja en `revision` |

Antes de pasar a `activa`, mirá cuántas fueron en el tablero **Tareas**: una foto es de la inmobiliaria aunque se haya ido quien la subió.

### Latido

El trabajador registra «La cola avanza» una vez por minuto, y deja de hacerlo si una tarea supera su plazo sin terminar. A los 5 minutos avisa [TrabajadorDetenido](alertas/README.md#trabajadordetenido). Si una tarea llevaba lista más de 5 minutos cuando la toma, lo anota y avisa [TareaDemorada](alertas/README.md#tareademorada).

## Almacén de fotos

Las fotos viven en un almacén privado compatible con S3: [Garage](https://garagehq.deuxfleurs.fr/), servicio `almacen`, en la red `datos`. No publica puertos y no sirve nada sin firma: ni la lectura ni el listado anónimos. Lo usan solo la API y el trabajador, cada uno con su clave, desde `inmorural_comun.almacen`. Por qué Garage y no otro: [design.md de C-11a](../openspec/changes/C-11a-private-photos-storage/design.md).

| Parte | Qué hace |
|---|---|
| `preparacion` | Crea el secreto entre nodos y el token de administración (volumen `claves_almacen`), y una clave para la API y otra para el trabajador (`claves_almacen_api`, `claves_almacen_trabajador`) |
| `almacen` | Guarda los objetos en el volumen `archivos` |
| `almacen-preparacion` | Asigna el nodo, crea la cubeta `inmorural-fotos` e importa las dos claves, con lectura y escritura y sin administración. Se puede repetir |

Cada objeto va en `<agencia>/<archivo>/<revisión de origen>/original` o `.../copia`. La API guarda el original y la base registra solo la clave. El trabajador deja la copia sin metadatos, y **la API sirve solo la copia**: el original no tiene ruta.

- **Límite:** 10 MiB por foto, JPEG o PNG reales. La entrada admite hasta 11 MB solo en la carga de fotos, la de la API y la de la pantalla del panel (`/panel/<inmobiliaria>/fotos`, C-11b); el resto sigue en 1 MB.
- **Fotos publicadas (C-11b):** la ficha pública no lleva direcciones del almacén. Cada foto se pide a la API (`/api/v1/publico/<inmobiliaria>/ofertas/<ref>/imagenes/<archivo>`, E04_03), que en cada pedido vuelve a comprobar que la ficha siga publicada y disponible y la foto autorizada, y responde la copia con `no-store` y sin redirigir. Revocar, ocultar, retirar, reservar o que venza el permiso de una ubicación exacta cortan también los enlaces que ya circulaban. Las fotos tienen su propio cupo y su propia conexión, así una galería o una página del catálogo no dejan sin lugar a la ficha.
- **Huérfanos:** si la base no confirma una carga, el objeto queda sin registro. Para verlos:

  ```bash
  docker compose -f infra/compose.yml exec -T worker python -m inmorural_worker.recuperacion fotos <agencia>
  ```

  Una carga en curso también aparece hasta que se confirma: antes de borrar, esperá unos minutos y volvé a mirar. No se borran solos.
- **Otro proveedor:** el adaptador usa solo `PutObject`, `GetObject`, `DeleteObject` y `ListObjectsV2`. Para cambiarlo alcanza con `INMORURAL_ALMACEN_URL`, `INMORURAL_ALMACEN_CUBETA`, `INMORURAL_ALMACEN_REGION` y las dos claves en `/run/almacen` (`almacen_clave_id` y `almacen_clave_secreta`).
- **Sin almacén**, la API y el trabajador arrancan igual: leen sus claves en el primer uso. Una carga o una copia sin almacén da 503; la tarea se reintenta.
- **Respaldos:** la base y las fotos se copian cifradas fuera del servidor cuando se carga un destino: [`respaldos/README.md`](respaldos/README.md).

## Registros y trazas

Cada pedido tiene un identificador que crea la entrada. Es el `trace_id` que ve el usuario cuando algo falla, y con él se encuentra todo lo que pasó:

```powershell
docker compose -f infra/compose.yml run --rm buscar <trace_id>
```

También acepta un `comando`: muestra el pedido y las tareas en segundo plano que dejó.

Para ver las trazas en pantalla, abrí Jaeger en <http://127.0.0.1:16686>. Se cierra con Ctrl+C:

```powershell
docker compose -f infra/compose.yml up visor
```

Las trazas se guardan 7 días y los registros 14. Si Collector, Jaeger o Loki fallan, el sistema sigue atendiendo, y los registros quedan también en `docker compose logs`. Lo que no se pudo enviar durante el corte puede perderse.

### Registrar algo

```python
from inmorural_comun.telemetria import registro, tramo

registro.info("Oferta aprobada", agencia=agencia_id, comando=comando_id)

with tramo("rn08.calcular", **{"rn08.version": version}):
    ...
```

En la web es `registro.info("Oferta aprobada", { "http.route": ruta })`, desde `apps/web/comun/registro.ts`, y solo en el servidor.

- **El mensaje es un texto fijo.** Los datos van como campos. El control de estilo rechaza los mensajes armados con variables.
- **Solo salen los datos permitidos, y con la forma esperada.** El resto se descarta sin aviso. Nunca van nombres, teléfonos, correos, coordenadas, direcciones pedidas ni textos de error.
- Las consultas hechas con `Grupo.transaccion` ya se miden solas.

### Permitir un dato nuevo

Tiene que servir para operar y no identificar a una persona. Se agrega, en el mismo cambio, en:

1. `PERMITIDOS` de `packages/comun/inmorural_comun/telemetria.py`, con el patrón que tiene que cumplir;
2. las dos listas de `infra/telemetria/collector.yaml`;
3. `apps/web/comun/permitidos.ts`, si lo usa la web.

Un servicio nuevo también se suma en `filter/conocidos` del Collector; si no, no se guarda nada suyo.

### Tableros y alertas

El Collector calcula métricas a partir de los registros y las trazas, sin cambios en la API ni en el trabajador. Prometheus las guarda 30 días y evalúa las alertas.

Para ver los tableros, abrí Grafana en <http://127.0.0.1:13000>. Se cierra con Ctrl+C, igual que Jaeger, que se abre con el mismo comando:

```powershell
docker compose -f infra/compose.yml up visor
```

| Tablero | Qué muestra |
|---|---|
| Entrega | Estado, demora, errores y rutas más lentas |
| Base de datos | Espera por una conexión y duración de las transacciones |
| Tareas | Resultado y duración de las tareas en segundo plano, latido de la cola y lo que habría frenado la revalidación |
| Estado de la telemetría | Si el Collector entrega datos |

Desde un registro, «Ver en Jaeger» abre su traza. Grafana es de solo lectura y no pide contraseña: solo se llega desde este equipo. En un servidor se entra por un túnel SSH. Los tableros se cambian en `infra/telemetria/grafana/tableros/`.

Qué avisa, qué no y qué hacer en cada caso: [infra/alertas/README.md](alertas/README.md). **Los avisos todavía no salen de este equipo.**

### Memoria

| Componente | Límite | Máximo medido |
|---|---|---|
| Collector | 128 MB | 67 MB |
| Jaeger | 384 MB | 153 MB |
| Loki | 384 MB | 109 MB |
| Prometheus | 256 MB | 31 MB |
| Alertmanager | 64 MB | 9 MB |
| Receptor de avisos | 96 MB | 13 MB |
| Grafana, solo si se abre | 512 MB | 320 MB |

Sin Grafana suma unos 380 MB de uso y 1.312 MB de tope. Se midió en un equipo local, con unos 7.000 pedidos en un minuto y los almacenes casi vacíos. Jaeger y Loki conservan el máximo de la medición de C-03. Hay que repetirlo en el servidor, con datos de varios días.

## Controles

Son los mismos que corren en cada pull request. En Windows, desde Git Bash:

```bash
bash infra/controles.sh python
bash infra/controles.sh web
bash infra/controles.sh alertas
bash infra/controles.sh secretos
bash infra/pruebas/integral.sh
```

Sin argumentos corre todo. En GitHub va partida en dos controles a la vez, `integral.sh pruebas` e `integral.sh servicios`, y no corre si el cambio es solo de documentación.

El último levanta un entorno temporal en los puertos 18080 y 18443, prueba caídas, persistencia, filtraciones y reversión, y lo borra. No toca tus datos.

En `pruebas`, se construye el entorno de pytest mientras arrancan los servicios. Las verificaciones de archivos e imágenes y la preparación de las versiones ficticias se solapan con las pruebas de PostGIS. El guion comprueba ambos resultados antes de cargar datos. En `servicios`, las consultas de trazas usan un único contenedor de lectura con un proceso independiente por consulta. Ambos grupos incluyen la limpieza en la duración que imprimen.

La sección de entrega prueba también el recorrido inverso. Desde el equipo consulta la disponibilidad de la API y busca «En venta ahora» en la portada. Exige HTTP 200, al menos dos muestras por ruta, ninguna fallida y que se conserve la misma entrada cuando sea equivalente. Informa la mayor separación entre muestras. El ensayo de fallos de activación puede repetirse sin iniciar servicios con `bash infra/pruebas/prueba-entrega.sh`.

`alertas` dispara cada alerta con una API simulada, en unos 3 minutos y con el mismo cuidado.

Si cambia el contrato, regenerá el cliente con `sh infra/generar-cliente.sh`.

## Claves

El primer arranque crea un certificado y una clave al azar por usuario de la base, y las del almacén de fotos. Cada una vive en su propio volumen de Docker, que solo se monta donde se usa. No pasan por la carpeta del proyecto.

## Ingreso con Clerk

Sin claves de Clerk, el arranque genera unas **de ensayo**: todo levanta y las pruebas corren, pero nadie puede ingresar desde el navegador.

### Cargar las claves

Si sos del equipo, pedile las dos claves de desarrollo al responsable del repositorio, por un canal privado. Nunca se suben a Git.

1. Guardá en `~/.inmorural/credenciales/.env` (antes `~/.inmorural/clerk/.env`, que sigue sirviendo), **fuera del proyecto**, las dos claves de la instancia de desarrollo: `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY` y `CLERK_SECRET_KEY`.
2. Desde Git Bash, en la raíz:

```bash
bash infra/cargar-claves-clerk.sh
docker compose -f infra/compose.yml up --build --wait --force-recreate api web
```

**Imagen del recorrido 3D (opcional).** El mismo archivo puede llevar `ESRI_API_KEY`, una clave de ArcGIS Location Platform con solo los permisos de mapas base. El script la deja en `claves_clerk_web`, la web la lee al arrancar y llega al navegador: restringila por dirección del sitio antes de publicar. No va al repositorio ni a las imágenes. Sin ella, o si Esri falla, se usan los vuelos del IGN sobre Sentinel-2. El relieve son las teselas abiertas de AWS.

El script deriva la dirección de la instancia de la clave publicable, baja una vez su clave pública y deja cada dato en su volumen, sin mostrarlo. Admite otro archivo como argumento. Hay que repetirlo si cambian las claves en Clerk.

| Volumen | Contiene | Quién lo monta |
|---|---|---|
| `claves_clerk_gestion` | Clave secreta | API, solo en `auth/cuentas.py` |
| `claves_clerk_web` | Clave publicable y secreta, y la de Esri si está | Web |
| `claves_clerk_api` | Emisor y clave pública | API y `datos` |
| `claves_clerk_ensayo` | Clave privada de ensayo; se borra al cargar las reales | Solo la preparación |

La API valida cada sesión con la clave pública, sin llamar a Clerk. Solo lo llama para dar de alta a una persona o cambiar una contraseña. Con las claves de ensayo usa un reemplazo en memoria y lo avisa al arrancar. Un servidor con datos reales tiene que tener cargadas las claves reales.

| Variable | Por defecto | Para qué |
|---|---|---|
| `INMORURAL_CLERK_ORIGENES` | la dirección del sitio | Desde qué sitios puede venir una sesión, separados por comas |
| `INMORURAL_EXIGIR_SEGUNDO_FACTOR` | `no` | `si` exige segundo factor para actuar como encargado. Está apagado por decisión y se activa antes de cargar datos de personas reales |

### Configuración de la instancia

En el panel de Clerk, para desarrollo y para producción:

- Ingreso con correo y contraseña. **Google y los demás ingresos externos, apagados.**
- Contraseña de 15 caracteres como mínimo, con rechazo de las filtradas.
- **Edición del correo restringida** para las personas («Restrict changes»). Sin eso, quien conoció una contraseña temporal podría dejar su propio correo en la cuenta de otro.

### Cuenta de administración

Se crea sola: al cargar las claves queda el usuario en Clerk y cada arranque lo registra como administrador. El correo es `admin+clerk_test@example.com`, de prueba: Clerk no envía nada y el código es siempre `424242`. Para usar uno real, agregá al archivo de claves `INMORURAL_ADMIN_CORREO=...` y volvé a cargarlas.

No tiene contraseña de fábrica: la primera vez se elige desde «Olvidé mi contraseña».

### Vincular un usuario

Un usuario de Clerk no ve nada hasta que se lo vincula. Con los [datos sintéticos](#datos-sintéticos) cargados, copiá su identificador (`user_...`) del panel de Clerk:

```bash
docker compose -f infra/compose.yml run --rm --build datos python -m datos_sinteticos.vincular user_XXXX encargado-norte
```

Personas inventadas: `encargado-norte`, `vendedor-norte`, `colaborador-norte`, `encargado-sur` y `persona-compartida`, que está en las dos agencias. Volver a vincular el mismo usuario lo mueve. Para las cuentas de prueba usá correos con `+clerk_test`, que no envían nada.

## Permisos en la API

Toda operación de una agencia usa el mismo control, con su `operation_id` y `{agenciaId}` en la ruta:

```python
from inmorural_api.auth.dependencias import Acceso, exigir


@router.get("/agencias/{agenciaId}/ofertas", operation_id="E02_05")
def listar(acceso: Annotated[Acceso, Depends(exigir("E02_05"))], lectura: Lectura) -> ...:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        ...
```

| Caso | Respuesta |
|---|---|
| Sin sesión, vencida, de otra firma, emisor u origen | 401 |
| Sin vínculo activo en esa agencia, o no existe | 404 |
| Perfil insuficiente o agencia suspendida | 403 |

La matriz está en `auth/matriz.py` y una prueba la compara con `permisos.csv`. **Dos límites no los aplica este control y le tocan a cada operación:** si `acceso.condicional` es verdadero, el perfil solo puede hacer parte (el vendedor o el colaborador proponen y el encargado confirma).

## Cambiar de versión y volver atrás

Las imágenes se etiquetan con `INMORURAL_VERSION`; conviene usar el SHA del commit. Desde Git Bash:

```bash
bash infra/entregar.sh <version>
```

El guion se aplica a Compose local. Hacé una entrega por vez. Usá migraciones compatibles con ambas versiones y conservá las imágenes de la anterior. Las migraciones y la preparación del almacén preceden a las pruebas de la API, del trabajador sin tareas y de la web. Si falla la preparación o una candidata, la aplicación en uso conserva el tráfico.

Cuando coinciden la imagen efectiva de la entrada y su configuración de Compose, NGINX conserva los puertos. La [recarga](entrada/relevo.sh) comprueba los destinos por HTTP y cambia solo las direcciones de API y web. Espera que terminen los procesos anteriores antes de reemplazar sus contenedores. La web temporal consulta su propia API. Al quedar listos los servicios definitivos se restauran las rutas iniciales y se retiran las candidatas. La etiqueta visible de la entrada puede seguir siendo la anterior. Si cambia su imagen, configuración o no se puede acreditar la equivalencia, se reemplaza también la entrada y hay que prever una interrupción.

**Para volver atrás, usá el mismo comando con la versión anterior.** Los datos se conservan y el esquema no retrocede. Si falla la activación, el guion intenta recuperar los servicios anteriores. Si falla también esa recuperación o la normalización de destinos, deja las candidatas en marcha, avisa y termina con error. Evitá reiniciar la entrada o eliminar las candidatas mientras atiendan pedidos. Revisá las identidades de los contenedores, las rutas en `/tmp/rutas.inc` y la salud de los servicios definitivos. Con ambos destinos normales comprobados, se puede repetir la restauración desde la raíz con los identificadores del aviso.

```bash
docker exec -i "$entrada" sh -s -- volver "$prefijo-api" "$prefijo-web" < infra/entrada/relevo.sh
```

Confirmá que ya no queda `/tmp/relevo`, que las rutas vuelven a `api:8000` y `web:3000` y que responden la portada y la API antes de retirar las tres candidatas de ese prefijo. La recarga usa almacenamiento temporal del contenedor. Si este se reinicia durante el relevo, vuelve a los destinos habituales.

El resultado queda en `infra/entregas.log`, que no se versiona. Al final se comprueba el inicio de respaldos y se reinician telemetría y alertas. Si eso falla, se avisa y la versión queda en marcha.

La vuelta a una versión de C-01 es distinta, porque su entorno no tiene estos usuarios: usá también el `infra/compose.yml` de esa versión.
