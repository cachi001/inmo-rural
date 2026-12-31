# EasyPanel · un servicio por aplicación

| | |
|---|---|
| Qué se hizo | El proyecto se puede cargar en EasyPanel sin Compose: siete servicios ([guía](../../infra/easypanel.md)) |
| Rama | `easypanel-servicios-separados`, desde `develop`; luego `easypanel-guia-y-entrada` |
| Quién | `m1` |
| Qué sigue | Probar el ingreso y la carga de fotos; después, respaldos, paneles y alertas |
| Qué queda abierto | No cargar datos reales hasta tener respaldos |

## Cambios

- `python.Dockerfile`: `ETAPA` elige API, trabajador o preparación, porque EasyPanel no elige `--target`.
- `preparacion`: hace en un paso lo que en Compose hacen usuarios, migraciones, administrador y preparación del almacén.
- NGINX: modo `proxy` (detrás del de EasyPanel, con la dirección real del visitante) y destinos configurables. El modo `propio` es el de siempre.
- Almacén: botocore rechaza nombres con `_`, que EasyPanel usa; se corrigió en el adaptador, con su prueba.

## Verificación (2026-12-30, una PC, datos inventados)

| Qué | Resultado |
|---|---|
| Controles de Python | 432 pasan |
| Siete contenedores sueltos, con nombres `proy_*` | Arrancan sanos; portada y salud 200; fotos guardadas y leídas desde API y trabajador; cupos separados por visitante |
| `integral.sh` completo | 919 pruebas pasan; falló un paso de registros («el identificador de un error encuentra su registro») |
| `integral.sh servicios`, repetido | Correcto, ese paso incluido. La causa de la primera falla no se determinó |
| EasyPanel real (2.42.0) | Siete aplicaciones cargadas; `/salud/listo`, portada e ingreso responden. Ingreso con cuenta y fotos: **sin probar** |

## Carga en EasyPanel (2026-12-30)

- Comando de `base` con `docker-entrypoint.sh`; sin él no arranca.
- NGINX no arrancaba con el nombre automático largo (`server_names_hash_bucket_size`). En el panel se usa un nombre corto y en el repositorio se amplió el valor; `nginx -t` pasa con el nombre largo.
- Proxy de EasyPanel en `10.11.0.2`, dentro de `10.0.0.0/8`.
- *Test mode* de Clerk apagado.

## Fotos de la portada (2026-12-31 UTC)

Las dos fotos de las maquetas, sin créditos en pantalla por decisión de la persona, solo para pruebas ([detalle](../../apps/web/publico/fotos-portada.md)). Web: 267 pruebas y estilo pasan; portada vista en local.

## Tiempo y consumo

2026-12-30, desde 22:11:54 UTC.

| Modelo | Respuestas | Entrada | Salida | Caché leída | Caché escrita |
|---|---|---|---|---|---|
| claude-sonnet-5-6 | 24 | 48 | 30634 | 6149716 | 58629 |
| claude-haiku-5-5 | 3 | 6 | 2617 | 29540 | 27039 |

Hasta 22:31:55 UTC.

Carga en el panel y correcciones: 2026-12-30, de 22:31:55 a 00:03:01 UTC, con esperas de la persona incluidas.

| Modelo | Respuestas | Entrada | Salida | Caché leída | Caché escrita |
|---|---|---|---|---|---|
| claude-haiku-5-5 | 3 | 6 | 2990 | 21004 | 19265 |
| claude-sonnet-5-6 | 207 | 424 | 100047 | 56229765 | 573805 |
