# Coevo Inmobiliarias · Infraestructura R3

[Plan de entrega](../Backlog-MVP/Backlog-MVP-Coevo.md) · [Diagrama](Arquitectura.svg) · [Mermaid](Arquitectura.mmd) · [Datos del ensayo anterior](Resultados-laboratorio.json)

**Decisión recomendada.** Implementar primero las consultas puntuales y paginadas de R2. Mantener PostGIS como camino normal del mapa. Reservar Redis para necesidades compartidas entre réplicas que puedan demostrarse. La prueba en Docker identifica el costo de volver a consultar una base ya indexada cada vez que hay un acierto de caché.

Esta revisión complementa los contratos de R2. Se inspeccionó la copia de la revisión 21a9866. No se verificó la punta actual de GitHub ni se midió un entorno productivo. El laboratorio es autónomo y desechable. No se modificó la aplicación, sus credenciales, la base de Romero ni las políticas activas.

## 1. Qué existe y qué falta

| Evidencia | Implicación | Cambio propuesto |
| --- | --- | --- |
| [lib/tenants.ts, líneas 31–46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L31-L46) usa public_listings por agencia con no-store. | La lectura pide el conjunto completo. React cache no aporta aquí un almacén compartido de resultados entre réplicas. | Separar datos de marca, búsqueda y detalle en la API de R2. |
| [La ruta de detalle, líneas 14–15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L14-L15) busca una referencia con find. | Abrir una sola ficha depende de todas las publicaciones. | Resolver E04_02 con la clave única (agencia_id, referencia) que ya figura en el modelo R2. Evitar crear un índice equivalente duplicado. |
| [0004_place.sql, líneas 29–43](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L43) agrega JSON con descripción, fotos y otros campos. | Guardar el JSON entero en Redis trasladaría el sobrecosto y complicaría las bajas. | Página de tarjetas con campos públicos mínimos. Revisar el esquema de la respuesta antes de cambiarlo. |
| R2 incluye PostgreSQL, PostGIS, colas en trabajo, versiones e idempotencia, objetos privados, recuperación, Docker y ZEN. | Son decisiones de diseño. No se comprobó su despliegue. | Concretar límites, comprobaciones bajo carga, recuperación, degradación y alcance de caché. |

## 2. Arquitectura con degradación controlada

```mermaid
flowchart TB
    N["Navegador"] --> C["Clerk"]
    N --> LB["Balanceador y NGINX"]
    LB --> W["Next.js"]
    LB --> A["API modular + ZEN local"]
    W --> A
    A --> P["Conexiones limitadas · acceso al líder"]
    A --> O["Archivos privados y copias autorizadas"]
    A -.-> R["Redis opcional · datos reconstruibles"]
    T["Trabajador + ZEN local"] --> P
    P --> DB["PostgreSQL + PostGIS"]
    DB --- Q["Comandos, actividad y trabajos"]
    DB --> HA["Réplicas y recuperación por WAL"]
    A -.-> M["Métricas y trazas"]
    T -.-> M
```

Las líneas punteadas muestran dependencias que pueden degradarse sin impedir una operación independiente. El esquema es lógico. En producción conservar la propuesta R2 de entrada redundante, réplicas web y API en dominios separados y acceso SQL al líder. Hay que demostrar la tolerancia a fallas con la topología contratada. El Compose de ensayo sólo levanta la base, Redis y el ejecutor de las pruebas.

### Lecturas y escrituras

