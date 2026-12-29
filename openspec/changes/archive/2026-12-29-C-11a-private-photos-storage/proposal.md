# Fotos privadas: guardar y procesar una vez (C-11a)

## Why

Una oferta todavía no puede tener fotos. Antes de mostrarlas (C-11b) hace falta recibirlas sin exponerlas: el original puede llevar el autor, el equipo o el lugar donde se tomó, y la inmobiliaria necesita el permiso del propietario para difundirlas. C-11a guarda cada foto en un almacén privado, prepara en segundo plano una sola copia sin metadatos y deja que el encargado la autorice o la revoque. Es la primera tarea real de la cola (C-05) y frena a C-11b y C-20.

## What Changes

- Base: migración `0012` con la tabla `archivo` (`Definitiva/05-Datos.md`), con seguridad por fila activada y forzada, su política, permisos por columna para la API y el trabajador, y un disparador que vuelve terminal el estado `revocado`.
- API: módulo `inmorural_api/fotos/` con E07_01 a E07_05 según `Definitiva/anexos/openapi.json`. La carga exige `X-Revision-Id` de un borrador editable, verifica el tipo real del contenido y registra comando, archivo y tarea en una sola transacción.
- Trabajador: `inmorural_worker/fotos/` con la tarea `preparar_copia`, registrada en `TAREAS`, y `huerfanos` para nombrar los objetos sin registro.
- Código común: adaptador S3 (`inmorural_comun/almacen.py`) y reconocimiento y depuración de imágenes (`inmorural_comun/imagenes.py`), con Pillow y boto3.
- Infraestructura: servicio `almacen` (Garage) y su preparación en `infra/compose.yml`, claves en volúmenes propios, límite de 11 MB en la entrada solo para la carga, y chequeos del almacén en `infra/pruebas/integral.sh`.

Fuera (C-11b): pantalla web, orden y portada, RN14 (30 fotos), `foto_revision`, vista previa, ficha, catálogo y E04_03.

## Criterios de aceptación

Pruebas: `apps/api/pruebas/db/test_fotos.py` (commit `819f5bf`), con PostgreSQL real, dos agencias y un doble en memoria del almacén.

| ID | Criterio |
|---|---|
| C01 | E07_01 con X-Revision-Id sobre un borrador editable da 201, y el comando, el archivo y la tarea se guardan en una sola transacción. |
| C02 | Repetir la clave y el contenido no duplica. |
| C03 | E07_02 lista los disponibles y los pendientes. E07_03 no muestra las claves. |
| C04 | El trabajador genera una sola copia depurada y deja el archivo listo. Se mide la duración. |
| C05 | E07_04 sirve sólo la copia depurada, dentro de la agencia, y nunca el original. |
| C06 | R autoriza desde listo con evidencia. |
| C07 | Revocar desde pendiente, listo o autorizado deja el archivo revocado, en estado terminal, y sube la versión. |
| C08 | Revocar durante el proceso impide que el intento confirme. |
| C09 | Un intento vencido no confirma, y al retomar queda una sola copia (PR38). |
| C10 | Una carga cortada no deja registros, y los huérfanos se detectan. |

## Criterios negativos

| ID | Lo que no tiene que pasar |
|---|---|
| N01 | Sin cabecera, 400 sin efectos. |
| N02 | La misma clave con otra revisión da 409. |
| N03 | Otra agencia recibe un rechazo sin efectos. |
| N04 | Lo que no es JPEG ni PNG, aunque esté disfrazado, da 415. Lo que se pasa del límite da 413. |
| N05 | Sólo R autoriza o revoca. Los demás reciben 403. |
| N06 | Una evidencia vacía o de blancos da 400. |
| N07 | Un archivo revocado nunca vuelve a autorizado. |
| N08 | Listo no habilita la difusión, y el original no sale por ninguna ruta. |

## Cierres de la base

| ID | Qué entra |
|---|---|
| K01 | La sección del almacén en `infra/README.md`. |
| K02 | El almacén local elegido y su porqué en `design.md`. |
| K03 | El tiempo medido del procesamiento. |

## Capabilities

### New Capabilities
- `fotos-privadas`: recibir, consultar, ver la copia depurada, autorizar y revocar una foto, y preparar su copia una sola vez.

### Modified Capabilities
- Ninguna. La cola (`cola-de-trabajos`) no cambia: suma su primer tipo, `preparar_copia`.

## Impact

- **Zona:** `apps/api/inmorural_api/fotos/`, `apps/worker/inmorural_worker/fotos/`, `infra/`.
- **Fuera de la zona:** la migración en `apps/api/inmorural_api/db/`, el adaptador y las imágenes en `packages/comun/`, el registro de `TAREAS`, el almacén en `principal.py`, el dato `duracion_ms` en la telemetría y las pruebas que fijaban la migración anterior (detalle en `knowledge-base/entrega/C-11a.md`).
- **Dependencias nuevas:** `pillow==13.0.0` (MIT-CMU) y `boto3==1.45.9` (Apache-2.0), en un commit propio.
- **Gobierno:** CRITICO. Nivel Rein L: datos privados en un almacén nuevo y la primera tarea real en segundo plano.
