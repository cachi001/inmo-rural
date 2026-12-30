# Design

## Context

C-21 deja un entorno aparte con base, almacén y API, sin puertos, web ni trabajador. Falta lo que pasa después. `Definitiva` lo exige en B94 y PR46: conciliar las bajas posteriores a la copia y no abrir una oferta sin evidencia.

Qué puede volver mal, y qué lo corrige hoy:

| Baja perdida | Qué pasaría al abrir | Cómo se vuelve a cargar |
|---|---|---|
| Oferta oculta o retirada | Se publica | E02_13 |
| Reserva o cierre | Se ofrece como disponible | E05_02, E05_04 |
| Foto revocada | Se vuelve a ver | E07_05 |
| Permiso de ubicación exacta retirado, o ubicación protegida | Se muestra el punto exacto | Retiro del permiso y E02_13 |
| Acceso quitado a un miembro | Vuelve a entrar | Equipo de la inmobiliaria |
| Inmobiliaria suspendida | Vuelve a operar | Administración |
| Baja de un aviso externo | Figura pendiente | «Canales» |

Lo perdido que **no** es una baja (una publicación, un precio) no expone nada: se vuelve a cargar.

## Goals / Non-Goals

**Goals:** que nada revocado vuelva a la vista, que se pueda demostrar y medirlo.

**Non-Goals:** no perder nada, recuperar sin personas o continuar atendiendo durante la falla.

## Decisions

### 1. Cerrar lo público y dejar el panel

Una marca en un volumen propio hace que la API responda 503 en lo público (`E04_01`, `E04_02`, `E04_03`, `E04_07`, `E04_08`) y en las respuestas (`E04_04`, `E04_05`, `E04_06`). El proxy de la web ya convierte ese 503 en su aviso. El resto del panel queda igual: las bajas se cargan con las operaciones de siempre, con autor, motivo e historial.

El control va en un solo lugar de la API y por lista de operaciones, con una prueba que falla si aparece una operación pública sin clasificar. La restauración la deja siempre y solo la saca la reapertura. Lo público nuevo nace cerrado.

**Ajuste al construir (2026-12-30):** se había propuesto una variable de entorno. Se cambió por la marca porque un `docker compose up` sin esa variable habría abierto todo. Si no se puede leer la marca, queda cerrado.

- **Descartado, cerrar en NGINX:** la web lee la API por dentro, sin pasar por ahí.
- **Descartado, suspender las inmobiliarias:** también cierra el panel, y nadie podría cargar las bajas. Sirve para la que no confirma.
- **Descartado, ocultar todo por SQL:** escribe historial sin un autor real y pide bajar todos los avisos externos.

### 2. Volver a lo último archivado

La restauración de C-21 vuelve por defecto a la última marca de fotos, unos 5 minutos antes del final. Para una recuperación real conviene `ultimo`: cada minuto de más son bajas que no hay que reconstruir. El costo es que puede faltar una foto reciente; hoy eso frena la restauración antes de levantar la API. Se propone que, solo con este uso, informe cuáles faltan y siga: el encargado las revoca o las vuelve a cargar, y no se abre mientras una foto publicada falte.

### 3. La evidencia es de las personas, no del sistema

Lo que se perdió no está en ningún lado del servidor. La fuente es el encargado, con el registro manual de C-24a. Se le muestra todo lo que quedaría a la vista, no solo lo reciente, porque el sistema no puede saber qué falta.

La lista se genera por inmobiliaria: ofertas publicadas y ocultas con su situación y precio, fotos autorizadas y ubicaciones exactas vigentes de las disponibles, reservadas y ocultas, miembros activos y tareas pendientes.

**Corregido en la revisión del PR 64 (2026-12-30):** al principio se listaban solo las fotos y ubicaciones de lo que se estaba ofreciendo. Una foto revocada de una reservada u oculta no aparecía, y volvía al liberarla o al mostrarla. El administrador confirma las inmobiliarias activas. Cada renglón se marca «sigue» o «se dio de baja», con quién y cuándo.

- **Alternativa, registro externo de bajas:** copiar cada baja, en el momento, a otro servidor. Automatiza la conciliación, pero suma un servicio y obliga a elegir qué pasa si no responde: frenar la baja, que es peor, o perderla igual. No se propone para dos inmobiliarias. Conviene reverlo si crecen.

### 4. No abre sin comprobar

`infra/recuperacion/reabrir.sh` lee las listas marcadas y las compara con la base **en ese momento**:

- cada elemento que se ve, o que podría volver a verse sin otra aprobación, tiene un «sigue»;
- cada «se dio de baja» está cargado, aunque el elemento ya no se vea;
- no apareció nada que no estuviera en la lista;
- las fotos publicadas están en el almacén;
- la migración y la versión de las imágenes son las esperadas, que también fija la regla RN08.

