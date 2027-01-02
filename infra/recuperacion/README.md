# Recuperación total

> **Revisión del 02/01/2027.** El ensayo aislado alcanza la recuperación de los datos de prueba. Antes de reabrir, cotejar bajas pendientes y autorizaciones con los responsables de cada canal. [Registro y continuidad](../../docs/actualizacion/soporte.md).

Para cuando se pierde el servidor. Los respaldos y su activación están en [respaldos](../respaldos/README.md).

La copia puede ser unos minutos anterior a la falla. Si en ese rato alguien retiró una propiedad o quitó un acceso, la base recuperada **no lo sabe**. Por eso vuelve con lo público cerrado y no se abre hasta que cada encargado confirma qué sigue.

| Paso | Quién | Queda |
|---|---|---|
| 1. `recuperar.sh` | Quien opera | Base, fotos, permisos y cola restaurados. Sin puertos ni trabajador |
| 2. Marcar las listas | Cada encargado, con la administración | Qué sigue y qué se dio de baja |
| 3. `panel.sh` | Quien opera | Panel abierto; catálogos, fichas, fotos y respuestas dan «sin servicio» |
| 4. Cargar las bajas | Cada encargado | Las bajas, con su autor |
| 5. `reabrir.sh` | Quien opera | Todo abierto, y el acta |

Mientras tanto se trabaja con la [planilla](../../docs/operacion/canales.md#si-el-sistema-no-anda).

## Antes de empezar

- Un servidor con Docker, Bash y el repositorio **en la misma versión** que corría.
- El destino y las claves de cifrado que se guardaron fuera del servidor.
- **Una cubeta nueva**, con su clave. La del servidor perdido no se vuelve a usar: se conserva como está.
- Las claves de Clerk.

En un servidor nuevo, para que quede con el nombre de siempre:

```bash
export INMORURAL_PROYECTO=inmorural
```

Sin eso usa `inmorural-restauracion`, que sirve para practicar sin tocar el entorno en marcha.

## 1. Recuperar

Anotá la hora en que se detectó la falla, con su zona.

```bash
bash infra/recuperacion/recuperar.sh destino.env claves.env ~/recuperacion "2026-12-30 14:00:00-03"
```

Vuelve hasta lo último que se llegó a copiar. Si falta una foto reciente lo avisa y sigue. En la carpeta quedan `_inmobiliarias.csv` y un archivo por inmobiliaria.

**Las listas tienen nombres de personas.** No las mandes por un chat ni las subas al repositorio. Borralas al terminar y conservá solo `acta.md`.

Cuando empiecen a usar la planilla, anotá la hora:

```bash
echo "manual=$(date -u +%s)" >> ~/recuperacion/tiempos.txt
```

## 2. Marcar las listas

Se abren con Excel. En cada renglón se completa **Decisión** (`sigue` o `baja`), **Quién** y **Cuándo**. Lo demás no se toca.

- `_inmobiliarias.csv` lo marca la administración. La que no conteste va como `baja`: queda suspendida y no frena a las demás.
- El de cada inmobiliaria lo marca su encargado, comparando con el registro manual. Están los accesos, las propiedades publicadas **y las ocultas**, y las fotos y ubicaciones exactas que tienen. Lo de una reservada u oculta hoy no se ve, pero volvería al liberarla o al mostrarla.
- Ante la duda, `baja`.

Para el paso siguiente alcanza con las inmobiliarias y los accesos.

## 3. Abrir el panel

```bash
COMPOSE_PROJECT_NAME=${INMORURAL_PROYECTO:-inmorural-restauracion} bash infra/respaldos/configurar.sh destino destino-nuevo.env
```

```bash
COMPOSE_PROJECT_NAME=${INMORURAL_PROYECTO:-inmorural-restauracion} bash infra/cargar-claves-clerk.sh
```

```bash
bash infra/recuperacion/panel.sh ~/recuperacion
```

Suspende a las personas y las inmobiliarias marcadas **antes** de abrir. Si alguien marcado es el único encargado, no abre: marcá la inmobiliaria como `baja` y después la reactiva la administración.

## 4. Cargar las bajas

Cada encargado, en el panel: revoca a las personas suspendidas y después retira, oculta, reserva y revoca fotos. El permiso de una ubicación exacta lo retira [quien opera](../README.md#permiso-para-una-ubicación-exacta).

No publiquen nada nuevo todavía: lo que no estaba en la lista impide reabrir.

## 5. Reabrir

```bash
bash infra/recuperacion/reabrir.sh ~/recuperacion
```

Si algo no coincide, lo nombra y no abre. **No hay forma de forzarlo.**

| Dice | Qué hacer |
|---|---|
| `falta decidir` o `falta quién` | Completar ese renglón |
| `se anotó como baja y todavía no se cargó` | Cargarla en el panel. Una foto hay que revocarla, aunque la propiedad ya no se vea |
| `cambió después de confirmarlo` o `no estaba en la lista` | Volver a pedir la lista y confirmarla (abajo) |
| `falta en el almacén la foto` | Revocarla y cargarla de nuevo |
| `Todavía no hay una copia completa` | Esperar unos minutos. Si sigue, mirar los registros de `respaldo` |

Para volver a pedir una lista, con el nombre de la inmobiliaria en la dirección web:

```bash
docker compose -p ${INMORURAL_PROYECTO:-inmorural-restauracion} -f infra/compose.yml run --rm --no-deps -T recuperacion lista <inmobiliaria> > ~/recuperacion/<inmobiliaria>.csv
```

Después: exportar y guardar fuera del servidor las [claves de cifrado](../respaldos/README.md#activarlos), y revisar las tareas que quedaron [en revisión](../README.md#tareas-en-segundo-plano).

## Lo que no hace

- No recupera lo que ya salió: textos copiados, hojas impresas o avisos en portales.
- No sabe qué se perdió. Si el encargado marca `sigue` por apuro, se publica.

## Ensayo

```bash
bash pruebas/recuperacion/ensayo.sh
```

Publica en dos inmobiliarias inventadas, corta el respaldo, da de baja, destruye el servidor, recupera y reabre. No toca tus datos. No corre en cada PR: hacelo antes de cada versión candidata.

Los límites de [D08](../../knowledge-base/09_decisiones_y_supuestos.md#d08-pérdida-y-caída-aceptables) fueron aceptados el 30 de diciembre de 2026. Se admite hasta 15 minutos de pérdida, 30 minutos hasta volver a la planilla y 4 horas para la recuperación integral en horario de atención. Faltan la medición en destino y la confirmación del horario.
