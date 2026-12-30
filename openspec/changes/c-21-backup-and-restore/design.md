# Diseño

## Decisiones

| # | Decisión | Motivo | Descartado |
|---|---|---|---|
| 1 | pgBackRest para la base, instalado desde PGDG sobre la imagen actual de PostGIS | Cifrado, S3, retención y volver a un momento exacto ya resueltos | WAL-G y scripts propios |
| 2 | rclone con su cifrado para las fotos, solo `copy` | Las claves de los objetos no se reutilizan (`agencia/archivo/revisión`), así que copiar sin borrar conserva las versiones | Código propio de cifrado; `sync`, que propaga borrados |
| 3 | Un servicio `respaldo` programa las copias; comparte el volumen de datos (solo lectura) y el socket con la base | La base archiva sola; las copias completas no corren dentro de ella | cron en el servidor, fuera del repositorio |
| 4 | Destino por configuración (URL, cubeta, región, claves). Vacío = respaldos apagados, con aviso | El proveedor está sin elegir | Fijar R2 |
| 5 | En el ensayo, el externo es un segundo Garage detrás de NGINX con TLS | pgBackRest solo habla S3 por HTTPS | Desactivar TLS |
| 6 | `archive_timeout` de 5 minutos | Deja margen para subir dentro de los 15 | 15 minutos, sin margen |
| 7 | Completa semanal, diferencial diaria, se conservan 4 completas; fotos cada 5 minutos y sin vencimiento | Unas 4 semanas de retorno. El borrado de fotos depende de S13 | Vencimiento de fotos |
| 8 | Después de cada copia de fotos se anota en el destino una marca; la base se restaura hasta esa marca | Así cada foto que la base nombra ya está copiada | Restaurar todo el WAL, que puede nombrar fotos todavía sin copiar (queda como opción `ultimo`) |
| 9 | El servicio informa el atraso al Collector por una tubería propia que solo deja pasar `inmorural.respaldo.*` | Reusa las alertas de C-22a | Un exportador aparte |
| 10 | La imagen de la base tiene etiqueta fija | Entregar una versión no reinicia la base | Seguir `INMORURAL_VERSION` |

## Claves

La preparación crea la clave de cifrado de cada copia en un volumen propio, montado solo en `base` y `respaldo`. Las claves del destino se cargan con un comando, como las de Clerk. **El responsable guarda una copia de las claves de cifrado fuera del servidor**; la restauración la pide como entrada y el ensayo la usa así.

## Restauración aislada

Proyecto de Compose aparte, volúmenes vacíos, sin puertos publicados y sin trabajador (para no repetir efectos). Restaura, crea usuarios con claves nuevas, levanta la API en la red interna y comprueba: migración esperada, cantidades, seguridad por fila activada y forzada con dos agencias, y cada foto referenciada presente y con el tamaño anotado.

Antes de reabrir hay que conciliar bajas posteriores al momento restaurado: queda para C-23 y el procedimiento lo dice.

## Riesgos

- Si el destino no responde, el WAL se acumula en el disco. Se avisa a los 10 minutos; no se descarta WAL solo, porque rompería la restauración.
- La base gana salida a Internet hacia el destino. No publica puertos.
- Comprobar en la primera tarea que el pgBackRest de PGDG sirve con PostgreSQL 18; si no, se vuelve a consultar.
