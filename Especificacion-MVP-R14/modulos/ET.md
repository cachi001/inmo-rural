# ET · Servicios transversales

[Índice](../LEEME.md) · [Revisión de consistencia](../Auditoria.md) · [Contrato del piloto](../api/Contratos.md) · [Modelo de datos](../datos/Modelo.md) · [Plan](../Plan.md)

**Plataforma y verificación** · R02–R13 · transversal · 564 h propias · USD 17.170 de equipo.

Conservar la arquitectura R3 necesaria para el piloto y probar que un fallo parcial no autoriza una respuesta incorrecta ni duplica efectos.

El esfuerzo corresponde a los trabajos cuyo titular es ET. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

## Quién puede intervenir

Operaciones delimita el entorno D02 y registra las evidencias. R, O, S asignado y P consultan sólo el comando que originaron y que siguen autorizados a conocer. El titular y Romero deciden D17.

## Recorrido del piloto

1. **Cerrar los ocho críticos.** B09 verifica B01–B08 antes de B10. En R02 levantar servicios propios con Docker y habilitar PostgreSQL con PostGIS. En R03 separar NGINX, frontend y API e instrumentar entrega, conexiones y trazas.
2. **Versionar reglas.** En R06 empaquetar la misma versión de RN08 en API y trabajador. Mantener manifiesto por agencia y poder volver al lote anterior. El motor no toma decisiones sobre permisos o escrituras.
3. **Recuperar tareas.** Persistir comando, hecho y tarea aplicable en la misma transacción. Reclamar una copia con intento creciente y vencimiento. Una confirmación antigua no modifica el nuevo intento. Conciliar el resultado incierto antes de insistir.
4. **Probar continuidad.** En R11–R12 ensayar restauración de datos, objetos y lote JDM, comprobar alertas y capacidad de retiro bajo carga. No asumir conmutación ni objetivos numéricos sin evidencia aprobada en D08.
5. **Autorizar el alcance.** El registro del piloto exige completar controles, validar la candidata y documentar D17. D17 no habilita producción. Las pruebas distribuidas y D18 quedan pendientes.

**Ejemplo de aceptación.** Se pierde la respuesta tras confirmar una reserva. ET_01 consulta su resultado. Si hay confirmación, no repetir. Ante duda conservar el estado pendiente y conciliar sin usar una clave nueva.

## Qué se posterga

Fuera del costo inicial quedan distribución B66–B74 y B95–B97. PgBouncer, CDN y Redis B98–B101 son opciones sujetas a evidencia. Los datos de disponibilidad se verifican en el primario.

**Para incorporarlo.** La salida distribuida requiere B64 favorable, D11, pruebas de pérdida de nodo y reversión, y D18 antes del tráfico. Un resultado sintético no demuestra un nivel de servicio.

## Reglas de negocio

RN08 se verifica localmente, con entradas mínimas y decisión versionada. Si no se puede evaluar, fallan la acción dependiente y la promoción de la versión defectuosa. Los retiros continúan.

| ID | Estado | Ejecución | Regla del piloto |
| --- | --- | --- | --- |
| RN05 | Vigente | Backend y operación | La API verifica pertenencia activa y permiso para cada recurso y acción. El soporte sólo actúa donde fue asignado. |
| RN06 | Vigente | Backend y operación | Invitar no concede permisos. La persona necesita sesión verificable y membresía activa. La muestra queda fuera del entorno público. |
| RN08 | Acotada | API + RN08 + responsable | RN08 devuelve faltantes por tipo y versión. D04 determina mínimos y D12 autoriza el lote. La API verifica permisos, precio, vigencia y versión. Sólo R puede decidir la aprobación. |
| RN16 | Vigente | Backend y operación | Ofrecer sólo versiones aprobadas, publicadas y disponibles. Sin estado fiable, frenar toda nueva oferta. Reservas y cierres sólo informan su estado. |
| RN23 | Acotada | Backend y operación | Unificar elegibilidad en panel operativo, catálogo, QR, descarga y preparación. Volver al primario justo antes de copiar. Sin ruta de pedidos. |
| RN31 | Postergada | ZEN inactivo | Modelo desactivado en API y trabajador. Sin cruce de pedidos ni explicación automática de coincidencias. |
| RN33 | Postergada | ZEN inactivo | Modelo desactivado. Sin alertas, marcas ni efectos por reingreso, cambio de versión o rebaja. |
| RN42 | Acotada | Persistencia interna | Persistir actividad vinculada al comando con fecha, actor cuando corresponde y recurso. No exponer el panel ni registrar clics como negocios. |
| RN46 | Acotada | Backend y operación | Separar NGINX, web, API y trabajador en servicios propios con Docker. SQL privado. RN08 local, sin servicio de reglas accesible al navegador. |
| RN47 | Vigente | Backend y operación | Cada control bloqueante requiere caso, versión y evidencia. Un resultado incierto o un defecto crítico sin aislar impide el avance. |
| RN48 | Acotada | Backend y operación | Conciliar la mutación incierta por ET_01. Ensayar reintento, pérdida de concesión y restauración con imágenes, SQL y lote RN08. |
| RN49 | Vigente | Backend y operación | Los originales son privados. La copia autorizada excluye metadatos de ubicación. Revocar acceso impide recuperarla por rutas antiguas bajo control del sistema. |
| RN50 | Postergada | Sin ejecución | D17 sólo permite el ensayo. Conmutación, pruebas distribuidas y permiso de tráfico D18 quedan en otra etapa. |

