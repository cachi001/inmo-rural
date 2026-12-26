# Condiciones de operación y aceptación · R3

[Especificaciones](LEEME.md) · [Plan por sprint](../Backlog-MVP/Backlog-MVP-Coevo.md) · [Evidencia de arquitectura](../Infraestructura/Arquitectura-R3.md) · [Pruebas](Pruebas-de-integracion.csv)

**Resultado esperado para Romero.** Una búsqueda pesada o el procesamiento de imágenes pueden demorarse. La persona responsable debe poder retirar una oferta. Un QR antiguo, un enlace enviado o una caché caliente nunca autorizan publicar una versión anterior. Ante incertidumbre sobre vigencia, la consulta se interrumpe hasta poder verificarla.

## Qué verifica cada módulo

Los documentos E01 a E09 y ET detallan permisos, efectos y contratos. Los trabajos que inciden en varios módulos se cobran una sola vez. La columna de impacto resume las dependencias funcionales que se suman a las de ejecución.

| Módulo | Resultado observable | Respuesta si algo falla |
| --- | --- | --- |
| [E01](modulos/E01.md) · Agencias, usuarios y permisos | Una cuenta revocada pierde acceso aunque otra agencia use el mismo slug de oferta. El límite de la agencia A no agota el cupo de B. | Si no se acredita la sesión o la membresía, denegar. No persistir permisos en Redis. Probar PgBouncer únicamente tras D13. |
| [E02](modulos/E02.md) · Inventario y publicación | Si se elige caché de catálogo, incrementar la generación dentro de cada transacción que modifica resultados. Una publicación fallida no crea ningún trabajo. | La falta de ZEN impide aprobar o mostrar. Ocultar y retirar conservan sus otras precondiciones y su propia capacidad de escritura. |
| [E03](modulos/E03.md) · Ubicación y lotes | Probar geometría nula y bordes de ventana. Las opciones sin punto visible quedan fuera de la ventana. Conservar el significado del recuento sin_punto. | Si falla el proveedor de mapa, ofrecer la lista paginada con alcance explícito. Nunca sustituir un punto público ausente por un punto privado. |
| [E04](modulos/E04.md) · Catálogo y respuesta comercial | Medir bytes, filas, tiempos, espera de conexión y costo de cada plan. Registrar referencia, retiro y último movimiento visible. No cachear el HTML de fichas revocables. | Si la caché opcional falla, limitar concurrencia y consultar SQL. Si no se acredita vigencia, detener difusión. Una retirada devuelve 410 neutro y una oferta oculta, 404. |
| [E05](modulos/E05.md) · Disponibilidad y operaciones | Las escrituras tienen capacidad independiente de las búsquedas. Si se habilitara una caché, retirar o reservar debe invalidar la generación sincrónicamente en SQL. | Si no se sabe si la escritura terminó, consultar ET_01 antes de reintentar. Ninguna clave de Redis confirma una reserva o un cierre. |
| [E06](modulos/E06.md) · Interesados y seguimiento | Una marca humana produce un solo efecto aunque el proceso se reinicie. La lectura de avisos nunca inserta pendientes. La bandeja de trabajo no envía mensajes. | Una baja pausa las búsquedas y anula pendientes sin esperar ZEN. Al fallar la clasificación, reintentar con límite y llevar a revisión. |
| [E07](modulos/E07.md) · Contenido y archivos | Si el archivo todavía no está listo no aporta fotoApta a RN08. Sólo se permite entregar copias autorizadas. La CDN opcional se limita a estáticos inmutables. | Una revocación interrumpe futuras descargas. Si el contador de carga estricta falla, suspender la carga costosa sin impedir revocaciones. |
| [E08](modulos/E08.md) · Panel de control | El resumen histórico de período cerrado puede evaluarse como única opción de caché B101 si cumple D16. Verificar acceso en cada lectura y evitar importes privados. | Una caída del exportador no inventa actividad ni bloquea retiros. Posponer cálculos no esenciales si se agota la capacidad. |
| [E09](modulos/E09.md) · Operación asistida y portales | Una llamada a un portal de resultado desconocido requiere conciliación antes de repetir. Al reintentar una carga interrumpida volver a verificar permiso y versión. | Con contador aproximado degradar a límites conservadores. Si el límite externo es obligatorio, pausar únicamente esa tarea y conservar su estado. |
| [ET](modulos/ET.md) · Coordinación de decisiones y tolerancia a fallas | Controlar recuperación de datos, imágenes y decisiones. Medir disponibilidad por ruta, p95, p99, saturación del pool y edad del pendiente más antiguo. | Si no se puede demostrar un único escritor, detener mutaciones. Aplicar el procedimiento de conciliación antes de reanudar. |

