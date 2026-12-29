# Design

Estado: aprobado por `m6` el 2026-12-29.

## Context

C-05 resolvió tomar, confirmar y reintentar; C-11a sumó la única tarea real, `preparar_copia`. El motivo está en [proposal.md](proposal.md). El trabajador usa una sola conexión y solo puede cambiar el avance de una tarea.

## Goals / Non-Goals

**Goals:**

- Que toda tarea se pueda resolver sin entrar a la base a mano.
- Que ningún cambio de esta ficha frene tareas que hoy se confirman, hasta activarlo a propósito.

**Non-Goals:**

- Una pantalla, borrar objetos, ni comparar RN08.
- Cambiar los plazos: esperan a D02 y D08.

## Recorrido

```mermaid
stateDiagram-v2
  [*] --> pendiente
  pendiente --> procesando: se toma, intento + 1
  procesando --> completo: intento vigente y revalidado
  procesando --> pendiente: falla y quedan intentos
  procesando --> revision: sin intentos, incierto o sin acceso
  revision --> pendiente: una persona reintenta, tope = intento + 5
  completo --> [*]
```

## Decisions

### 1. El tope vive en la tarea

`trabajo.tope`, entero, `5` por defecto. Reintentar es un solo `UPDATE` que exige `estado = 'revision'` y pone `tope = intentos + 5`. El intento nunca baja, así que un intento viejo no puede coincidir con uno nuevo.

La espera se calcula por los intentos **que quedan** y no por el número de intento. Hoy se busca por posición en una lista de cuatro: el sexto intento daría un error.

Se descartó crear una tarea nueva: la clave única de agencia, comando, tipo y recurso lo impide, y habría que inventar otro comando.

### 2. Un comando dentro de la imagen del trabajador

```
docker compose -f infra/compose.yml exec worker python -m inmorural_worker.recuperacion tareas <agencia>
docker compose -f infra/compose.yml exec worker python -m inmorural_worker.recuperacion reintentar <agencia> <tarea>
docker compose -f infra/compose.yml exec worker python -m inmorural_worker.recuperacion fotos <agencia>
```

Usa el usuario limitado del trabajador y fija la agencia, con la seguridad por fila de siempre. Exige acceso al servidor y no abre rutas. Cada reintento queda registrado con agencia, comando e intento; no con quién lo hizo, porque el sistema no lo sabe.

El usuario del trabajador admite dos conexiones y el servicio usa una: el comando toma la otra y la suelta al terminar. Si en ese momento hay una entrega, avisa que no hay lugar y no espera.

### 3. Revalidar dentro de la confirmación

Después de asegurar la tarea y antes del efecto, en la misma transacción, se busca la membresía activa de quien pidió el comando.

| Modo | Sin acceso | Falla de la comprobación |
|---|---|---|
| `sombra`, por defecto | Registra y confirma | Registra y confirma |
| `activa` | Deshace y pasa a `revision` | Deshace y se reintenta |

Se elige con `INMORURAL_REVALIDAR_ACCESO`. En sombra, la consulta va en un punto de guardado: en PostgreSQL, un error sin él arruina toda la transacción y la sombra terminaría frenando tareas.

Los controles propios de cada tarea no cambian: revocar una foto sigue ganando siempre.

### 4. Permisos nuevos

El trabajador suma lectura de `comando (agencia_id, id, persona_id)` y `membresia (agencia_id, persona_id, estado)`. Nada más: ni perfiles, ni motivos, ni firmas. Las políticas por agencia ya los alcanzan.

### 5. El latido sale de la cola, no del proceso

El hilo de tareas anota cada vuelta y el control de estado registra «La cola avanza» una vez por minuto, solo si la última vuelta es más reciente que el plazo de una tarea más un minuto. Si el proceso vive pero la cola está trabada, el latido se corta. El control de salud de Docker no lo detecta.

Con `INMORURAL_TRABAJADOR_SIN_TAREAS=1` no hay latido.

### 6. Medidas y alerta, después del PR 44

El Collector cuenta el latido desde su mensaje, como las demás tareas. Una alerta nueva, `TrabajadorDetenido`, avisa a los 5 minutos sin latido y se omite si ya avisó `ApiNoDisponible` o `SinTelemetria`. El tablero de tareas suma el latido y lo frenado en sombra.

## Risks / Trade-offs

- **[Cambiar la confirmación pierde o repite trabajo]** → cada protección se prueba también quitándola, con PostgreSQL real.
- **[La sombra frena una tarea por un error propio]** → punto de guardado y una prueba que rompe la comprobación a propósito.
- **[Nadie activa la revalidación]** → el traspaso lo deja como pendiente, con el dato que hay que mirar.
- **[El comando no sabe quién reintentó]** → se acepta en el piloto. Una pantalla lo resolvería.
- **[Reintentar sin corregir la causa]** → vuelve a `revision` después de cinco intentos. No repite efectos.
- **[Una tarea descartada por falta de acceso deja la foto `pendiente`]** → aparece en la lista y se puede reintentar o revocar.

## Migration Plan

1. La migración solo agrega: la columna con su valor por defecto y los permisos.
2. Durante la entrega, la versión anterior sigue funcionando. Si tomara una tarea ya reintentada, la devolvería a `revision`: no repite efectos.
3. Para volver atrás se usa la versión anterior y la columna queda sin uso.
4. Su número se fija al unir: el PR 42 ya usa la `0016`.
