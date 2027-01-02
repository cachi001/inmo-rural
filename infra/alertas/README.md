# Alertas: qué hacer con cada aviso

> **Revisión del 02/01/2027.** La prueba de alertas en GitHub valida reglas y paneles en el laboratorio. En destino se deben registrar canal, titular, suplente y acuses. [Procedimiento de soporte](../../docs/actualizacion/soporte.md).

Los avisos llegan hoy a un receptor local, para probar. **Nadie los recibe en un teléfono ni por correo:** En el piloto no se conectan; más adelante van a ser por Sentry (decidido el 30 de diciembre de 2026). El responsable y el suplente se eligen entonces.

```powershell
docker compose -f infra/compose.yml logs avisos
```

Cada línea dice qué alerta es, su severidad, si está `activa` o `normalizada` y desde cuándo. Para ver los tableros, abrí Grafana: [infra/README.md](../README.md#tableros-y-alertas).

| Severidad | Qué significa |
|---|---|
| Crítica | El servicio no se puede usar. Se atiende ya, y antes de los 30 minutos se pasa a manual |
| Alta | Algo quedó sin hacer o sin vigilar. Se atiende en el día |
| Media | El servicio anda, pero mal |

## ApiNoDisponible

La API o la base no responden desde hace 2 minutos.

1. Anotá la hora.
2. `docker compose -f infra/compose.yml ps`: mirá si cayó `api` o `base`.
3. Si es una sola, `docker compose -f infra/compose.yml up -d --wait api base`. No uses `down -v`: borra los datos.
4. Si empezó con una entrega, [volvé a la versión anterior](../README.md#cambiar-de-versión-y-volver-atrás).
5. Si no se recupera enseguida, pasá al [procedimiento manual](../../knowledge-base/13_infraestructura_y_operacion.md#operación-e-incidentes).

Mientras está activa no llegan los avisos de demora, de errores ni de cola detenida: son su consecuencia.

## WebNoDisponible

La web no acepta conexiones desde hace 2 minutos. Seguí los mismos pasos, con el servicio `web`.

## LecturasLentas

El 95 % de las lecturas no entra en el límite desde hace 5 minutos.

1. En el tablero **Entrega**, buscá la ruta en «Las 10 rutas más lentas».
2. En **Base de datos**, mirá «Espera por una conexión». Si creció, faltan conexiones; si no, la consulta es lenta.
3. Buscá un pedido de esa ruta en Jaeger para ver la etapa.

## EscriturasLentas

Los mismos pasos que [LecturasLentas](#lecturaslentas). Si están demoradas las bajas de ofertas, tratala como crítica.

## ErroresDeLaApi

La API responde con errores propios (5xx) por encima del límite.

1. En **Entrega**, mirá el código: 503 suele ser la base o falta de conexiones; 500 es un error del programa.
2. Buscá los errores: `docker compose -f infra/compose.yml logs --since 15m api`.
3. Si empezó con una entrega, volvé a la versión anterior.

## TareaEnRevision

Una tarea agotó sus intentos, o no se sabe si tuvo efecto. **No la repitas sin comprobar antes si ya lo tuvo.**

1. En **Tareas**, mirá «Avisos del trabajador» y copiá el `comando`.
2. `docker compose -f infra/compose.yml run --rm buscar <comando>` muestra el pedido y sus intentos.
3. Corregí la causa y [devolvé la tarea a la cola](../README.md#resolver-lo-que-quedó-a-medias).

**«Normalizada» no quiere decir resuelta:** solo que pasaron 15 minutos sin otro caso. La tarea sigue en revisión hasta que alguien la atienda.

## TareaDemorada

Alguna tarea llevaba lista más de 5 minutos cuando el trabajador la tomó. La cola avanza, pero no da abasto: las fotos tardan en quedar listas.

1. En **Tareas**, mirá «Avisos del trabajador»: cuántas inmobiliarias aparecen. Las que tienen tareas en espera se turnan, así que una sola cargando mucho solo se demora a sí misma.
2. `docker compose -f infra/compose.yml logs --since 15m worker`: buscá intentos que fallan o que vencen.
3. Si es una carga grande, no hay que hacer nada: se vacía sola.

También avisa una vez al reactivar una inmobiliaria suspendida que tenía tareas pendientes. El límite está en `SEGUNDOS_DE_ESPERA_PARA_AVISAR` del trabajador, no en `umbrales.yml`.

## TrabajadorDetenido

La cola no avanza desde hace unos 5 minutos. El sitio anda, pero las fotos nuevas no quedan listas. Puede pasar con el contenedor en marcha, si una tarea quedó trabada.

1. `docker compose -f infra/compose.yml ps worker`: mirá si está en marcha.
2. `docker compose -f infra/compose.yml logs --since 15m worker`: buscá el último error o la última «Tarea tomada» sin terminar.
3. `docker compose -f infra/compose.yml restart worker`. No se pierde nada: otro intento retoma la tarea cuando vence su plazo.
4. Si empezó con una entrega, [volvé a la versión anterior](../README.md#cambiar-de-versión-y-volver-atrás).

## SinTelemetria

No llegan métricas desde hace 5 minutos. **Las demás alertas no funcionan.**

1. Entrá al sitio y comprobá que anda. Si no, seguí [ApiNoDisponible](#apinodisponible).
2. `docker compose -f infra/compose.yml up -d collector`.
3. Si vuelve a caer, mirá `docker compose -f infra/compose.yml logs collector`.

## RespaldoDetenido

El WAL o las fotos llevan más de 10 minutos sin salir, la copia base tiene más de 36 horas, o el servicio dejó de informar. **Lo que se guarde desde entonces se puede perder.**

1. `docker compose -f infra/compose.yml logs --tail 50 respaldo base`.
2. Comprobá que el almacenamiento externo responda y que sus claves sigan vigentes.
3. `docker compose -f infra/compose.yml up -d respaldo` y después `docker compose -f infra/compose.yml restart respaldo`: el segundo hace que vuelva a leer el destino y las claves.
4. Mirá el disco: mientras no se archiva, el WAL se acumula. No borres archivos de `pg_wal`.

## BajaSinCupo

Se rechazó una baja, una reserva, un cierre o un permiso de foto porque su cupo estaba lleno. **Lo que se quería sacar puede seguir publicado.**

1. Preguntá en las inmobiliarias si a alguien no le entró una baja, y repetila: el rechazo no deja nada a medias.
2. Si vuelve a pasar, `docker compose -f infra/compose.yml logs --since 15m api` y buscá «Cupo agotado».
3. Si no entra antes de los 30 minutos, hacé la baja por el [procedimiento manual](../../knowledge-base/13_infraestructura_y_operacion.md#operación-e-incidentes).

## MuchosRechazosPorCupo

Más de 50 rechazos de un tipo en 5 minutos. El aviso dice el tipo (`cupo`) y no la inmobiliaria.

1. En **Entrega**, mirá si creció la demora: con la base lenta, los lugares no se liberan.
2. Si es `catalogo` o `fotos` sin demora, puede ser un pico de visitas o muchos orígenes insistiendo.
3. Los números de cada cupo están en [infra/README.md](../README.md#cupos-por-inmobiliaria).

## Qué no avisa todavía

| Falla | Quién lo cubre |
|---|---|
| NGINX, Prometheus o el servidor entero caídos | Un control externo, al elegir el servidor |
| Proveedor del mapa o de identidad caído | Se detecta a mano: [guía de fallas](../../pruebas/fallas/README.md) |

## Cambiar un límite

1. Editá `umbrales.yml`. Los tiempos de espera (`for`) están en `reglas.yml`, porque Prometheus no permite separarlos.
2. Corré `bash infra/controles.sh alertas`.
3. `docker compose -f infra/compose.yml restart prometheus`.

## Agregar una alerta

Tiene que nacer con su prueba en `pruebas/reglas.yml` y su sección acá. El control falla si cita una métrica que no existe o un procedimiento sin escribir.

## Sumar el canal real

En `alertmanager.yml` se agrega otro receptor y se lo nombra en `route`. Alertmanager necesita entonces una red con salida y la clave en su propio volumen, nunca en el repositorio. Al definir responsable y suplente, reemplazá los `(TBD)` de `reglas.yml` por su identificador del equipo, por ejemplo `m6`, no por un nombre ni un teléfono.