## Requisitos compartidos

| Área | Comportamiento y condición de aceptación | Trabajo que demuestra el resultado |
| --- | --- | --- |
| Entrega | Docker separa NGINX, Next.js, API modular y trabajador. PostgreSQL con PostGIS queda en red privada. La integración continua comprueba contrato, migración, políticas y artefactos antes de promover. Un fallo conserva la versión estable. | B10–B13, B83, B85, B71 |
| Agencia | Clerk acredita identidad. La API vuelve a evaluar agencia y membresía por acción. Una conexión reutilizada no hereda contexto. No persistir sesión, permiso o decisión final en Redis. | B14–B17, B84, B98 si corresponde |
| Conexiones | Calcular la suma de réplicas simultáneas por máximo del cliente más los procesos auxiliares. Debe caber en las conexiones disponibles después de reservar administración y monitoreo. Limitar espera de adquisición y concurrencia. Repetir durante despliegue y al perder un host. | B84, B91, B97 |
| Ficha | E04_02 resuelve agencia y referencia en el primario con su clave única. Sin descargar la cartera completa. Distinguir 404 para oculta, 410 para retirada y antecedente mínimo cuando corresponda. Revalidar copia en E04_03 y ficha al compartir en E04_06. Mantener no-store para lo revocable. | B33, B36, B38, B89 |
| Mapa | E04_01 comparte filtros y orden de catálogo con la lista. Usar ventana, geometría pública, GiST y cursor estable. Página de 25 por defecto y 100 como máximo. Cancelar consultas superadas, descartar llegadas tardías y ofrecer lista si falla el proveedor. | B22–B25, B34–B35, B90 |
| Escritura | Una misma transacción controla revisión, comando idempotente, actividad y tarea pendiente. Si se pierde la respuesta, consultar ET_01 antes de repetir. La disponibilidad, la reserva y el permiso salen de la base vigente. | B29–B32, B48, B55, B87 |
| Objetos | Original y copia por agencia y revisión en almacenamiento privado compatible con S3. Registrar recepción antes de procesar. Revalidar permisos al confirmar y al descargar. No contar una imagen pendiente para RN08. Restaurar base, versiones y derechos en conjunto. | B26–B27, B54, B86, B88, B94 |
| Cola | La tabla trabajo actúa como bandeja transaccional. Reclamar de forma atómica con vencimiento y número de intento creciente. El intento anterior pierde su facultad de completar. Aplicar espera progresiva con dispersión, límite de intentos y revisión humana de efectos inciertos. Validar en ensayo estos límites por clase. | B48, B53, B87, B93 |
| ZEN | Cargar el mismo lote versionado en API y trabajador. RN08 evalúa faltantes. RN31 y RN33 clasifican coincidencias y novedades. Revalidar hechos actuales antes de actuar. La falla del motor bloquea la acción dependiente y permite retiro y baja. | B75–B82, B94 |
| Saturación | Aislar cupos de mapa, lectura, importación, derivados y escrituras. Conservar margen para bajas y retiros. Responder 429 si se agota la cuota, con Retry-After si procede. Devolver 503 si falta una dependencia indispensable. No disimular indisponibilidad con una lista vacía. | B84–B85, B91–B93, B100 si corresponde |
| Observación | Correlacionar ruta, SQL, versión de política e intento mediante identificadores técnicos. Medir p50, p95, p99, errores, CPU, espera de pool, filas y bytes, edad de cola, reintentos, pérdida de concesiones y última restauración. Mantener búfer acotado si falla el colector. Evitar teléfonos, texto personal, tokens, ubicación privada y etiquetas de cardinalidad ilimitada. | OpenTelemetry B85, Prometheus y Grafana B92, Loki B96 |

**Configuración por aprobar.** D02 delimita el ensayo y las acciones autorizadas. Antes de B93, el responsable técnico documenta la carga de ensayo, cupos, vencimientos, umbrales por ruta, canal de alerta y responsable. Sin esos datos, el informe de carga queda pendiente. D11 fija la demanda distribuida para B66 y B95. Los valores del laboratorio sintético no son parámetros de producción.

## Qué se agrega al alcance anterior