## Impacto en la API

ET_01 conserva el contrato de consulta del resultado. Para aceptar invitación sin membresía, R3 prevé reintentar la misma solicitud con su clave. No ampliar los permisos de ET_01.

R responsable de agencia · O operador · S soporte asignado · V visitante del catálogo de ensayo · U identidad autenticada · P plataforma. El asterisco indica acción restringida. No hay permiso por herencia de un rol a otro.

| ID | Sprint previsto | Perfiles | Método y ruta | Entrada → respuesta | Condición |
| --- | --- | --- | --- | --- | --- |
| ET_01 | R03 | R O S P | GET `/api/v1/agencias/{agenciaId}/comandos/{clave}` | - → 200 Resultado | Sólo autor autenticado y autorizado para el recurso original. Ausencia no prueba que falló la operación. Reintentar con la misma clave. |

## Impacto en los datos

comando y trabajo permanecen. Sólo preparar_copia está habilitado. actividad se conserva como hecho interno. No almacenar cuerpos sensibles ni registrar mensajes de clientes.

### comando

| Atributo | Tipo PostgreSQL | Nulo | Clave | Definición |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK | Identificador estable interno asignado por el servicio. |
| persona_id | uuid | No | FK | Autor autenticado. |
| clave | uuid | No | — | Clave de idempotencia del cliente. |
| operacion | text | No | — | Identificador de operación API. |
| firma | text | No | — | Identidad del contenido y ruta solicitados. |
| estado | text | No | — | pendiente, confirmado o rechazado. |
| recurso_id | uuid | Sí | — | Resultado mínimo si existe. |
| codigo | integer | Sí | — | Estado HTTP definitivo. |
| version_resultado | bigint | Sí | — | Versión confirmada. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |
| politicas | jsonb | Sí | — | Sólo la decisión activa RN08 cuando corresponde, con versión y motivo. Sin hechos privados ni ejecuciones en sombra. |

### trabajo

| Atributo | Tipo PostgreSQL | Nulo | Clave | Definición |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK | Identificador estable interno asignado por el servicio. |
| comando_id | uuid | No | FK | Operación que generó la tarea. |
| tipo | text | No | — | Únicamente preparar_copia. No generar tareas de CRM, portales o planilla. |
| recurso_id | uuid | No | — | Archivo de la misma agencia verificado por el trabajador. No aceptar otros tipos de recurso. |
| estado | text | No | — | pendiente, procesando, completo o revision. |
| intentos | integer | No | — | Número de concesión creciente. Inicia en cero y aumenta en cada adquisición, incluso tras una expiración. |
| disponible_en | timestamptz | No | — | Fecha del próximo intento o vencimiento de la concesión si está procesando. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

### Relaciones de salida

| Origen | Columnas | Destino | Columnas de referencia |
| --- | --- | --- | --- |
| comando | agencia_id | agencia | id |
| comando | persona_id | persona | id |
| trabajo | agencia_id | agencia | id |
| trabajo | agencia_id, comando_id | comando | agencia_id, id |

## Estados y límites de operación

### Recuperación del trabajo fotográfico

[Mermaid editable](../diagramas/ET.mmd) · [Diagrama vectorial](../diagramas/ET.svg)

```mermaid
flowchart TD
  A["Carga validada"] --> B["Archivo y tarea en una transacción"]
  B --> C["Reclamar con intento creciente"]
  C --> D{"Intento vigente y copia válida"}
  D -->|Sí| E["Confirmar una copia privada"]
  D -->|No| F["Rechazar confirmación antigua y conciliar"]
  F --> G{"Admite reintento"}
  G -->|Sí| C
  G -->|No| H["Revisión humana"]
```


