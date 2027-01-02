# Subir a EasyPanel (Hostinger)

> **Revisión del 02/01/2027.** **Referencia histórica y procedimiento pendiente de verificación.** Esta edición no accedió a EasyPanel. No se conoce el commit de cada imagen activa. No trasladar automáticamente la configuración de Compose. [Inventario por confirmar y criterios de salida](../docs/actualizacion/soporte.md).

EasyPanel no usa [compose.yml](compose.yml): cada aplicación se crea como un **servicio App**, así muestra su estado y sus errores por separado. El compose sigue para la PC y las pruebas.

> Cargado el 2026-12-30 en un EasyPanel 2.42.0: portada, pantalla de ingreso y `/salud/listo` responden. **Falta probar el ingreso con una cuenta y la carga de fotos.**

## Qué queda afuera de esta primera subida

| Falta | Consecuencia |
|---|---|
| Respaldos | Si se pierde el disco, se pierde todo. **No cargar datos reales hasta resolverlo** |
| Paneles y alertas | Solo quedan los registros de cada servicio |
| Entrega segura (`entregar.sh`) | Una versión defectuosa reemplaza a la anterior sin probarse antes |
| Conciliación después de restaurar | Depende de los respaldos |

## Antes de empezar

1. Un proyecto en EasyPanel. En este documento se llama `proyectos` y cada aplicación `inmorural-<servicio>`; entre sí se ven como `proyectos_inmorural-<servicio>`. Con otros nombres, cambiá esos valores.
2. Un dominio apuntando al servidor, o el automático de EasyPanel.
3. De Clerk: clave publicable, clave secreta, dirección de la instancia (*Frontend API URL*), clave pública (*JWKS public key*, en formato PEM) y el identificador del usuario que va a administrar.
4. Las claves nuevas, una distinta por cada archivo. En la terminal del servidor:

```bash
openssl rand -hex 32                      # claves de la base, rpc_secret, admin_token, claves secretas del almacén
printf 'GK%s\n' "$(openssl rand -hex 12)" # identificadores del almacén
```

Las claves se cargan en EasyPanel como montajes de tipo **File** (Storage). Nunca van al repositorio ni a un Dockerfile.

## Cómo se crea cada servicio

Origen: el repositorio. *Build Path*: `/`. Construcción: **Dockerfile**, con la ruta de la tabla. Las variables van en *Environment*; EasyPanel las pasa también al construir, y así `ETAPA` elige qué sale del Dockerfile de Python.

| Orden | Servicio | Dockerfile | Volumen | Dominio |
|---|---|---|---|---|
| 1 | `base` | `infra/respaldos/base.Dockerfile` | `/var/lib/postgresql` | No |
| 2 | `almacen` | Imagen, no Dockerfile (abajo) | `/var/lib/garage` | No |
| 3 | `preparacion` | `infra/imagenes/python.Dockerfile` | | No |
| 4 | `api` | `infra/imagenes/python.Dockerfile` | | No |
| 5 | `worker` | `infra/imagenes/python.Dockerfile` | | No |
| 6 | `web` | `infra/imagenes/web.Dockerfile` | | No |
| 7 | `entrada` | `infra/imagenes/entrada.Dockerfile` | | **Sí** |

Si EasyPanel le pone un dominio automático a alguno que dice «No», quitalo. Las aplicaciones de la tabla se crean con el prefijo `inmorural-`.

### 1. base

Variables:

```
POSTGRES_USER=inmorural
POSTGRES_DB=inmorural
POSTGRES_PASSWORD_FILE=/run/secrets/base_clave
POSTGRES_INITDB_ARGS=--auth-host=scram-sha-256
```

Comando: `docker-entrypoint.sh postgres -c max_connections=40 -c log_min_messages=log`. Sin `docker-entrypoint.sh`, PostgreSQL intenta arrancar como `root` y no levanta.

| Archivo | Contenido |
|---|---|
| `/run/secrets/base_clave` | clave **A** |

### 2. almacen

Imagen: `dxflrs/garage:v2.6.0@sha256:4b5a318fc9fe2fbec5d3af590eeafe05d83492e6411266fa0b9e215c20264013`

```
GARAGE_ALLOW_WORLD_READABLE_SECRETS=true
```

| Archivo | Contenido |
|---|---|
| `/etc/garage.toml` | el de [almacen/garage.toml](almacen/garage.toml) |
| `/run/almacen/rpc_secret` | clave **R** |
| `/run/almacen/admin_token` | clave **T** |

### 3. preparacion