1. **Ficha o QR.** Resolver agencia activa y referencia por índice en el primario. La consulta distingue disponible, reservada, cerrada, oculta y retirada. Una referencia cerrada jamás se sustituye por otra oferta. Conservar no-store para información sujeta a baja y revalidar las imágenes en E04_03.
2. **Mapa y lista.** E04_01 acepta bbox, filtros, cursor y límite. Conservar el valor por defecto de 25 y máximo de 100 de R2. Aplicar la misma semántica comercial a ambos canales. Usar [ST_Intersects](https://postgis.net/docs/ST_Intersects.html) e índice GiST sobre la representación autorizada. No inferir el acceso real desde la geometría. Antes de evolucionar PaginaFicha a una proyección más pequeña, validar los consumidores y versionar el cambio si rompe compatibilidad.
3. **Escrituras.** Aprobar, reservar, ocultar, cerrar, revocar y marcar se resuelven en PostgreSQL con control de versión e idempotencia. Conservar comando, actividad y trabajo dentro de la transacción. Ante resultado incierto, consultar ET_01 antes de repetir. Mantener la validación de vigencia al compartir por E04_06.
4. **Trabajos.** El trabajador toma una concesión corta y registra el intento. Conservar la clave única de R2. Para paralelizar, evaluar [FOR UPDATE SKIP LOCKED](https://www.postgresql.org/docs/current/sql-select.html) exclusivamente al reclamar tareas. La adquisición debe ser atómica. Confirmar sólo si coinciden ID, agencia, estado e intento o token de concesión. Usar intentos como versión sólo si crece en cada adquisición y jamás se reinicia. Una tarea vencida y reclamada por otro proceso no puede ser completada por el anterior. Conciliar con el proveedor si el efecto externo es incierto. No prometer ejecución exactamente una vez.
5. **ZEN.** Conservar RN08, RN31 y RN33 embebidas. La versión del lote JDM es distinta de la versión comercial y de la generación de catálogo. Las decisiones siguen requiriendo los datos actuales, las aprobaciones y los límites de R2. No almacenar el resultado final como permiso para actuar.

## 3. Qué medimos

Dos agencias sintéticas con 12.000 puntos cada una. Misma máquina, procesos separados en Docker, Node 24.24.0, PostgreSQL 16.4, PostGIS 3.4.3 y Redis 8.10.2. Tiempos del proceso cliente, incluyendo transporte local y decodificación. Lecturas secuenciales con conexiones reutilizadas. No se incluyeron navegador, Clerk, API real, medios, renderizado ni red de usuarios.

### Detalle por referencia

| Camino | p50 / p95 en ms | JSON de un ejemplo |
| --- | --- | --- |
| Agregar 12.000 filas y buscar en memoria | 113,917 / 178,357 | 2.556.895 bytes |
| Consultar por agencia y referencia | 8,051 / 24,738 | 213 bytes |

25 pares medidos después de tres calentamientos. Las respuestas de detalle coinciden. El JSON se mide serializado en memoria sin comprimir y sólo contiene referencia, precio y resumen de prueba. No representa el tamaño real de las fichas de Romero. El orden en esta comparación fue agregado primero y referencia después. Se trata de una reproducción del patrón de acceso, no de una medición de la función real de Supabase.

### Mapa con 25 resultados como máximo

Valores de mediana / percentil 95 en milisegundos. En la segunda ronda se rotó el orden entre SQL, Redis A y Redis B. La primera ronda exploratoria está separada en [Resultados-laboratorio.json](Resultados-laboratorio.json). No mezclar las rondas, dado que el estado de datos y los tiempos de la máquina pueden cambiar.

| Ventana | Sólo PostGIS | Redis A | Redis B | Aciertos por variante |
| --- | --- | --- | --- | --- |
| Amplia repetida | 3,239 / 10,789 | 10,796 / 18,745 | 8,500 / 15,216 | 160 de 160 |
| Acotada repetida | 3,911 / 10,078 | 6,170 / 13,605 | 4,789 / 12,311 | 160 de 160 |
| Acotada distinta | 4,014 / 9,805 | 7,894 / 15,036 | 6,414 / 14,823 | 0 de 160 |

- **SQL.** Una consulta espacial sobre la tabla de ensayo y orden por ID.
- **A.** Leer la generación en SQL, consultar IDs en Redis y recuperar filas vigentes con validación espacial y de generación. En caso de falta se hace la consulta y se guardan IDs.
- **B.** Leer generación e IDs juntos desde Redis y verificar ambos en el mismo SELECT que devuelve las filas. Si ya cambiaron o difieren, descartar el resultado y repetir la consulta directa. En una falta, obtener generación y página desde la misma instantánea.
- **Resultado.** Las 480 consultas de la comparación final dieron las mismas filas en el mismo orden con las dos variantes. En los tres patrones la alternativa más rápida fue SQL directo en p50 y p95. Una tasa de aciertos del 100 % en las dos ventanas repetidas no compensó el viaje de red y la revalidación. La prueba no mide el ahorro de CPU a alta concurrencia ni la capacidad máxima del servicio.

## 4. Dónde incorporar Redis

| Módulo | Control principal | Uso de Redis |
| --- | --- | --- |
| E01 · Acceso | Clerk y API por agencia. Permisos y revocación vigentes. | Sin caché de sesiones o permisos. |
| E02 · Inventario | Conservar aprobación, referencia y versión en PostgreSQL. | Si se activa el mapa, incrementar su generación en el mismo cambio. |
| E03 · Ubicación | Geometría pública y filtros en PostGIS. | Sin polígonos ni coordenadas privadas. |
| E04 · Catálogo | Ficha puntual. Listado resumido, filtrado y paginado. | IDs candidatos sólo como experimento. No almacenar la respuesta pública completa. |
| E05 · Operaciones | Bloqueo y versión en SQL. Reservar o retirar nunca depende de Redis. | No guardar stock, cierres ni bloqueos definitivos. |
| E06 · Interesados | RN31 y RN33 con datos vigentes y marca única en SQL. | Sin permisos de contacto, teléfonos ni deduplicación definitiva. |
| E07 · Material | Objetos privados. Revalidar cada acceso a material revocable. | Contador de carga por agencia sólo si compiten varios procesos. |
| E08 · Panel | Hechos históricos en PostgreSQL y permisos de lectura actuales. | Evaluar agregados cerrados, sin importes privados, si el cálculo repetido es caro. |
| E09 · Portales | Trabajos persistidos y conciliación de efectos externos. | Posible contador de consumo por proveedor. La cola permanece en PostgreSQL. |
| ET · Plataforma | ZEN local con manifiesto, métricas, trazas y control de fallas. | Cliente acotado y apagable. No depender de Redis para cargar políticas. |

### Dos usos que conviene separar

**Contadores operativos por agencia.** Si varias réplicas necesitan compartir un presupuesto de trabajo caro, por ejemplo para procesar imágenes o importar lotes, usar contadores atómicos por agencia, operación y ventana con vencimiento. Definir límites por medición y comprobar comportamiento en el cambio de ventana. Si se agota el presupuesto, 429 y plazo de reintento. Si falta el contador y el límite es indispensable, pausar o devolver 503 a esa operación. Una alternativa local conservadora sólo sirve para límites aproximados y debe considerar todas las réplicas. Nunca bloquear una retirada o una baja por indisponibilidad del contador. Los límites contractuales, permisos y cobros necesitan control duradero.

**Caché de resultados reconstruibles.** Si E08 crece, probar primero una consulta o resumen persistido en PostgreSQL. Evaluar Redis para agregados históricos repetidos, con permisos revisados en cada lectura y sin datos individuales. Medir por separado el uso de datos, frecuencia de lectura y costo de invalidar. No compartir la misma política de expulsión con contadores que deban conservarse. En una instancia de caché descartable, configurar límite de memoria, margen de proceso y [expulsión LFU](https://redis.io/docs/latest/develop/reference/eviction/). Si hace falta preservar contadores, evaluar una instancia independiente sin expulsión y tratar explícitamente el rechazo de escritura.

### Contrato si se vuelve a probar la caché de mapa

- La clave de prueba sólo cubre agencia, versión del formato y ventana porque la página y el orden son constantes. En producción la clave debe incluir entorno, agencia verificada, versión del contrato, proyección pública, filtros canónicos completos, límites abiertos o cerrados, moneda, base, zona, bbox, orden, cursor y tamaño de página. No redondear una ventana cambiando su semántica. Limitar cardinalidad y tamaño. Evitar texto personal, identificadores de contacto y coordenadas privadas.
- La variante B guarda sólo IDs y generación. Añadir una generación específica de catálogo por agencia si se decide implementar. La versión general de agencia de R2 no garantiza cubrir cambios de oferta. Incrementar en la misma transacción para altas, retiros, reservas, cierres, reingresos, suspensiones, cambios de orden, precios, ubicación pública y permisos con efecto en resultados. Revisar contención de esa fila en agencias con mucha escritura. Ante restauración o retroceso de generación, descartar el espacio de claves anterior mediante una nueva época.
- Una lectura comprueba en el primario que la generación sigue vigente y que cada fila es elegible. Reconsultar si no coincide. Mantener la clave por tiempo limitado para recuperar memoria. El [TTL de cache-aside](https://redis.io/docs/latest/develop/use-cases/cache-aside/) no demuestra vigencia. No confiar sólo en invalidaciones de [Pub/Sub](https://redis.io/docs/latest/develop/pubsub/), que pueden perderse.
- El ensayo usó 90 s de vencimiento, 32 MiB de datos y 60 ms de espera de operación únicamente como parámetros de laboratorio. En producción medir el presupuesto de latencia, usar tiempos breves, circuito de bypass, concurrencia acotada, vencimientos dispersos y una sola recarga simultánea por clave. Evitar una cola de peticiones atrasadas del cliente. La desconexión no debe provocar una avalancha de reintentos.
- Si se justifica disponibilidad adicional de Redis, considerar un servicio administrado con conmutación y ensayar una restauración en frío. La [replicación asíncrona](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/) no garantiza conservar cada escritura. No basar reservas o idempotencia definitiva en la existencia de una clave.


## 5. Protección ante saturación

**Presupuesto de conexiones.** Calcular el máximo con réplicas de despliegue simultáneas, API, trabajadores y tareas de mantenimiento. La suma de réplicas pico por conexiones máximas de cada servicio debe quedar dentro de las conexiones disponibles tras reservar administración, monitorización y otros clientes. Ejemplo ilustrativo con 80 disponibles para aplicaciones, 4 réplicas de API por 12, 3 trabajadores por 6 y 4 conexiones auxiliares. El pico previsto es 70. Quedan 10 de margen. No usar estas cifras para contratar sin medir.

**Pool.** Empezar con límites del cliente y un plazo para adquirir conexión. Evaluar PgBouncer cuando las réplicas o el aumento de conexiones lo requieran. Si se elige agrupación por transacción, [comprobar compatibilidad de las funciones de sesión](https://www.pgbouncer.org/features.html) y que todo contexto por agencia se fije dentro de la transacción. Probar reutilización de conexiones entre agencias antes de cualquier habilitación real.

**Aislar carga.** Separar el cupo de consultas de mapa del de escrituras y trabajos pesados. Reservar capacidad para ocultar, retirar y dar de baja. En la web, cancelar búsquedas desplazadas por un nuevo movimiento y no pintar respuestas anteriores. Proporcionar una lista paginada si el proveedor de mapa falla. Si el estado de la base es incierto, interrumpir la oferta. Limitar también el volumen por respuesta de fotos y fichas.

**Operación.** Definir antes del piloto responsables, carga prevista, umbrales y acciones. Medir p50, p95, p99 y errores por operación, tiempo de espera de conexión, solicitudes en curso, filas leídas, CPU, memoria, bytes y consultas lentas. Añadir edad del trabajo más antiguo, intentos, pérdidas de concesión, diferencias de versión ZEN y última copia restaurada. Si se activa Redis, separar aciertos, fallos, rechazos, expulsiones, tiempo de espera y carga desviada al SQL. Evitar datos de clientes y etiquetas de cardinalidad ilimitada. Separar vida del proceso, capacidad de recibir tráfico y disponibilidad de funciones opcionales.

## 6. Prioridades del estudio original

Las referencias de esta tabla explican el alcance anterior. Para ejecutar, consultar la [asignación R3](../Backlog-MVP/Backlog-MVP-Coevo.md) y los [19 incrementos](../Backlog-MVP/Incrementos-R3.csv). Las pruebas obligatorias de la fase distribuida tienen prioridad P0 dentro de esa fase.

| Prioridad | Referencia R2 | Acción | Cómo se acepta |
| --- | --- | --- | --- |
| P0 | B01–B09 | Contener los ocho críticos antes de ampliar tráfico. | Repetir precio, muestra, cierres, visibilidad y ubicación. Adjuntar evidencia a B09. |
| P0 | B11, B12, B33 | Consultar una ficha por agencia y referencia. Evitar descargar el catálogo para resolver su estado. | Una consulta acotada. Probar 404 para oculta, 410 para retirada y antecedente mínimo para cierre o reserva. |
| P0 | B34, B35 | Filtrar en PostGIS sobre geometría pública. Paginar con orden estable, cursor y límite. | Comparar mapa y lista, dos agencias de tamaños distintos y planes con EXPLAIN (ANALYZE, BUFFERS) en ensayo. |
| P0 | B11, B55 | Fijar máximos de conexiones, concurrencia y espera por servicio. Reservar capacidad para escrituras y bajas. | Saturar lecturas de una agencia. Otra puede consultar y retirar ofertas sin agotar el pool. |
| P0 | B48, B55 | Recuperar trabajos tras una caída con una concesión identificable por intento. | Simular dos trabajadores. El que pierde la concesión no puede confirmar sobre el nuevo. No duplicar efectos. |
| P0 | B54, B57, B59 | Instrumentar rutas y restaurar una copia aislada de datos, archivos y lote de ZEN. | Conciliar por agencia y verificar permisos, referencias y versión JDM antes del piloto. |
| P1 | B66, B70 | Medir la carga de catálogo, edición y alertas a concurrencia realista. Ensayar caché fría y desconexión. | Comparar p95, p99, errores, CPU de base, saturación, costo y consistencia con y sin Redis. |
| P1 | B67–B74 | Distribuir réplicas y probar conmutación, pérdida de host, vuelta atrás y guardia. | Sólo avanzar por grupos tras aprobar los objetivos y conciliar comandos inciertos. |
| P2 | Si B66 lo justifica | Activar Redis por función y agencia. Separar contadores operativos de la caché expulsable. | Con rentabilidad demostrada, reversión probada y ninguna mezcla de agencias ni resultado obsoleto. |

La planificación R3 asigna horas a B83–B101 además de los trabajos anteriores. Se mantienen como estimaciones pendientes de aceptación. D08 cubre continuidad y D17 registra el permiso de piloto. D11 define demanda y recursos y D18 registra el permiso de tráfico. D12 sigue regulando las políticas de ZEN.

### Pruebas y salida

| Escenario | Evidencia obtenida | Falta antes de producción |
| --- | --- | --- |
| Dos agencias con la misma referencia | Dos resultados de precios distintos y bajas separadas en el laboratorio. | Sesiones de Clerk, asignaciones, archivos, políticas y conexiones reutilizadas en la aplicación. |
| Cambio de inventario | Se forzó un cambio después de leer la clave y antes de recuperar filas. Ambas variantes descartaron la versión anterior. | Ejecutar varios clientes reales, escrituras simultáneas, cambios de reglas, revocaciones y conmutación. |
| Entrada inválida o vencida | A descartó texto malformado y repobló tras vencer. | Probar duplicados, valores válidos pero incompletos, lista vacía, presión de memoria y claves de alta cardinalidad. |
| Redis detenido y reinicio vacío | El ejecutor A inició sin Redis, devolvió SQL directo y al reiniciar pasó de falta a acierto. | Cortar una conexión activa, probar ráfagas de reconexión, tráfico pico y límites del pool. |
| Base detenida con caché caliente | B intentó revalidar, obtuvo error de conexión y no entregó ofertas. | Verificar 503 real, recuperación del primario y conciliación. El laboratorio no implementa HTTP. |
| Pérdida de un host, archivos o región | Sin comprobar. | Ensayar los objetivos de R2. Redis no sustituye réplicas, copias, WAL ni restauración. |

**Criterio propuesto para invertir en caché.** Acordar el pico antes de comparar. Ejecutar una mezcla de lecturas, bajas y cambios con las mismas entradas para ambas rutas, a carga normal, pico y caída de Redis. Hacer varias repeticiones y observar latencia, errores y CPU por solicitud. Como umbral inicial de discusión, exigir al menos 20 % de mejora repetible en p95 o CPU de base por solicitud, sin empeorar el otro indicador de manera material, sin cruzar agencias ni exponer ofertas no vigentes. Comparar el ahorro neto con el costo del servicio, operación y guardia. Desactivar por función si no se sostiene. El umbral es una propuesta, no un compromiso de Romero.

**Qué conservar de R2.** Objetivos pendientes de aprobación de recuperación del servicio de aplicación en menos de 60 s tras perder una réplica, conmutación SQL en hasta 5 min y cero pérdida de transacciones confirmadas sólo bajo los supuestos de sincronía y aislamiento de R2. Para desastre de base se discutían 15 min máximos de pérdida y 4 h máximas de recuperación. El almacén de objetos requiere objetivos propios y prueba conjunta de integridad. Estas metas no se validaron en este laboratorio.

## 7. Referencias de la revisión

- Proyecto Coevo en GitHub, revisión [21a9866](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730).
- Informes previos del mismo espacio de trabajo, Revision-ZEN/Analisis-funcional-BPMN/Arquitectura-objetivo.md, Especificacion-funcional/api/Contratos.md, datos/Modelo.md, ZEN/Politicas.md y Backlog-MVP/Backlog-MVP-Coevo.csv.
- Referencias oficiales sobre [cache-aside](https://redis.io/docs/latest/develop/use-cases/cache-aside/), [expulsión](https://redis.io/docs/latest/develop/reference/eviction/), [PostGIS](https://postgis.net/docs/ST_Intersects.html), [PostgreSQL](https://www.postgresql.org/docs/current/sql-select.html) y [PgBouncer](https://www.pgbouncer.org/features.html).
