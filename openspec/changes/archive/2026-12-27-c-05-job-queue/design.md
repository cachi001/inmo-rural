# Design

## Context

C-02 dejó un usuario de la base para el trabajador, que por ahora solo se conecta. La seguridad por fila exige fijar una agencia antes de leer, pero el trabajador no sabe de antemano cuál tiene tareas. El modelo de `trabajo` está en `Definitiva/anexos/modelo.dbml`. Los motivos están en [proposal.md](proposal.md).

## Goals / Non-Goals

**Goals:**

- Que una tarea tenga un solo efecto, aunque dos trabajadores la tomen o uno se caiga.
- Que ninguna tarea se pierda ni falle en silencio.

**Non-Goals:**

- Procesar muchas tareas por segundo: el piloto tiene dos agencias.
- Servir para cualquier tarea. El modelo admite solo `preparar_copia`.

## Recorrido

```mermaid
stateDiagram-v2
  [*] --> pendiente: la API la guarda con el cambio
  pendiente --> procesando: el trabajador la toma, intento + 1
  procesando --> completo: confirma el intento vigente
  procesando --> pendiente: falla, espera y reintenta
  procesando --> procesando: venció, otro la retoma
  procesando --> revision: se agotó o el resultado es incierto
  completo --> [*]
```

## Decisions

### 1. La tarea se guarda con el cambio

`encolar` recibe la transacción abierta por la API. Repetir la misma intención no crea otra tarea, por la clave única de agencia, comando, tipo y recurso.

Se descartó una cola aparte, como Redis: podría guardarse el cambio y perderse la tarea. Además, sumaría un servicio.

### 2. Buscar en todas las agencias · aprobada por Emiliano el 2026-12-27

Es el único punto que cruza agencias. Es la misma pregunta que quedó abierta en la decisión 4 de C-02.

| Opción | A favor | En contra |
|---|---|---|
| **Función que solo lee (recomendada)** | Devuelve dos identificadores: agencia y tarea. Tomarla se hace después, con la agencia fijada y bajo las reglas de siempre | Dos trabajadores pueden elegir la misma. Uno la toma y el otro vuelve a buscar |
| Función que busca y toma | Un solo paso, con `SKIP LOCKED` | Escribe en varias agencias por encima de la seguridad por fila |
| Permiso del trabajador sobre toda la tabla | La más simple | Un error suyo alcanza a todas las agencias |

La función es de `inmorural_funciones`, un usuario que no puede iniciar sesión y solo lee lo necesario de `trabajo` y `agencia`. Solo el trabajador puede llamarla. Devuelve la tarea vencida más antigua de una agencia activa.

Este cambio ajusta lo previsto en C-02, donde la función también tomaba la tarea. La función es `proximo_trabajo()`, creada en la migración `0003`. Devuelve también las tareas sin intentos restantes, para que `tomar` las pase a `revision` y no tapen la cola.

### 8. Cómo corre el trabajador

Las tareas van en un hilo aparte, así el control de estado sigue mientras una tarea trabaja. Las dos partes comparten una sola conexión: el usuario del trabajador admite dos y durante una entrega corren dos versiones. Al detenerse espera 5 segundos; lo que no termine se retoma al vencer su plazo. La candidata de `infra/entregar.sh` corre con `INMORURAL_TRABAJADOR_SIN_TAREAS=1`, para no tomar tareas reales antes de aprobarse.

### 3. Tomar por un tiempo, con número de intento

Tomar es un único `UPDATE` que exige que la tarea siga disponible, y aumenta su número de intento. Si otro llegó antes, no cambia nada. `disponible_en` pasa a ser el vencimiento.

Confirmar exige el mismo número, el estado `procesando`, que no haya vencido y que la agencia siga activa. Va en la **misma transacción** que el efecto, y antes que él: si no se cumple, el efecto no se intenta. Los plazos usan la hora de la base, no la de cada servidor.

### 4. Dos pasos por tarea

Cada tipo define `preparar`, que hace lo lento sin transacción abierta, y `confirmar`, que guarda el resultado. Así una foto pesada no retiene una conexión. `preparar` puede repetirse: C-11 tiene que escribir cada intento en un lugar propio, para que uno vencido no pise al vigente.

Si no hay ningún tipo registrado, el trabajador no toma tareas. Es el caso hasta C-11, y las pruebas usan un tipo de ensayo.

### 5. Reintentos · valores a confirmar con D02 y D08

| Valor | Propuesto |
|---|---|
| Tiempo para terminar una tarea | 2 minutos |
| Intentos | 5 |
| Espera antes de reintentar | 30 s, 2 min, 10 min y 30 min |
| Cada cuánto busca, sin tareas | 5 segundos, como hoy |

Una caída también gasta un intento, así una tarea que rompe al trabajador no gira para siempre. Si el código no puede saber si hubo efecto, la pasa a `revision` sin reintentar.

Se descartó avisar al trabajador con `LISTEN/NOTIFY`: obliga a mantener otra conexión, y la espera de 5 segundos alcanza.

### 6. Seguimiento sin cambiar el modelo

C-03 anotó que C-05 guardaría el `trace_id` con cada tarea. El modelo aprobado no tiene ese campo y no hace falta: la tarea ya guarda el **comando** que la originó, que está en la lista de datos permitidos. La API y el trabajador lo registran, y con él se encuentran las dos partes. Hay que ampliar `buscar` para que acepte un comando.

### 7. Errores del trabajador

Un error no previsto en una tarea se registra con su tipo, sin su texto, y cuenta como intento fallido. Si termina el proceso, tampoco se muestra el detalle. Resuelve el pendiente que dejó C-03.

## Risks / Trade-offs

- **[Una agencia con muchas tareas demora a otra]** → se atienden por antigüedad. El reparto por agencia corresponde a C-18.
- **[Una tarea tarda más que su plazo]** → no confirma y se repite. C-11 mide el tiempo real antes de fijarlo.
- **[Nadie mira las tareas en `revision`]** → quedan en los registros como error. La pantalla es de C-20 y el aviso, de C-22.
- **[Dos trabajadores eligen la misma tarea]** → solo se pierde una consulta. El piloto usa uno, y dos durante una entrega.

## Migration Plan

1. C-01, C-02 y C-03 ya están unidas a `develop`.
2. Aplicar la migración, que solo agrega. La versión anterior sigue funcionando con ese esquema.
3. Para volver atrás, usar la versión anterior. Las tareas quedan guardadas y esperan.

## Open Questions

1. La función que solo lee (decisión 2): aprobada el 2026-12-27.
2. ¿Se confirman los tiempos de la decisión 5? Dependen de D02 y D08.