Deja la base y el almacén listos, y termina. En *Deploy*, reinicio **On failure**: si la base todavía no está, reintenta. Volvé a desplegarlo en cada versión, **antes** de `api` y `worker`.

```
ETAPA=preparacion
INMORURAL_BASE_SERVIDOR=proyectos_inmorural-base
ALMACEN_ADMINISTRACION=http://proyectos_inmorural-almacen:3903
```

| Archivo | Contenido |
|---|---|
| `/run/secrets/base_clave` | clave **A**, la de `base` |
| `/run/claves/migraciones/base_clave` | clave **M** |
| `/run/claves/api/base_clave` | clave **P** |
| `/run/claves/trabajador/base_clave` | clave **W** |
| `/run/claves/plataforma/base_clave` | clave **F** |
| `/run/claves/api/almacen_clave_id` | identificador **I1** |
| `/run/claves/api/almacen_clave_secreta` | clave **S1** |
| `/run/claves/trabajador/almacen_clave_id` | identificador **I2** |
| `/run/claves/trabajador/almacen_clave_secreta` | clave **S2** |
| `/run/almacen/admin_token` | clave **T** |
| `/run/clerk/clerk_emisor` | dirección de la instancia de Clerk |
| `/run/clerk/clerk_administrador` | identificador del usuario que administra |

### 4. api

Memoria: 1 GB.

```
INMORURAL_BASE_USUARIO=inmorural_api
INMORURAL_BASE_SERVIDOR=proyectos_inmorural-base
INMORURAL_ALMACEN_URL=http://proyectos_inmorural-almacen:3900
INMORURAL_ALMACEN_CUBETA=inmorural-fotos
INMORURAL_CLERK_ORIGENES=https://<tu-dominio>
INMORURAL_SITIO=https://<tu-dominio>
```

| Archivo | Contenido |
|---|---|
| `/run/secrets/base_clave` | clave **P** |
| `/run/claves/plataforma/base_clave` | clave **F** |
| `/run/almacen/almacen_clave_id` | **I1** |
| `/run/almacen/almacen_clave_secreta` | **S1** |
| `/run/clerk/clerk_emisor` | dirección de la instancia |
| `/run/clerk/clerk_clave_publica` | clave pública PEM |
| `/run/clerk-gestion/clerk_clave_secreta` | clave secreta de Clerk |

### 5. worker

Memoria: 1 GB.

```
ETAPA=worker
INMORURAL_BASE_USUARIO=inmorural_trabajador
INMORURAL_BASE_SERVIDOR=proyectos_inmorural-base
INMORURAL_ALMACEN_URL=http://proyectos_inmorural-almacen:3900
INMORURAL_ALMACEN_CUBETA=inmorural-fotos
```

| Archivo | Contenido |
|---|---|
| `/run/secrets/base_clave` | clave **W** |
| `/run/almacen/almacen_clave_id` | **I2** |
| `/run/almacen/almacen_clave_secreta` | **S2** |

### 6. web

```
INMORURAL_API_URL=http://proyectos_inmorural-api:8000
```

| Archivo | Contenido |
|---|---|
| `/run/secrets/clerk_clave_publicable` | clave publicable de Clerk |
| `/run/secrets/clerk_clave_secreta` | clave secreta de Clerk |

### 7. entrada

El único con dominio: **HTTPS** hacia afuera, y adentro **HTTP** al puerto **8080**.

```
INMORURAL_MODO=proxy
INMORURAL_NOMBRE=<tu-dominio>
INMORURAL_API_DESTINO=proyectos_inmorural-api:8000
INMORURAL_WEB_DESTINO=proyectos_inmorural-web:3000
INMORURAL_PROXY_CONFIABLE=10.0.0.0/8
```

`INMORURAL_PROXY_CONFIABLE` es la red desde la que llega el proxy de EasyPanel. Si no es esa, todos los visitantes comparten el mismo cupo de pedidos: comprobalo en la consola de `entrada` con `getent hosts easypanel-traefik` (el 2026-12-30 era `10.11.0.2`, dentro del rango).

## En Clerk

Apagá el *Test mode* de la instancia (*Settings*): encendido, cualquier correo con `+clerk_test` se verifica con un código fijo y público.

## Comprobar

- `https://<tu-dominio>/salud/listo` responde 200.
- La portada carga y se puede ingresar con el usuario que administra.
- Subir una foto de prueba (inventada) y verla.
- En EasyPanel, los siete servicios en verde, salvo `preparacion`, que termina.