## Historias y tareas

| Trabajo | Sprint | Prioridad | Horas | Requiere | Aceptación | Caso alternativo o límite |
| --- | --- | --- | --- | --- | --- | --- |
| B09 · Aceptar la contención inicial | R02 | P0 | 18 | B01, B02, B03, B04, B05, B06, B07, B08 | La matriz contiene versión, entrada, resultado y evidencia por hallazgo. Se repiten los ocho escenarios sobre datos de prueba. | Un fallo abierto bloquea el avance a la versión siguiente. La contención sólo vale si la ruta afectada queda inaccesible. |
| B10 · Arrancar los servicios en Docker | R02 | P0 | 27 | B09, D02 | En un entorno limpio arrancan NGINX, web, API y PostgreSQL con PostGIS. La guía explica cómo preparar datos sintéticos. | Al reiniciar la API los datos persisten. Las pruebas distinguen servicio iniciado de servicio listo y no exponen la base al navegador. |
| B12 · Ensayar el esquema de datos | R02 | P0 | 24 | B10, D02 | Sobre una base limpia se verifican la extensión espacial, referencias por agencia, versiones y relación inmueble-oferta. | Una segunda ejecución no duplica registros. Ante una migración interrumpida se recupera el estado comprobado y se concilian recuentos. |
| B11 · Separar la API del frontend | R03 | P0 | 26 | B10 | Una lectura de prueba recorre NGINX, Next.js y la API por rutas diferenciadas. Se comprueban respuesta válida y error conocido. | La web no requiere acceso directo a la base. Si la API no responde, muestra indisponibilidad sin datos simulados. |
| B83 · Automatizar entregas y reversión | R03 | P0 | 28 | B10, B11, B12, D02 | En CI/CD validar contrato, migración compatible, pruebas y versión de imagen de web, API y trabajador. Tras B75, comprobar también el lote JDM. | Una versión deliberadamente defectuosa no recibe tráfico. Volver a la versión sana y comprobar una lectura y una escritura de ensayo. |
| B84 · Limitar conexiones y separar capacidad | R03 | P0 | 27 | B11, B12, D02 | Documentar conexiones máximas al pico de réplicas, incluidas las de transición, reserva de administración y cupos de lectura, escrituras y trabajos. | Agotar el cupo de lectura. La cola tiene límite y plazo. Rechazar exceso sin agotar la reserva de escritura. Medir la espera de conexión. |
| B85 · Instrumentar rutas y estado de las réplicas | R03 | P0 | 27 | B11, B83, D02 | OpenTelemetry correlaciona petición, SQL y trabajo por identificador opaco sin registrar teléfono, token, mensaje o coordenada privada. Separar vida y disponibilidad. | Desconectar el exportador. Las operaciones independientes continúan, los búferes tienen límite y una réplica incapaz de usar SQL sale del tráfico que lo requiera. |
| B75 · Empaquetar ZEN en la API y el trabajador | R06 | P0 | 23 | B10, B11, B17, B83, D02 | En la imagen Linux objetivo, API y trabajador cargan el mismo paquete y superan casos conocidos sin red. Se fijan SDK, arquitectura y versiones. | Un archivo alterado, nodo no admitido o dependencia nativa ausente frena la nueva versión. Sigue disponible la última versión sana. |
| B76 · Aislar y versionar las decisiones | R06 | P0 | 23 | B75, B12 | Dos agencias con el mismo identificador de oferta usan sus políticas asignadas. Falta de asignación, tipo inválido o salida inesperada bloquean la decisión. | Persistir sólo versión, huella y códigos en el comando o aviso. Un reintento confirmado devuelve el mismo resultado sin ejecutar la regla otra vez. |
| B78 · Ensayar fallas y reversión del paquete | R06 | P0 | 16 | B77 | En el adaptador, forzar error, demora y paquete inválido. Las acciones obligatorias se detienen. La ruta de ocultación queda independiente. | Restaurar el paquete aprobado anterior, comprobar huellas y repetir casos. Registrar divergencias en modo sombra sin efectos ni entradas privadas. |
| B87 · Reclamar trabajos pendientes en forma atómica | R06 | P0 | 30 | B12, B84, B85 | Usar trabajo como bandeja transaccional. Probar reversión de negocio y tarea juntos. Reclamar con vencimiento y un número de intento creciente. | Al vencer la concesión otro trabajador reclama. El anterior no puede confirmar después. Probar reintento acotado y paso a revisión ante efecto incierto. |
| B91 · Controlar presión por agencia y ruta | R10 | P0 | 27 | B17, B84, B89, B90 | Limitar solicitudes y tareas caras por agencia y operación en la API. Usar NGINX para control grueso. Una cuota superada produce 429 y referencia de reintento. | Saturar mapas y cargas en A. Probar consultas y baja en B y retiro en A con capacidad separada. Una dependencia obligatoria caída da 503. |
| B81 · Revalidar trabajos y cambios de versión | R11 | P0 | 18 | B78, B87, B88 | Congelar una copia, revocar el permiso o cambiar la versión y reanudar. El intento antiguo no confirma. Una decisión RN08 anterior no habilita una nueva revisión. | Probar caída de ZEN y vuelta atrás. Se bloquea sólo la acción dependiente. Retirar, ocultar y reservar siguen disponibles al integrar el circuito en B55 y B57. |
| B82 · Comparar resultados en modo sombra | R11 | P0 | 15 | B81, B29 | Contrastar los faltantes de RN08 con los casos acordados por agencia, tipo y versión, sin publicar ni generar avisos. Registrar discrepancias y duración. | Clasificar y resolver cada discrepancia bloqueante y entregar evidencia para D12. Las pruebas integradas se repiten en B55 y B57. |
| B48 · Recuperar tareas sin repetir efectos | R11 | P0 | 16 | B87, B88, B81 | Interrumpir, expirar y reclamar dos veces una copia. Sólo queda un efecto válido por clave y ningún intento vencido confirma. | Agotados los reintentos, la tarea queda visible para conciliación y no se informa éxito. No se envían mensajes automáticos. |
| B54 · Restaurar base y archivos | R11 | P0 | 29 | B12, B27, B31, B48, B86, B87, D08 | Se restauran base, versiones de objetos y permisos. Se cotejan conteos, importes, referencias y archivos privados por agencia. | Se anotan punto recuperado, duración y faltantes. Una diferencia sin explicar o una meta incumplida impide usar datos reales. |
| B55 · Simular fallos parciales | R12 | P0 | 29 | B11, B15, B35, B38, B48, B82, B84, B85, B91, D08 | En pruebas se interrumpe mapa, autenticación, API y respuesta de escritura. La lista sólo sigue si dispone de datos comprobables. | Los registros correlacionan la petición sin datos privados. Se avisa al responsable y se concilia antes de reintentar un resultado incierto. Una falla de ZEN sólo detiene las decisiones que lo necesitan. |
| B92 · Crear paneles y alertas operativas | R12 | P0 | 24 | B48, B55, B85, B87 | Con Prometheus y Grafana visualizar p95, p99, errores, espera del pool, profundidad y edad de cola, intentos, retraso de réplica si existe y versión de ZEN. | Provocar demora y fallo de exportación. Adjuntar alerta con responsable, procedimiento, tiempos y evidencia de normalización. Excluir datos personales y etiquetas ilimitadas. |
| B93 · Ensayar saturación y recuperación de colas | R12 | P0 | 30 | B48, B55, B87, B88, B91 | Saturar con imágenes sintéticas de dos agencias, pausar un consumidor y reanudar tras el vencimiento. Un intento antiguo no confirma. Verificar una copia válida por clave. | Forzar respuesta incierta del almacén y conciliar antes de repetir. Verificar que una revocación impide servir la copia y que siguen funcionando retiros y operaciones de la otra agencia. |
| B94 · Verificar una recuperación integral del piloto | R12 | P0 | 28 | B54, B78, B82, B92, B93, D08 | Sobre la restauración de ensayo de B54, recuperar manifiesto JDM, conciliar trabajos y comprobar permisos, imágenes, referencias y versiones por agencia. | Verificar ausencia de datos obsoletos sin caché, medir puntos y tiempos de recuperación y registrar faltantes. Cualquier diferencia sin explicar bloquea B57. |
| B57 · Regresión del piloto de respuestas | R13 | P0 | 29 | B17, B39, B48, B54, B55, B82, B92, B93, B94, B60b | Repetir los ocho críticos, los criterios aplicables de A01–A10 y las 37 comprobaciones del piloto, incluida AC3 tras B60b, con dos agencias y dos teléfonos. | Bloquear precio incorrecto, retiro obsoleto, exposición privada, falta de aislamiento, reintentos duplicados y caminos diferidos accesibles. No declarar aprobados A11–A14. |
| B59 · Aceptar la candidata del piloto acotado | R13 | P0 | 31 | B56, B57, B82, B94, D08, D12 | Repetir tras el último cambio en la versión candidata. Cada defecto bloqueante está corregido o aislado y verificado. Adjuntar evidencia B57, mismos lotes por réplica y retorno probado. | Si quedan fallos críticos, la versión no se habilita aunque finalice el sprint. Se identifica quién puede detenerla y cómo revertirla. Comprobar D12 y que cada réplica use el mismo lote. Ensayar la vuelta atrás. |
| B61 · Autorizar el ensayo con Romero | R13 | P1 | 19 | B39, B56, B59, B60b, D08, D10, D17 | Antes de la firma D17, dejar en D10 los doce casos anónimos, cuatro por tipo, los criterios, orden y cronometraje. Antes del inicio comprobar versión, soporte, guía y autorización. | Sin autorización expresa de alcance y soporte, detener. Prohibir datos de contactos y envíos reales. El piloto no equivale a una autorización de tráfico. |