| ID | Sprint | P | Titular | Impacta a | Pruebas | Adición sobre R2 |
| --- | --- | --- | --- | --- | --- | --- |
| B83 | S04 | P0 | ET | E01, E02, ET | PR33 | B10 arranca Docker. Aquí se automatizan la promoción, las pruebas y el retorno. |
| B84 | S04 | P0 | ET | E01, E03, E04, E05, E09, ET | PR34, PR43 | Amplía la separación de API de B11 con presupuesto de conexiones. No instala PgBouncer. |
| B85 | S04 | P0 | ET | E01, E04, E08, ET | PR35 | B55 ensaya fallas. Aquí se implementa la instrumentación que permite observarlas. |
| B86 | S09 | P0 | E07 | E07, ET | PR36 | B26 y B27 cubren la experiencia y autorización. El incremento es el adaptador y la conciliación de objetos. |
| B87 | S09 | P0 | ET | E02, E05, E06, E07, E09, ET | PR37, PR38 | B48 prueba una marca comercial. Se construye una sola infraestructura reutilizable, sin segundo intermediario de mensajes. |
| B88 | S09 | P1 | E07 | E07, ET | PR39 | Amplía el trabajo asincrónico de archivos. No incluye generación de video. |
| B89 | S13 | P0 | E04 | E02, E03, E04, ET | PR40 | B33 ya estima la ficha. Se agrega la optimización de ruta y la prueba de crecimiento. |
| B90 | S13 | P0 | E04 | E03, E04, ET | PR41, PR42 | B34 y B35 implementan filtros y mapa. Este trabajo mide consultas, índices, cursor y cancelación. |
| B91 | S13 | P0 | ET | E01, E02, E03, E04, E05, E06, E09, ET | PR43 | Se agregan límites locales y prueba de convivencia. Los contadores compartidos de Redis son otra opción. |
| B92 | S20 | P0 | ET | E06, E08, ET | PR44 | Distingue la instalación de paneles y alertas de la captura inicial B85 y del ensayo B55. |
| B93 | S20 | P0 | ET | E05, E06, E09, ET | PR38, PR45 | B48 trata el aviso individual. Aquí se comprueban competencia, recuperación y reparto entre clases de tarea. |
| B94 | S20 | P0 | ET | E02, E05, E06, E07, E09, ET | PR46 | Se reutiliza la restauración B54 y se agrega la conciliación de políticas y efectos pendientes. |
| B95 | S24 | P1 | ET | E04, E08, ET | PR47 | B66 releva demanda. B95 compara alternativas con la aplicación y carga objetivo. El laboratorio sintético no reemplaza esta prueba. |
| B96 | S24 | P1 | ET | E08, ET | PR35 | Agrega búsqueda centralizada sobre las señales ya producidas en B85 y B92. |
| B97 | S25 | P0 | ET | ET | PR48 | B67 distribuye servicios. Se agregan las comprobaciones de presupuesto y drenaje simultáneo. |
| B98 | S30 | P2 | ET | E01, ET | PR34 | Condicionado a saturación demostrada. El pool local de B84 sigue siendo necesario. |
| B99 | S30 | P2 | E07 | E04, E07, ET | PR49 | Sólo si transferencia y latencia lo justifican. No reemplaza el almacenamiento privado. |
| B100 | S31 | P2 | ET | E07, E09, ET | PR50 | Independiente de la caché. Se activa sólo cuando varias réplicas necesitan coordinar capacidad. |
| B101 | S31 | P2 | ET | E02, E04, E05, E08, ET | PR51, PR52 | Se estima una sola función elegida con evidencia. Una segunda función requiere otra estimación. |

Las pruebas PR33 a PR52 son propuestas. Para PR34, PR35 y PR38 se registra una ejecución por etapa aplicable. Por ejemplo, probar el cliente limitado en B84 y repetir PR34 si se activa PgBouncer. Los criterios de la [API](api/Contratos.md) y el [modelo de datos](datos/Modelo.md) se leen junto con esta matriz. Una prueba de extremo a extremo puede requerir operaciones que se materializan en un sprint posterior. Probar primero el componente aislado y repetir la integración en B57 y B72.

## Qué habilita el paso siguiente

| Momento | Evidencia exigida | Si falta |
| --- | --- | --- |
| B09 · S02 | Probar B01–B08 y adjuntar resultado de los ocho hallazgos. | No ampliar el tráfico ni dar por saneadas las muestras. |
| B54, B55 y B94 · S19–20 | Restaurar datos y objetos, conciliar intentos y manifiesto JDM. Documentar último punto válido y tiempo, comparar referencias, precios, archivos y permisos por agencia. Verificar alertas en saturación. | Aislar el entorno y mantener cerrado el piloto. |
| B57, B59, D17 y B61 · S21–22 | Repetir pruebas sobre la última versión. Resolver D04, D06 y D12 con Romero. Verificar D08, responsable y reversión. Tras B59, adjuntar autorización de piloto. | Continuar sólo con datos de ensayo. |
| B63–B64 · S23 | Comparar 12 casos, cuatro por tipo, con criterios de exactitud y tiempos acordados en D10. Revisar costos y valor con Romero. | Corregir o detener. B64 y D11 son necesarios para iniciar B66. |
| B67–B70 y B97 · S25–27 | Probar pérdida de host con capacidad restante, conmutación con único escritor, recuperación de base y objetos, y saturación bajo la carga prevista. | Corregir capacidad o topología y repetir antes de habilitar grupos. |
| B71–B74 · S27–29 | Ensayar migración y vuelta. Tras B72, D18 registra el permiso de tráfico. B73 habilita por grupos. B74 observa dos semanas antes de ampliar. | Conservar el tráfico anterior o volver al grupo estable. |

