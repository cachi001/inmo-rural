# Proposal

Estado: **aprobada por `m6` el 2026-12-29**, con las cinco decisiones propuestas. El código espera la aprobación del diseño.

## Why

Hoy una demora o una falla solo se descubre si alguien va a buscarla en los registros. C-22a hace que el sistema avise a tiempo y muestre dónde mirar, sin exponer datos de clientes. Cubre B92 y M9, y destraba C-22b, C-22c y C-23.

**Dato que cambia la ficha:** `CHANGES.md` habla de «métricas que ya existen», pero el sistema no publica ninguna. Existen los registros y las trazas de C-03. La propuesta es obtener las métricas de ahí, en el Collector, sin cambiar la API ni el trabajador.

## What Changes

- El Collector calcula métricas a partir de lo que ya recibe: pedidos, errores y duración por ruta; espera de conexión a la base; tareas atendidas, fallidas y enviadas a revisión.
- El Collector consulta el estado de la API, que incluye la base, y el de la web, aunque no haya tráfico.
- Se suman Prometheus (30 días de datos), Alertmanager y Grafana. Ninguno se publica a Internet; Grafana se abre a pedido y solo en el equipo, como hoy Jaeger.
- Tableros versionados en el repositorio: Entrega, Base de datos, Tareas y Estado de la telemetría.
- Alertas con severidad, responsable, procedimiento y umbral configurable:

| Alerta | Umbral provisorio | Severidad |
|---|---|---|
| API sin base, o API o web sin responder | 2 minutos seguidos | Crítica |
| Lecturas lentas | p95 mayor a 800 ms durante 5 minutos | Media |
| Escrituras lentas | p95 mayor a 1,5 s durante 5 minutos | Media |
| Errores 5xx | 1 % o más durante 5 minutos | Media |
| Tarea en revisión | Cualquier caso | Alta |
| Sin telemetría | Collector sin datos durante 5 minutos | Alta |

  Los límites de velocidad y errores salen de los [objetivos provisorios](../../../knowledge-base/13_infraestructura_y_operacion.md#objetivos-de-velocidad-y-carga). Los tiempos de espera y las severidades de esta tabla son propuestos. Las alertas de velocidad y errores exigen un mínimo de pedidos, para que uno solo lento no avise. C-22b ajusta todo con D08.
- Una prueba que falla si una alerta cita una métrica que no existe, y otra que provoca una demora y comprueba el aviso y su normalización.
- La ficha de carga D02 preparada para C-22c, con los valores provisorios marcados como tales.

**Fuera de alcance:**

- Cantidad y antigüedad de las tareas en cola, y trabajador detenido: no figuran en registros ni trazas. Los suma C-20. **Hasta entonces, un trabajador caído no genera aviso.**
- Detección de datos cruzados entre agencias o de ofertas retiradas: necesita comprobaciones propias en la API.
- Cupos por agencia (C-18c), respaldos (C-21), ajuste con D08 (C-22b) y ensayo de carga (C-22c).
- Versión de ZEN, postergada, y retraso de réplica, porque no hay réplica.

## Capabilities

### New Capabilities

- `metricas-operativas`: qué se mide, con qué etiquetas y por cuánto tiempo se guarda.
- `tableros-operativos`: qué puede ver la guardia y cómo se accede.
- `alertas-operativas`: cuándo se avisa, a quién, con qué procedimiento y cómo se normaliza.

### Modified Capabilities

- `telemetria-privada`: la lista cerrada alcanza también a las métricas, sin identificadores de personas, ofertas ni comandos.
- `telemetria-tolerante`: el servicio sigue aunque fallen los componentes nuevos.

## Criterios de aceptación

1. Una demora provocada aparece en el tablero, dispara su alerta y se normaliza al quitarla, con los tiempos anotados.
2. Cada alerta se disparó y se normalizó al menos una vez.
3. Con el Collector detenido, la API sigue atendiendo y llega el aviso «Sin telemetría».
4. Los datos señuelo de C-03 no aparecen en Prometheus, Grafana ni en los avisos.
5. Toda métrica citada en una alerta o en un tablero existe.
6. Prometheus, Alertmanager y Grafana no son accesibles desde la web ni desde Internet.
7. El consumo de memoria de cada componente está limitado, medido y documentado.

## Impact

- **Código:** `infra/alertas/` e `infra/telemetria/`, zona de la ficha. Fuera de ella: `infra/compose.yml`, `infra/entregar.sh`, `infra/pruebas/integral.sh`, `infra/README.md` y, si Grafana o Prometheus necesitan volumen o clave, `infra/entrada/preparar.sh`.
- **Sin cambios** en la API, el trabajador, la web, el contrato ni la base. Sin migraciones.
- **Dependencias:** imágenes de Prometheus, Alertmanager y Grafana, aprobadas como herramientas en M9. Sus versiones van en `design.md`; se avisa a `m1`.
- **Memoria:** la telemetría actual usa unos 335 MB, con un tope de 896 MB. Lo que suman los tres componentes hay que medirlo.
- **Límite:** si se cae el servidor entero, nadie avisa, porque las alertas viven en él. Un control externo queda para la elección del servidor.
- **Governance:** ALTO. No se implementa sin aprobar esta propuesta y el diseño.

## Decisiones a aprobar

| # | Decisión | Propuesta |
|---|---|---|
| 1 | De dónde salen las métricas | De las trazas y los registros, en el Collector |
| 2 | Cola y trabajador detenido | En C-20, que ya tiene esa zona y es la ficha siguiente de `m6` |
| 3 | Canal de aviso, sin definir en la base de conocimiento | Receptor de prueba local; el canal real se configura cuando se elija, sin rehacer las alertas |
| 4 | Responsable y suplente de la guardia, sin definir | `(TBD)` visible en cada alerta. B92 no se cierra hasta completarlo |
| 5 | Maquetas de los tableros | Omitirlas: son paneles internos de Grafana, no pantallas del producto. Requiere pedido expreso, por la política del proyecto |