**Controles relacionados en otros módulos** B01, B02, B03, B04, B05, B06, B07, B08, B17, B27, B29, B31, B38, B56, B60a, B60b. Ver [backlog y dependencias](../trazabilidad/Backlog-14.csv).

## Pruebas de aceptación

| Caso | Integración | Preparación y acción | Resultado esperado |
| --- | --- | --- | --- |
| PR06 · Confirmación perdida | R08 | El servidor confirma la reserva pero el dispositivo no recibe la respuesta. Consultar la clave y repetir el mismo pedido con idéntica clave y versión. | El usuario autorizado recupera el mismo ID de reserva. Si el contenido cambia con esa clave, se recibe 409. |
| PR20 · Política aislada | R11 | Agencias A y B comparten una referencia. Alternar contextos en la misma conexión y revocar el vínculo en A. | Se deniega la consulta en A. B sólo usa su lote asignado. |
| PR22 · Denegación y salida segura | R08 | Lote ilegible y oferta publicada sin reserva. Intentar mostrar, ocultar y retirar en casos independientes. | Mostrar requiere ZEN y da 503. Ocultar y retirar respetan permisos y dominio sin esperar al motor. |
| PR30 · Modo sombra | R11 | Simular una divergencia de RN08 en sombra. Cotejar el diagnóstico y la actividad comercial. | Provocar divergencia RN08 en sombra. Debe quedar sólo registro técnico, sin actividad de negocio. |
| PR32 · Promoción y reversión | R08 | Interrumpir la promoción del lote RN08 y verificar retorno. Probar adaptador en R06 y confirmar con API en R08. | Paquete RN08 incompatible. Detener promoción y volver al lote anterior. Repetir con los otros modelos al reincorporarlos. |
| PR33 · Entrega defectuosa | R03 | Versión candidata y anterior estable Inyectar fallo de contrato o lote al promover | El tráfico se mantiene en la versión sana y se documenta reversión |
| PR34 · Reutilización de conexión | R04 | Una sesión en A y otra en B reutilizan la conexión Revocar el vínculo en A y alternar agencias | El recurso de A es denegado. B conserva su propia vista y sus límites |
| PR35 · Exportador fuera de servicio | R12 | Desconectar el colector durante una escritura y revisar por clave. El panel comercial está fuera de alcance. | Detener el exportador y verificar escritura con ET_01. Sin datos personales ni efectos duplicados. Repetir con el panel y Loki al incorporarlos. |
| PR36 · Original y copia | R07 | Una carga se corta antes de confirmar el archivo Reintentar y comprobar identidad y versión | El original nunca se publica. Los huérfanos se identifican y no se duplican copias |
| PR37 · Atomicidad | R08 | Abortar una carga antes de confirmar la tarea de copia. Repetir la prueba con la aprobación y su actividad. | Abortar la transacción que registra una carga y su tarea de copia. Repetir con éxito una sola vez. Verificar también la atomicidad de publicación y actividad. |
| PR38 · Concesión vencida | R11 | Vencer la concesión de un derivado y reclamarlo de nuevo. Intentar completar primero con el intento vencido. | Reclamar dos veces el trabajo de una imagen tras vencer la concesión. El primer intento no confirma y queda una sola copia. |
| PR39 · Revocación durante procesamiento | R09 | La copia se está generando Quitar el permiso antes de terminar | No entregar el derivado ni contarlo para RN08. La dirección anterior no otorga acceso |
| PR43 · Agencia saturada | R10 | El cupo de búsquedas de A está agotado Consultar en B y reservar o retirar en A | Se controla el exceso con 429. La capacidad reservada permite las escrituras habilitadas y la lectura en B |
| PR44 · Guardia y métricas | R12 | Se conoce la línea base Atrasar la cola y agotar conexiones de lectura de prueba | Se correlaciona el incidente, se activa la alerta y se acredita la recuperación sin exponer datos del usuario |
| PR45 · Carga interrumpida | R12 | Saturar cargas simultáneas de imágenes, interrumpir al trabajador y ocultar una oferta desde otra sesión. | Interrumpir una tanda de copias privadas en dos agencias. Conciliar salida incierta y garantizar capacidad de baja durante la carga. |
| PR46 · Restauración conjunta | R12 | Restaurar base, objetos, trabajos y lote RN08 en aislamiento, con una imagen previamente revocada. | Recuperar SQL, objetos y ZEN. Verificar permisos, ofertas, trabajos y copias revocadas. Repetir con avisos al activar E06. |
| AC1 · Acceso a funciones aplazadas | R04 | Verificar que las 31 operaciones excluidas y las tareas aplazadas estén fuera de servicio incluso por acceso directo. Repetir al integrar y en R13. | Probar accesos directos y tareas de seguimiento, importación, avisos y video. No se aceptan, ni se guardan contactos ni se envían mensajes. |
| AC2 · Salida sin pedido | R10 | Validar por separado un cuerpo con pedido_id, otro con destinatario y otro con apertura del canal. Luego preparar y copiar sin esos datos. | Intentar asociar un pedido o un teléfono de cliente. Rechazar el camino excluido. La simulación sin datos personales revalida la ficha y no contacta. |
| AC3 · Planilla y canal manual | R13 | Ensayar alta, cambio, baja y retorno con once referencias y dos canales de prueba. Una baja sin evidencia permanece pendiente. | Cruzar once referencias, responsable, momento, baja y constancia por canal. Un canal sin prueba queda pendiente. Ensayar retorno sin reactivar ofertas. |

