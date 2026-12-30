# Design

Gobernanza ALTO: se programa recién con la propuesta aprobada. El motivo está en [proposal.md](proposal.md).

## Context

| Hecho | Cómo se sabe |
|---|---|
| La cola elige la tarea lista más antigua de cualquier inmobiliaria | `proximo_trabajo()`, migración `0003`: `ORDER BY disponible_en, agencia_id, id LIMIT 1` |
| Hay un trabajador, con una conexión, y atiende de a una | `apps/worker/inmorural_worker/__main__.py` |
| El reparto quedó para C-18, y C-18c cubrió solo los pedidos a la API | [Diseño de C-05](../archive/2026-12-27-c-05-job-queue/design.md), «Risks»; [diseño de C-18c](../c-18c-agency-limits/design.md) |
| Preparar una copia lleva 0,05 s con 3 MP, 0,19 s con 12 MP y 0,72 s con 48 MP | Medido el 2026-12-30 en este equipo con JPEG inventados, sin el almacén ni la base |
| El adaptador del almacén hace tres intentos por llamada | Contadas las conexiones el 2026-12-30, contra un servidor que las corta |
| El plazo de una tarea es de 120 s, con cinco intentos | `cola/__init__.py`, «a confirmar con D02 y D08» |
| No hay una medida de cuánto espera una tarea lista | `infra/telemetria/collector.yaml` y [alertas](../../../infra/alertas/README.md#qué-no-avisa-todavía) |

Con esos tiempos, 300 fotos de 12 MP demoran a B cerca de un minuto, y 300 de 48 MP, más de tres. Es una estimación: suma solo el cálculo, sin el almacén. La espera crece con lo que A acumule, por ejemplo tras una detención del trabajador.

### Qué está probado y qué falta

| Criterio de B93 | Ya cubierto | Lo que suma esta ficha |
|---|---|---|
| Pausar un consumidor y retomar al vencer | C-05, C-11a y C-20: el intento viejo no confirma, con el plazo vencido a mano | El proceso real congelado más de 120 s, con cola acumulada y dos inmobiliarias |
| Respuesta incierta del almacén y revocación | C-20 con un almacén simulado; C-11a revoca durante el proceso | La respuesta perdida con el almacén real, en la copia y en el original, y una escritura posterior a la revocación |
| Cupos, bajas de A, lectura de B, 429 y 503 | C-18c con los lugares ocupados a propósito; C-18b con visitas y sin fotos | Todo junto, con cargas reales de fotos y la cola llena |

## Goals / Non-Goals

**Goals:** que la espera de una inmobiliaria no dependa de lo que acumule otra; medir contra límites aprobados; un ensayo repetible.

**Non-Goals:** más trabajadores o tareas en paralelo; prioridades por inmobiliaria; cambiar plazos o cupos; una alerta por tareas demoradas.

## Decisions

### 1. Turnos por vuelta · cambia lo aprobado en C-05

Una función nueva, `proximo_trabajo(ultima uuid)`, devuelve la tarea lista más antigua de la inmobiliaria **siguiente** a la última atendida, en orden de identificador, y al llegar al final vuelve a empezar. El trabajador recuerda la última en memoria.

| Opción | Por qué sí o por qué no |
|---|---|
| **Vuelta por identificador (recomendada)** | Justa con cualquier cantidad de inmobiliarias. Devuelve lo mismo que hoy, dos identificadores, y no guarda nada en la base |
| Evitar solo la última atendida | Con tres inmobiliarias, dos cargadas se alternan y la tercera espera |
| Devolver una tarea por inmobiliaria y que elija el trabajador | También es justa, pero le muestra más de lo que necesita |
| Un trabajador por inmobiliaria | Suma procesos, memoria y conexiones por cada una |

- La última avanza siempre que se encuentra una tarea, aunque falle, esté agotada o la tome otro. Si no, una inmobiliaria con fallas retendría el turno.
- Al reiniciarse, la vuelta empieza de nuevo: solo cambia quién va primero.
- La función conserva los resguardos de la actual: solo lee, es de `inmorural_funciones` y solo la puede usar el trabajador.
- `atender_la_siguiente` sigue funcionando sin indicar la última: la usan las pruebas y la integral.
- Hoy, si encuentra una tarea agotada o que otro tomó, el trabajador espera 5 s como si no hubiera ninguna. Pasa a buscar enseguida la siguiente: si no, las agotadas de A demoran a B.

No interrumpe una tarea en curso: B espera como máximo la de A que ya empezó.

### 2. Repetir la copia es la conciliación

B93 pide conciliar antes de repetir una respuesta incierta. Para la copia, la recomendación es **no agregar otro paso**:

- La clave del objeto es fija por foto, y el contenido sale siempre del mismo original. Escribirla dos veces deja un solo objeto.
- La copia no vale por estar en el almacén, sino cuando la base la registra, en la misma transacción que cierra la tarea y con el intento vigente.
- La alternativa, consultar el almacén antes de repetir, suma un pedido y no cambia el resultado.

Con el original, la API responde 503 sin registrar nada. Repetir con la misma clave registra una sola foto, y el objeto suelto queda entre los huérfanos. Las pruebas tienen que demostrar las dos cosas. Si alguna falla, se frena y se consulta.

### 3. Pruebas de cada PR y ensayo aparte

- **En cada PR:** los turnos, la respuesta perdida y la escritura tardía. No dependen de la velocidad del equipo. El plazo se vence cambiando la hora en la base, como en las pruebas actuales.
- **A mano:** el ensayo con tiempos. No corre en cada PR, porque su resultado depende del equipo.

### 4. Perder solo la respuesta

Un intermediario de la prueba reenvía los bytes al almacén real y corta la conexión después de que este contesta. No modifica nada, para no invalidar la firma del pedido. Se conecta con `INMORURAL_ALMACEN_URL`, que ya existe. El adaptador hace tres intentos por su cuenta, así que corta todos hasta que la prueba lo libera.

También puede retener una respuesta. Así el ensayo congela al trabajador con una foto en curso: una dura menos de un segundo, y acertarle por tiempo no es confiable.

### 5. El ensayo

Un script en `apps/api/pruebas/carga/`, que reutiliza la base descartable, las medidas y los visitantes de `ensayo_de_carga.py` (C-18b). Levanta la API y el trabajador como procesos aparte, contra el almacén de Compose.

| Etapa | Duración | Qué pasa |
|---|---|---|
| Referencia | 1 min | Uso normal de las dos |
| Saturación | 2 min | Empieza con 200 fotos de A ya en la cola, subidas con el trabajador detenido. A sube otras 100, navega y retira una oferta cada 5 s. B navega, guarda y sube 30, repartidas en la etapa |
| Trabajador congelado | 2 min 30 s | Se congela con una foto de A en curso. Al minuto arranca otro, y el primero despierta después de los 120 s |
| Respuesta perdida | 1 min | El almacén guarda y su respuesta no llega |
| Vaciado | hasta 10 min | Se espera a que no quede ninguna tarea |

- Las 200 fotos previas hacen falta: el trabajador procesa casi al ritmo en que A sube, y sin ellas la cola podría no llenarse.
- Para comparar con el orden actual, en la base descartable la función nueva se reemplaza por una que llama a la anterior.
- Tarda más de un minuto porque el plazo real de una tarea es de 120 s, y acortarlo sería probar otra cosa.
- El usuario del trabajador admite dos conexiones: hay que detener el de Compose, como hace la integral.
- La espera de cada foto se mide consultando la base cada segundo.
- NGINX queda afuera: lo cubre la integral.

## Ficha de carga D02

La decisión es de `m7`, según `CHANGES.md`. **Son límites para este ensayo, no objetivos de producción.** La demora, los errores, los usuarios y el plazo ya estaban como provisorios en la [base de conocimiento](../../../knowledge-base/13_infraestructura_y_operacion.md#objetivos-de-velocidad-y-carga) y en la [ficha D02](../../../infra/alertas/ficha-carga-D02.csv). Los de bajas, fotos, cola, memoria y conexiones son nuevos.

| Medida | Límite propuesto |
|---|---|
| Lecturas y guardados de la API, percentil 95 | 800 ms y 1,5 s |
| Errores de B, contando los 429 | menos del 1 % |
| Usuarios | 2 inmobiliarias y 20 usuarios, 10 en cada una |
| Bajas de A mientras satura | percentil 95 hasta 1,5 s, ninguna más de 3 s y ninguna rechazada |
| Foto de B lista, con un trabajador en marcha | hasta 20 s |
| Cola vacía después de volver el trabajador y el almacén | hasta 10 min |
| Plazo, intentos y esperas de una tarea | los actuales: 120 s, 5 intentos y 30 s, 2, 10 y 30 min |
| Memoria máxima de la API y del trabajador | hasta 1 GB cada proceso, y ninguno termina solo |
| Pedidos de B rechazados por falta de conexión | ninguno |

- **Datos:** inventados. 20.000 ofertas en A y 100 en B, con ubicaciones al azar; 396 fotos de 12 MP y cerca de 1 MB.
- **Subir una foto** se informa aparte: espera el análisis, de a una, con un plazo propio de 10 s. Los 1,5 s son para los demás guardados.
- **Cupos:** los de C-18c. Los 429 de A son lo esperado y se cuentan aparte. Los 5xx cuentan como falla en las dos, salvo en la etapa sin respuesta del almacén.
- **Procesador:** se anota sin límite, porque el servidor no está elegido.
- **No se mide acá:** la ficha en un teléfono con 4G.
- **Queda pendiente en la ficha D02:** canal de avisos, responsable y acta. `Definitiva/07-Arquitectura.md` pide informar como pendiente lo que no los tenga.

## Risks / Trade-offs

- [La fila D02 de `CHANGES.md` incluye el proveedor de fotos] → Sigue sin elegir. No frena programar ni medir, pero la ficha no se cierra sin esa decisión. El ensayo usa Garage, no el proveedor.
- [El equipo tiene 2,2 GB libres] → Las fotos ocupan cerca de 1 GB, contando copias, y se borran al terminar. Conviene liberar unos 5 GB antes de verificar.
- [El resultado es del equipo de `m7`] → Se anota el entorno. Falta repetirlo en el servidor definitivo.
- [Una medida no cumple] → Se frena y se consulta. No se cambia el límite para que pase.
- [Con muchas tareas listas, buscar tarda más] → Medido con 20.000 listas: unos 10 ms. No hace falta un índice.
- [Un almacén muy lento puede agotar el plazo de una tarea] → Con sus tres intentos, cada llamada puede esperar cerca de 54 s, y una foto necesita tres llamadas. El intento vencido no confirma y se repite. El ensayo cuenta cuántos vencen; cambiar esos tiempos queda para quien ajuste D08.
- [Nadie avisa si una tarea lista espera demasiado con la cola en marcha] → Ya figuraba sin ficha asignada. Se propone sumarla a C-22b, con lo que mida este ensayo.

- [El equipo no alcanza para medir tiempos] → Pasó el 2026-12-30: 225 MB de memoria libres y el disco al 99 %. El informe anota cuánto esperó el equipo por procesador, memoria y disco. Los límites no cambiaron: repetido el mismo día con el equipo libre, se cumplen todos.

## Migration Plan

1. La migración solo agrega la función. La anterior queda, porque durante una entrega conviven dos versiones del trabajador.
2. Para volver atrás se usa la versión anterior, sin tocar la base.
3. Quitar la función vieja queda para una entrega posterior.

## Después de la revisión del PR 61

- El ensayo exige que sus etapas ocurran. No son límites de D02: comprueban que se probó algo.
- Aviso `TareaDemorada`: el trabajador anota la espera al tomar la tarea. Se descartó una métrica leída de la base, porque pide otra función y una migración. Límite provisorio de 5 minutos, a confirmar con D08. Se deja de tener como fuera de alcance.

## UI Mockups

- Decision: no (no UI), 2026-12-30

## Aprobación

Propuesta aprobada por `m7` el 2026-12-30, con sus tres puntos: el cambio de la cola fuera de la zona (decisión 1), repetir como conciliación (decisión 2) y los límites de D02.
