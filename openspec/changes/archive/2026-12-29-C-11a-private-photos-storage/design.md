# Diseño

## Context

C-05 dejó la cola con el tipo `preparar_copia` ya admitido por la base y `encolar` en la API, pero sin ninguna tarea registrada. C-06 dejó oferta y revisión con su estado. La matriz de permisos ya da E07_01 a E07_04 al encargado, al vendedor y al colaborador, y E07_05 solo al encargado. No había almacén de objetos ni tabla `archivo`. D02 (proveedor de fotos) sigue pendiente: este diseño fija el almacén local y deja el adaptador listo para cambiarlo.

## Goals / Non-Goals

**Goals:** E07_01 a E07_05, la tarea `preparar_copia`, la detección de huérfanos, el almacén local compatible con S3 y su medición.
**Non-Goals:** pantalla, orden y portada, `foto_revision`, RN14, vista previa, ficha, catálogo, E04_03 (todo en C-11b), y la limpieza automática de huérfanos.

## Decisions

### 1. Almacén local: Garage (K02)

Se eligió [Garage](https://garagehq.deuxfleurs.fr/) v2.6.0, de Deuxfleurs, con licencia AGPL-3.0.

- **Privado por diseño.** No sirve nada sin firma: sin sitio web configurado, la lectura y el listado anónimos dan 403. La administración y la comunicación entre nodos piden su propio secreto.
- **Claves desde archivos.** El secreto entre nodos y el token de administración se leen de archivos (`rpc_secret_file`, `admin_token_file`), y las claves de la API y del trabajador se importan (`ImportKey`) desde las que genera `preparar-claves`. Nada pasa por variables de entorno, la configuración ni el repositorio.
- **Un solo puerto de datos y una imagen mínima.** Corre sin root, con la raíz de solo lectura y sin capacidades, igual que los demás servicios.
- **Activo.** La versión 2.6.0 salió en noviembre de 2026.

Descartados:

- **MinIO** (AGPL-3.0): la edición comunitaria dejó de publicar imágenes y binarios en 2025 y quedó sin mantenimiento.
- **SeaweedFS** (Apache-2.0): tiene la licencia más cómoda, pero su modo de un solo proceso (`weed mini`) abre además el maestro, los volúmenes, el *filer* y una consola. Esos puertos no piden firma salvo que se configuren JWT aparte, así que el original se podría leer por el *filer* sin pasar por S3. La dirección de escucha es una sola para todos: no se pueden dejar internos sin dejar interno también S3.

**Licencia.** Garage se usa sin modificar, como un servicio aparte que se habla por S3. La AGPL obliga a publicar el código si se modifica Garage y se lo ofrece por red. No alcanza al código de InmoRural, que solo lo usa como cliente. Si D02 elige un proveedor administrado, alcanza con cambiar `INMORURAL_ALMACEN_URL`, la cubeta y las claves: el adaptador usa solo `PutObject`, `GetObject`, `DeleteObject` y `ListObjectsV2`.

Cada servicio tiene su propia clave, con lectura y escritura sobre la cubeta `inmorural-fotos` y sin permiso para administrarla. Garage no limita por prefijo, así que la API y el trabajador ven la cubeta entera: la separación por agencia está en las claves de los objetos y en la base, no en el almacén.

### 2. Claves de los objetos

- Original: `<agencia>/<archivo>/<revisión de origen>/original`
- Copia: `<agencia>/<archivo>/<revisión de origen>/copia`

La copia depende solo de la agencia, el archivo y su revisión de origen. Si dos intentos llegan a escribirla, escriben lo mismo en el mismo lugar y queda una sola (C09, PR38). La tarea no recibe la clave del original: la busca listando `<agencia>/<archivo>/`, que trae a lo sumo dos objetos. El prefijo de agencia permite que `huerfanos` liste solo lo de una agencia.

### 3. Recibir (E07_01)

1. Con el permiso ya comprobado, se lee el cuerpo sin pasar de 10 MiB (413) y solo si el `Content-Type` es `image/jpeg` o `image/png` (415).
2. Pillow decodifica el contenido entero. El tipo que se guarda es el real: un GIF que dice ser JPEG, un archivo cortado o un BMP dan 415. Más de 50 millones de píxeles da 413, para frenar archivos chicos que se descomprimen en gigabytes.
3. La firma de la intención lleva la agencia, la revisión de origen y la huella SHA-256 del contenido. La misma clave con otra revisión o con otro contenido da 409 (N02).
4. En la transacción de `ejecutar`: se reserva el comando, se verifica que la revisión sea un borrador de una oferta no cerrada (404 si no es de la agencia, 422 si no es editable), se guarda el original y recién después se insertan el archivo y la tarea. Así un registro nunca apunta a un objeto que no llegó.
5. Si la base no confirma (por ejemplo, falla la tarea), la respuesta es 503 y no queda nada registrado (C10). El objeto queda huérfano y lo nombra `huerfanos`. Repetir con la misma clave registra un archivo nuevo, con otra clave de objeto, y no borra el resto.

La transacción queda abierta mientras se sube el objeto. El comando reservado frena a otro pedido con la misma clave hasta que este termina, así dos reintentos simultáneos no se pisan.

### 4. La copia (`preparar_copia`)

`preparar` corre sin transacción: lista, lee el original, lo vuelve a codificar desde los píxeles con Pillow y guarda la copia.

- Aplica antes la orientación EXIF, para que la foto no quede girada.
- No conserva EXIF, XMP, comentarios, perfiles de color ni bloques de texto.
- Un JPEG sale con calidad 88. Un PNG conserva la transparencia.

`confirmar` toma la fila del archivo (`FOR UPDATE`) y comprueba que siga `pendiente`, con el mismo original y la misma revisión de origen. Antes, la cola ya comprobó que el intento sea el vigente y que la agencia esté activa. Con todo eso, pasa el archivo a `listo` con la clave de la copia y suma 1 a la versión. Si el contenido no se pudo decodificar, lo deja `fallido`.

Si el archivo cambió (lo revocaron mientras tanto), no confirma y borra la copia que acaba de escribir. Si no puede borrarla, la deja como huérfana y lo registra. Nunca borra una copia que otro intento ya dejó registrada.

### 5. Autorizar y revocar (E07_05)

Solo el encargado. Toma la fila con `FOR UPDATE`, compara `X-Version-Esperada` y la transición:

- Autorizar es solo desde `listo` y guarda la evidencia en `derecho`.
- Revocar es desde `pendiente`, `listo` o `autorizado`.

Una versión vieja o una transición no admitida dan 409 con la versión vigente. Evidencia vacía o de blancos: 400.

Revocar gana siempre. La API y el trabajador toman la misma fila, así que quedan en orden. Si revoca primero la API, el trabajador ya no la encuentra `pendiente` y no confirma (C08). Si confirma primero el trabajador, la revocación ve la versión nueva y da 409, y con esa versión se revoca. Un disparador vuelve terminal `revocado` también en la base: ni la API ni un intento tardío lo cambian.

### 6. Lo que se sirve

- E07_02 lista `pendiente`, `listo`, `autorizado` y `fallido` por antigüedad, con cursor. El revocado sale de la lista, pero E07_03 lo sigue mostrando.
- Ninguna respuesta lleva claves de almacenamiento ni la evidencia.
- E07_04 sirve solo la copia de un archivo `listo` o `autorizado`, con el tipo real y `no-store`. Pendiente, fallido o revocado dan 404. El original no tiene ruta.
- `listo` no habilita la difusión: eso llega con C-11b, que tiene que exigir `autorizado`.

### 7. Límite de 10 MiB (K03)

La API admite hasta 10 MiB por foto (`LIMITE_DE_BYTES`) y el contrato lo responde con 413. La entrada admite hasta 11 MB solo en `POST /api/v1/agencias/<id>/archivos`, para que el 413 de una foto apenas excedida sea el de la API. Lo que pasa de 11 MB lo corta NGINX con el mismo 413 del contrato. El resto de la API sigue con 1 MB.

Con 10 MiB entra una foto de celular de 12 MP en JPEG (de 3 a 6 MB) y una de 24 a 48 MP bien comprimida. Un PNG grande puede no entrar: se sugiere exportar en JPEG.

### 8. Tiempo medido (K03)

Medición del 2026-12-29 en un equipo local (AMD Ryzen 7 7730U, 16 hilos), contra Garage en Compose. Las fotos son inventadas, con ruido para que compriman como una foto real. El tiempo de la copia es la mediana de 5 corridas de `preparar` completo: listar, leer, decodificar, depurar, codificar y guardar.

| Foto | Tamaño | Verificar en la API | Copia en el trabajador |
|---|---|---|---|
| JPEG 12 MP (4000 × 3000) | 5,5 MiB | 56 ms | 171 ms (164 a 193) |
| JPEG 24 MP (6000 × 4000) | 8,0 MiB | 100 ms | 325 ms (316 a 346) |
| PNG 3 MP (2048 × 1536) | 3,7 MiB | 50 ms | 799 ms (790 a 804) |

Una foto típica queda lista en menos de medio segundo de trabajo. Con el trabajador consultando la cola cada 5 s, la espera dominante es esa consulta. El PNG tarda más porque su compresión es lenta.

En marcha, el trabajador registra `Copia preparada` con `duracion_ms`, un dato nuevo permitido en la telemetría, y la traza de la tarea lleva su duración. Hay que repetir la medición en el servidor del piloto.

## Risks / Trade-offs

- **Memoria del trabajador.** Decodificar una foto de 48 MP ocupa cerca de 150 MB y la copia duplica los píxeles. El trabajador no tiene límite de memoria en Compose. Hay que medirlo en el servidor antes de subir el máximo de píxeles o de procesar en paralelo.
- **Huérfanos.** Se detectan pero no se borran solos. Una carga en curso también aparece hasta que se confirma: antes de borrar hay que dejar pasar un tiempo y volver a mirar. La pantalla para resolverlos llega con C-20.
- **Original y copia de un revocado.** Quedan en el almacén, aislados: ninguna ruta los sirve. Falta decidir cuánto se conservan (D02 o una regla de retención).
- **Perfil de color.** La copia no conserva el perfil ICC. Una foto con un perfil amplio puede verse con otros colores. Se puede convertir a sRGB más adelante.
- **Evidencia de la revocación.** El modelo guarda la evidencia de la autorización (`derecho`), no la de la revocación. Se exige, pero solo queda la actividad `foto_revocada`.
- **Una sola réplica.** Garage corre con un nodo y sin replicación. Los respaldos del volumen `archivos` entran con C-21.

## UI Mockups

Decision: no (no UI), 2026-12-29. La ficha no toca `apps/web`; la pantalla de fotos es de C-11b.