Repetir los controles aplicables en R13. Una variante adaptada no certifica el futuro recorrido completo del CRM, panel o portal. Registrar versión, responsable y evidencia antes de cerrar.

## Decisiones que condicionan el módulo

| ID | Primera necesidad | Responsable | Decisión pendiente |
| --- | --- | --- | --- |
| D01 | R01 | Producto y Romero | Vigencia de cada referencia, formato monetario, reservas, permisos de cierre y cambio de operación. |
| D02 | R01 | Responsable técnico | Entorno aislado, copia sintética, muestra geográfica, restauración y autorización técnica de cambios sensibles. |
| D03 | R03 | Romero y Coevo | Roles y permisos aprobados, marca, canal, agencia de ensayo, configuración de Clerk y autorización de implementación de acceso. |
| D04 | R04 | Romero y producto | Campos mínimos por tipo, superficie comparable, moneda, límites, derechos de fotos, precisión pública y quién aprueba. |
| D05 | R08 | Responsable comercial | Qué se ve al reservar, cuándo liberar, cierres directos admitidos, impresión y texto de respuesta por estado. |
| D06 | R03 | Romero y Coevo | Autorizar la muestra anonimizada, su uso y custodia. Sin datos de compradores ni recontacto. Se admiten las identidades del equipo de ensayo. La parte de CRM queda pendiente. |
| D07 | R11 | Operación de Coevo | Identificar responsable, comprobante y plazo por canal en la planilla actual. Bloquear cada canal sin responsable. |
| D08 | R11 | Responsable del servicio | Acordar copias, objetos, soporte y criterio de retorno antes del ensayo de restauración. No afirmar recuperación sin medición. |
| D10 | R13 | Producto y Romero | Antes de D17 acordar muestra, método y reemplazos, meta de tiempo, criterio de fallos y decisión de pago. Incluir precio, zona, vigencia y tiempos de ambos equipos. |
| D12 | R13 | Producto, Romero y técnica | Aceptar únicamente el lote RN08, evidencia por agencia, reversión y límites. RN31 y RN33 inactivos. |
| D17 | R13 | Romero y titular del servicio | Romero y titular autorizan sólo la prueba acotada tras B59 y B60b, con evidencia D08, D10 y D12. B61 comprueba el permiso. Sin firma, sólo ensayos internos. |