Si algo no coincide, lo nombra y no abre. No hay opción para forzarlo. Si una inmobiliaria no confirma, el administrador la suspende y se abre para las demás.

Las listas tienen nombres y referencias: quedan en el servidor, fuera del repositorio, con permisos solo para quien opera, y no pasan a los registros. El acta para el equipo lleva solo cantidades, horas y versión.

### 5. Primero los accesos

Una persona a la que se le quitó el acceso podría entrar en cuanto abra el panel. Por eso el orden es:

1. Con todo cerrado, el administrador y cada encargado marcan la lista de accesos.
2. Un comando suspende a las personas marcadas, **antes de abrir el panel**.
3. Se abre el panel. El encargado revoca a las suspendidas, y así queda la baja con su autor.
4. Después carga ofertas, permisos y fotos.
5. Al final, el trabajador, y recién entonces lo público.

Lo decidió `m2` el 2026-12-30. Se descartó abrir el panel y que el encargado los quite ahí: esas personas podían verlo unos minutos.

El comando corre en el servidor, de a una inmobiliaria, y solo pasa accesos de activos a suspendidos: no reactiva, no revoca y no deja a una inmobiliaria sin encargado. Si el marcado es el único encargado, se suspende la inmobiliaria y lo resuelve el administrador. Anota cantidades, no nombres.

### 6. El trabajador, después de las bajas

La cola restaurada puede repetir tareas ya hechas. La única tarea es `preparar_copia`, no repite el efecto y no confirma sobre una foto revocada. Se levanta con las bajas cargadas y `INMORURAL_REVALIDAR_ACCESO=activa`, para que no confirme trabajo de alguien sin acceso. Las que terminen en `revision` se resuelven con los comandos de C-20. Los objetos huérfanos se listan y no se borran (S13).

### 7. Poner en servicio lo restaurado

Hoy el entorno restaurado no archiva y su destino pertenece a la instalación perdida. Antes de abrir: claves de Clerk, **un destino de respaldo nuevo** con su primera copia completa, claves guardadas fuera del servidor, dominio y certificado. Abrir sin respaldo dejaría sin protección al sistema recién recuperado. El destino viejo se conserva, sin escribirle: al terminar de restaurar se suelta, y no se puede volver a cargar.

### 8. Cómo se mide

| Medida | Desde | Hasta | Límite propuesto |
|---|---|---|---|
| Pérdida | Último cambio recuperado | Último cambio confirmado antes de la falla | 15 min |
| Paso a manual | Detección | Primer renglón del registro manual | 30 min |
| Recuperación | Detección | Reapertura al público, con la conciliación incluida | 4 h |

D08 tiene que aceptar los límites. En el ensayo automático, el tiempo de las personas se simula: la medida que vale es la de un ensayo con dos encargados.

## Risks / Trade-offs

- **El encargado marca «sigue» por apuro.** El sistema no lo puede detectar. Se reduce pidiendo comparar con el registro manual y separando quien confirma de quien opera.
- **El registro manual empieza después de la falla.** Los minutos previos dependen de la memoria. Es el motivo para reducir la pérdida (decisión 2) y para revisar todo.
- **Lo ya difundido no se recupera:** textos copiados, impresiones y avisos externos.
- **Cambia una pieza de C-21**, que es de `m4`: acordarlo antes de tocarla.
- **Dos ensayos de restauración alargan los controles.** El de C-21 tarda unos 15 minutos. Se propone correr este a pedido y antes de cada versión candidata, no en cada PR.

## UI Mockups

Decision: no (no UI), 2026-12-30. Usa el aviso de «sin servicio» que ya existe.

## Qué cambia respecto de Definitiva

| Pide B94 o PR46 | Queda |
|---|---|
| Restaurar RN08 y su manifiesto | RN08 es código (M6, D12): se comprueba la versión de la imagen |
| Conciliar OP-P (baja del permiso exacto) | Se mantiene |
| Conciliar el folio externo del descarte (OP-D) | No existe en lo construido. Se comprueba que un descarte perdido no deje nada visible |
| Una respuesta preparada y otra habilitada, anteriores a la baja | Se mantiene: 200 caducada sin material, y 409 al copiar con clave nueva o anterior |
| Tres medidas de D08 | Se mantiene |

## Open Questions

1. **D08** (`m4`): ¿se aceptan 15 minutos, 30 minutos y 4 horas? ¿Las 4 horas incluyen a los encargados? ¿Cuál es el horario de atención?
2. ¿Quién confirma por cada inmobiliaria, y quién si no está? Depende de D07.
3. **C-22b y C-22c:** qué fallas parciales y qué carga dejan preparadas para reutilizar.
