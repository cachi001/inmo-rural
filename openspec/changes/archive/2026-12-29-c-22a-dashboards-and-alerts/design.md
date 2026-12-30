# Design

Estado: **aprobado por `m6` el 2026-12-29**, igual que la propuesta. Los cambios hechos al implementar están al final.

## Context

C-03 dejó registros y trazas filtrados, sin métricas. El motivo y el alcance están en [proposal.md](proposal.md).

### Qué se probó

El 2026-12-29 se probó un circuito mínimo, aislado y con datos inventados: 20 trazas y un registro. No es todavía una prueba con InmoRural.

| Comprobación | Resultado |
|---|---|
| Métricas desde trazas y registros | El Collector ya fijado, 0.167.0, trae lo necesario |
| 20 pedidos de 1,2 s | Prometheus calcula un p95 de 1,475 s: es una aproximación por tramos |
| Primera tarea en revisión | **`increase()` da 0**: la alerta habitual quedaría muda en el primer caso |
| Comprobación de estado fallida | **Publica el texto del error como etiqueta**: hay que quitarlo |
| Grafana sin permisos, sin red externa y con acceso anónimo | Arranca, permite leer y rechaza la administración |

## Goals / Non-Goals

**Goals:**

- Avisar de una demora o una falla sin cambiar la API ni el trabajador.
- Que ninguna alerta quede muda sin que una prueba lo detecte.

**Non-Goals:**

- Tamaño y antigüedad de la cola, y trabajador detenido: C-20.
- Umbrales definitivos: C-22b, con D08.

## Recorrido

```mermaid
flowchart LR
  A["API"] --> C["Collector: filtra y calcula"]
  W["Web"] --> C
  T["Trabajador"] --> C
  C -. "comprueba el estado" .-> A
  C -. "comprueba el estado" .-> W
  P["Prometheus · 30 días"] -->|"lee cada 15 s"| C
  P --> M["Alertmanager"]
  M --> R["Receptor local de avisos"]
  P --> G["Grafana, a pedido"]
  L["Loki"] --> G
  G -. "enlace a la traza" .-> J["Jaeger"]
```

## Decisions

### 1. Las métricas se calculan después del filtro

| Métrica | Sale de |
|---|---|
| Pedidos, errores y duración | Trazas con ruta de la API y la web |
| Espera y duración en la base | Etapas `base.espera` y `base.transaccion` |
| Duración de las tareas | Traza `tarea` |
| Tareas completas, reintentadas y en revisión | Mensajes fijos del registro |
| Estado de la API y la base | `GET /salud/listo`, cada 15 s |
| Estado de la web | Conexión a su puerto, cada 15 s, como el control de Docker |

- El resultado de una tarea sale del registro porque su traza no queda marcada como error cuando falla.
- Una prueba compara esos mensajes con el código: cambiar uno sin actualizar el Collector hace fallar la verificación.
- Los tramos de duración incluyen 0,8 s y 1,5 s, los dos límites de velocidad.
- Los pedidos sin ruta conocida se agrupan. Hay un máximo de 1.000 combinaciones por servicio.
- Se descarta el texto de error de las comprobaciones de estado.

Se descartó instrumentar los servicios: toca tres aplicaciones para medir lo que ya se envía.

### 2. Prometheus lee del Collector

Si el Collector se cae, la lectura falla y eso mismo es la alerta «Sin telemetría». Con envío desde el Collector, su caída sería solo una ausencia, más difícil de distinguir.

### 3. Reglas y umbrales separados

`infra/alertas/umbrales.yml` tiene cada límite con su nombre, y las reglas lo citan. Los tiempos sostenidos quedan en `reglas.yml`: Prometheus no permite separarlos.

| Umbral | Valor provisorio | Origen |
|---|---|---|
| Lecturas, p95 | 800 ms | Base de conocimiento 13 |
| Escrituras, p95 | 1,5 s | Base de conocimiento 13 |
| Errores 5xx | 1 % | Base de conocimiento 13 |
| Mínimo de pedidos en 5 minutos | 20 | Propuesto |
| Tiempo sostenido: servicio caído / resto | 2 / 5 minutos | Propuesto |

Lectura es `GET`; escritura, `POST`, `PUT`, `PATCH` y `DELETE`.

**Tareas en revisión:** la regla contempla el primer caso, que `increase()` no ve. El aviso se normaliza a los 15 minutos sin casos nuevos. **Eso no significa que la tarea esté resuelta**, y el procedimiento lo aclara.

### 4. Avisos

Alertmanager agrupa por alerta y servicio, y repite cada 4 horas. Una caída de la API omite los avisos de velocidad y errores. Los avisos van a `avisos`, un receptor local mínimo que anota nombre, severidad, estado y hora en su salida. Usa la imagen de la web, como `buscar`, sin dependencias nuevas.

