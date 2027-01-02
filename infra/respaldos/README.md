# Respaldos y restauración

> **Revisión del 02/01/2027.** La restauración de la candidata en GitHub tardó 29 s con datos de ensayo. No acredita una copia externa en el servidor. [Qué falta demostrar en P11 y P17](../../docs/actualizacion/produccion.md).

La base y las fotos se copian cifradas a un almacenamiento S3 fuera del servidor.

| Qué | Cómo | Cada cuánto |
|---|---|---|
| Cambios de la base (WAL) | pgBackRest, desde la propia base | Al llenarse, o a los 5 minutos |
| Copia base | pgBackRest | Completa cada semana y diferencial cada día; se conservan 4 completas |
| Fotos | rclone cifrado, sin borrar nunca | 5 minutos |

Los permisos y la cola viven en la base. Las claves de la aplicación no se copian: un entorno nuevo crea las suyas y las de Clerk se vuelven a cargar.

## Activarlos

Sin destino los servicios atienden igual, **pero no hay respaldos**: el servicio `respaldo` lo repite cada hora en sus registros y no hay alerta.

1. Creá una cubeta privada en el proveedor, con una clave solo para ella.
2. Escribí el destino en un archivo **fuera del proyecto**:

   ```
   URL=https://servidor-del-proveedor
   REGION=auto
   CUBETA=nombre-de-la-cubeta
   CLAVE_ID=...
   CLAVE_SECRETA=...
   ```

3. Cargalo y exportá las claves de cifrado:

```bash
bash infra/respaldos/configurar.sh destino ~/.inmorural/respaldo/destino.env
```

```bash
bash infra/respaldos/configurar.sh claves ~/.inmorural/respaldo/claves.env
```

4. **Guardá `claves.env` fuera del servidor**, junto con una copia del destino. Sin ellas las copias no se pueden leer y no hay forma de recuperarlas.
5. Mirá `docker compose -f infra/compose.yml logs respaldo`: tiene que decir «Copia base completa».

Para cambiar el destino o renovar sus claves, volvé a correr `configurar.sh destino`: reinicia el servicio `respaldo`, que solo lee esos datos al arrancar.

Un destino guarda los respaldos de **una** instalación. Para otra, o para una reinstalada, usá otra cubeta.

## Un entorno que ya estaba en marcha

La primera vez, la base pasa a la imagen con pgBackRest y se reinicia: hay un corte de unos segundos.

```bash
docker compose -f infra/compose.yml up --build --wait
```

Con `infra/entregar.sh`, construí antes esa imagen: `docker compose -f infra/compose.yml build base`.

## Restaurar

En un servidor con Docker y el repositorio, con los dos archivos custodiados:

```bash
bash infra/respaldos/restaurar.sh destino.env claves.env
```

Arma el proyecto `inmorural-restauracion` con la base, el almacén y la API, sin puertos publicados, sin web y sin trabajador, y comprueba la migración, la separación entre agencias y que esté cada foto que la base nombra.

| Tercer argumento | Vuelve a |
|---|---|
| ninguno | El último momento en que las fotos estaban completas (hasta unos 5 minutos antes del final) |
| `"2026-12-30 14:00:00+00"` | Ese momento |
| `ultimo` | Todo lo archivado; puede faltar alguna foto reciente y la comprobación la nombra |

### Antes de reabrir

La copia puede ser anterior a una baja, así que lo restaurado queda con lo público cerrado. Para volver a atender seguí la [recuperación total](../recuperacion/README.md), que empieza por este mismo paso.

## Ensayo

```bash
bash infra/respaldos/ensayo.sh
```

Crea un destino aparte, carga datos, destruye el origen, restaura y mide contra 15 minutos de pérdida y 4 horas de recuperación. Comprueba también que falle sin una foto, con otra clave y con la copia dañada. Tarda unos 15 minutos y no toca tus datos.

Los límites de [D08](../../knowledge-base/09_decisiones_y_supuestos.md#d08-pérdida-y-caída-aceptables) fueron aceptados el 30 de diciembre de 2026. Se admite hasta 15 minutos de pérdida, 30 minutos hasta volver a la planilla y 4 horas para la recuperación integral en horario de atención. Faltan la medición en destino y la confirmación del horario.

## Si algo falla

La alerta y sus pasos están en [`infra/alertas/README.md`](../alertas/README.md#respaldodetenido).
