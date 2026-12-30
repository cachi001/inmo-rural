# EasyPanel · un servicio por aplicación

| | |
|---|---|
| Qué se hizo | El proyecto se puede cargar en EasyPanel sin Compose: siete servicios ([guía](../../infra/easypanel.md)) |
| Rama | `easypanel-servicios-separados`, desde `develop` |
| Quién | `m1` |
| Qué sigue | Cargarlo en un EasyPanel real; después, respaldos, paneles y alertas |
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
| EasyPanel real | **No probado** |

## Tiempo y consumo

2026-12-30, desde 22:11:54 UTC.

| Modelo | Respuestas | Entrada | Salida | Caché leída | Caché escrita |
|---|---|---|---|---|---|
| claude-sonnet-5-6 | 24 | 48 | 30634 | 6149716 | 58629 |
| claude-haiku-5-5 | 3 | 6 | 2617 | 29540 | 27039 |

Hasta 22:31:55 UTC.