El canal real se suma como otro destino. Va a necesitar salida a Internet y una clave en su propio volumen.

Responsable y suplente figuran como `(TBD)`. Cada alerta enlaza a su sección en `infra/alertas/README.md`.

### 5. Grafana a pedido

En la prueba usó 292 MB, más que cualquier otro componente. Las alertas no lo necesitan, así que se abre solo cuando hace falta, con un perfil de Compose, en `127.0.0.1`. Es de solo lectura y sin contraseña: quien entra al equipo ya puede ver Jaeger igual. Los tableros se cambian en el repositorio.

En un servidor se accede por un túnel SSH.

### 6. Componentes

| Componente | Versión | Memoria en la prueba | Límite propuesto | Permanente |
|---|---|---|---|---|
| Prometheus | 3.17.0 | 47 MB | 256 MB | Sí |
| Alertmanager | 0.35.1 | Sin medir | 64 MB | Sí |
| Receptor de avisos | Imagen de la web | Sin medir | 96 MB | Sí |
| Grafana | 13.4.1 | 292 MB | 512 MB | A pedido |

Las imágenes se fijan por resumen. El tope permanente de la telemetría pasa de 896 a 1.312 MB. Los consumos son de un entorno casi vacío y se repiten con carga; el del Collector también, porque ahora calcula. Prometheus limita además su disco a 2 GB.

### 7. Redes

Los componentes nuevos van en la red interna `almacenes`, sin puertos publicados ni acceso a la base. El Collector ya comparte red con la API y la web, y desde ahí comprueba su estado.

### 8. Ficha de carga D02

Se prepara en `infra/alertas/ficha-carga-D02.csv`, a partir del anexo de `Definitiva`, que no se modifica. Suma los objetivos provisorios y qué métrica mide cada uno. Lo que falta acordar queda como `(TBD)`.

## UI Mockups

- Decision: no (omitidas a pedido expreso de `m6`, 2026-12-29). Son paneles internos de Grafana, no pantallas del producto.

## Verificación

| Prueba | Dónde | Qué comprueba |
|---|---|---|
| Reglas con tiempo simulado (`promtool`) | Control rápido | Cada alerta se dispara, respeta su tiempo y se normaliza, sin esperar minutos reales |
| Métricas citadas contra publicadas | Integral | Ninguna alerta ni tablero cita algo inexistente |
| Demora real | Integral, con tiempos acortados solo para la prueba | Bloqueo breve en la base, aviso y normalización |
| Base y Collector detenidos | Integral | Avisos de servicio caído y de falta de telemetría |
| Datos señuelo y redes | Integral | Ninguna filtración ni acceso desde la web |

## Risks / Trade-offs

- **[Un trabajador caído no avisa]** → C-20 lo cubre; queda anotado en la guía y en el traspaso.
- **[NGINX no se vigila: si solo él se cae, no hay aviso]** → se cubre con un control externo, al elegir el servidor. Lo mismo si se cae el equipo entero o Prometheus.
- **[Con el Collector caído no se avisa si también cae la API]** → «Sin telemetría» es de severidad alta y su procedimiento empieza por revisar el servicio.
- **[La web puede leer las métricas del Collector por la red interna]** → no contienen datos personales y ese puerto no se publica.
- **[El p95 es aproximado]** → hay tramos exactos en los límites que disparan alertas.
- **[Un Collector con más trabajo descarta datos]** → conserva su límite de memoria, y se mide con carga antes de cerrar.

## Migration Plan

1. Unir a `develop`; no hay migraciones ni cambios en la API.
2. `infra/entregar.sh` reinicia también Prometheus, Alertmanager y `avisos`, sin condicionar la entrega.
3. Para volver atrás se usa la versión anterior. Las métricas guardadas se pueden borrar sin afectar el servicio.

## Open Questions

No bloquean la implementación:

1. Canal real de avisos, responsable y suplente. B92 no se cierra sin ellos.
2. Umbrales definitivos, con D08.

## Cambios al implementar

- **Los tiempos sostenidos no están en `umbrales.yml`.** Para ajustarlos, C-22b también edita `reglas.yml`.
- **Son siete alertas y no seis:** la caída de la API y la de la web van separadas, porque se resuelven distinto.
- **Una prueba propia, `infra/pruebas/alertas.sh`,** con las configuraciones reales y una API simulada. Dispara y normaliza las siete en unos 3 minutos. Encontró una alerta muda por el nombre de una métrica, que el tiempo simulado no detectaba.
- **Una caída ya avisada sigue activa hasta 10 minutos si además cae el Collector**, para no darla por resuelta sin saberlo.
- **Grafana no consulta Jaeger:** la versión 2.23 ya no tiene la interfaz que Grafana usa. Cada registro enlaza a su traza en Jaeger, que se abre con el mismo comando.
- **Memoria medida** con 7.200 pedidos en un minuto: ver `infra/README.md`.