**Metas a validar.** Recuperar la atención de solicitudes nuevas en menos de 60 s tras perder una réplica de aplicación con capacidad suficiente. Conmutar la base en hasta 5 min sin perder transacciones confirmadas ante la pérdida de un nodo, sujeto a sincronía estricta y aislamiento del escritor anterior. Suspender escrituras si no se puede asegurar un único líder. Ante desastre de base se proponen como máximos 15 min de datos perdidos y 4 h para restituir el servicio. Acordar aparte las metas de los objetos y verificar su integridad cruzada. Ninguna cifra representa un acuerdo de nivel de servicio vigente.

## Criterios independientes para invertir

| Decisión | Trabajo | Cuándo aprobar | Prueba de vuelta o fallo |
| --- | --- | --- | --- |
| D13 | B98 · Evaluar y habilitar PgBouncer si hay presión | B95 y B70 demuestran presión persistente del pool. Aprobar costo, compatibilidad y prueba por agencia. | Retirar el intermediario y medir recuperación. Rechazar si hay acceso cruzado, esperas peores o pérdida de trazabilidad. |
| D14 | B99 · Distribuir recursos públicos inmutables por CDN | Acreditar presión de transferencia, costos y lista de recursos públicos inmutables. | Verificar versiones, caché fría, retiro del CDN y retorno al origen. Confirmar que una URL de foto revocada sigue cerrada. |
| D15 | B100 · Coordinar límites de carga con Redis | Acreditar necesidad de coordinación entre réplicas, funciones elegibles, presupuesto y política de caída. | Al desconectar Redis, aplicar límite local conservador cuando sea aproximado o suspender sólo la tarea estricta con 503. Comprobar continuidad de retiros. |
| D16 | B101 · Activar una caché sólo en el caso aprobado | Exigir evidencia comparativa del caso elegido y costo neto favorable. Propuesta de al menos 20 % de mejora en p95 o CPU por consulta sin regresión material del otro indicador. | Probar cambio entre lectura y uso, pérdida de Redis, restauración y base caída. Mantener validación en SQL y desactivar si hay regresiones. El mapa queda directo por defecto. |

**Por qué Redis es condicional.** En el ensayo previo de mapa las 480 comparaciones coincidieron en filas y orden. SQL directo obtuvo mejores tiempos p50 y p95 en los tres patrones. Repetir B95 bajo concurrencia realista con caché fría, caliente y caída, igual mezcla de escrituras y retiradas y varias repeticiones. Comparar errores, costo total, CPU por petición y latencia. Habilitar un único uso de caché tras D16 si la evidencia lo respalda. La decisión de contadores D15 se evalúa de forma independiente.

Los contadores compartidos combinan agencia, operación y ventana con vencimiento. Si el límite es imprescindible, pausar esa carga al perder el contador. Si es aproximado, repartir el límite conservador entre todas las réplicas. Separar la política de expulsión de la de caché. Ni reservas ni bajas dependen de un contador.

Para una caché elegible, separar entorno, agencia, versión, proyección y filtros canónicos, orden, cursor y tamaño. Para IDs de catálogo usar generación por agencia que cambie con la escritura en la misma transacción, y nueva época tras restauración. Revalidar en el primario. El vencimiento sólo recupera memoria. Limitar memoria, conexiones y espera, escalonar vencimientos y evitar múltiples recargas simultáneas. Al perder Redis, usar SQL con cupos. Al perder el primario, suspender el resultado incierto. Ver [diseño técnico y límites](../Infraestructura/Arquitectura-R3.md).

## Registro de aceptación

Completar una fila por ejecución en [Evidencias-R3.csv](Evidencias-R3.csv). Identificar versión, entorno, prueba, carga, métrica esperada y observada, responsable, enlace a evidencia sin información personal y resultado. Los resultados posibles son pendiente, aprobada, fallida o no aplicable con motivo. La aprobación registra una prueba puntual. Una nueva versión que afecte el recorrido exige repetirla.
