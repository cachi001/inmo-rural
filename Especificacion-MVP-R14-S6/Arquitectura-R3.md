# Arquitectura R3 del piloto · R14-S6

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

Se conserva la separación de R3, con el perfil de 14 sprints. Las líneas continuas expresan dependencias del diseño. Redis sigue como opción. La prueba de una única instalación no demuestra continuidad distribuida.

[Mermaid editable](diagramas/Arquitectura-R3.mmd) · [Gráfico](diagramas/Arquitectura-R3.svg)

```mermaid
flowchart LR
 C["Panel y catálogo de ensayo"] --> N["NGINX"]
 N --> W["Web Next.js"]
 N --> A["API por agencia"]
 W --> A
 K["Clerk · identidad"] --> A
 A --> D[("PostgreSQL y PostGIS")]
 A --> P["ZEN local · sólo RN08"]
 T["Trabajador"] --> D
 T --> J["ZEN local · mismo lote asignado"]
 T --> O["Almacén privado de objetos"]
 A --> O
 A --> M["Métricas, trazas y alertas"]
 T --> M
 A -.-> R["Redis opcional B100 y B101"]
```

| Componente | Trabajo | Responsabilidad |
| --- | --- | --- |
| Entrada | B10, B11, B14–B17 | NGINX enruta web y API separadas en Docker. La web no accede a SQL ni al motor. Clerk acredita identidad. La API vuelve a comprobar agencia, perfil y acción. |
| Persistencia | B12, B84, B87 | PostgreSQL con PostGIS en red privada. Hacer atómicos el cambio, el comando propio, la actividad aplicable y la tarea. Tras incertidumbre conciliar con ET_01 si se conserva permiso. E01_10 reutiliza la clave original. |
| Políticas | B75–B78, B81, B82 | RN08 embebida en API y trabajador con manifiesto por agencia. Hechos mínimos sin datos privados. Comparación en sombra sin efecto comercial. Reversión mediante último lote sano verificado. |
| Imágenes | B26, B27, B86, B88 | Original y copia privados en almacén compatible con S3. Revisión de origen obligatoria. Tarea con intento creciente y vencimiento. La baja prevalece sobre resultados tardíos. |
| Entrega | B33–B38, B89, B90 | Lectura SQL puntual e índice de referencia, geometría pública con GiST y cursor estable. Revalidar contra el primario. no-store para información revocable, 404 para oculta y 410 para retirada. |
| Observación | B85, B91–B93 | NGINX limita tráfico grueso. API reserva capacidad por agencia y operación. OpenTelemetry, métricas y alertas con Prometheus y Grafana. Aislar los fallos del colector. |
| Continuidad | B48, B54, B55, B60a/b, B94 | Restaurar base, permisos, imágenes, trabajo y políticas. Conciliar bajas posteriores y verificar D08. Si una dependencia imprescindible es incierta, bloquear la acción y pasar a manual. |

## Condición previa a B93

D02 delimita el entorno y la autorización técnica. Antes de ejecutar, completar y aprobar la [ficha de carga](control/Carga-D02.csv) por versión y ámbito. B92 demuestra la alerta y precede a B93. No reutilizar cifras sintéticas como objetivos de producción. Si falta cualquier límite, titular, canal o acta, el informe queda pendiente.

| Ruta o clase | Carga de ensayo | Medida a acordar | Resultado mínimo |
| --- | --- | --- | --- |
| E04_01 mapa y lista | Agencias A y B, ventana, filtros, cardinalidad y concurrencia | p50, p95, p99, filas, bytes, tiempo de espera y cancelación | Resultados equivalentes. Desechar consultas tardías. Cupo agotado devuelve 429. |
| E04_02 y E04_03 | QR repetidos y descargas mientras cambian permisos | Tiempo y errores, saturación y caché | Lectura del primario. No entregar datos anteriores a una baja. Sin acceso al original. |
| E02_13 | Baja de A mientras A satura y B consulta | Latencia máxima de baja y reserva de escritura | Ocultar y proteger incluso con ZEN indisponible. Sin primario fiable interrumpir servicio, 503. |
| E07_01 y trabajo | Tamaño de fotos, ráfagas, pausa y reanudación | Concurrencia, antigüedad de cola, plazo, espera, dispersión y tope de reintentos | Una copia válida por encargo. Un intento vencido no confirma. Intervención humana si el efecto es incierto. |
| API, trabajador y base | Despliegue transitorio, agotamiento del pool o caída del exportador | Conexiones, CPU, memoria, error, plazo de adquisición y alerta | Preservar capacidad de bajas y de la segunda agencia. Cola de telemetría acotada y sin información personal. |


## Medición de continuidad

Acordar los tres [umbrales de D08](control/Recuperacion-D08.csv) antes de B54. B94 compara cada medida con su límite y enumera hechos por conciliar. Pérdida tolerada no habilita republicar material revocado. Comparar contra el registro de cambios y la planilla controlada por canal. Si falta evidencia externa de una baja, no abrir esa oferta. En incertidumbre de ámbito amplio mantener el canal aislado y usar contingencia hasta conciliar. Registrar detección, alerta, responsable, retorno manual y reapertura.


## Opciones de escala

Calcular para B84 las conexiones máximas por cliente multiplicadas por réplicas simultáneas, incluidas las de transición, más procesos auxiliares. Reservar administración y monitorización. Medir presión antes de evaluar PgBouncer B98. B99 sólo contempla recursos públicos inmutables. B100 coordina cuotas con Redis si se demuestra necesidad entre réplicas. B101 requiere un beneficio medido con datos reconstruibles. Nunca trasladar permiso, sesión, vigencia, cola durable o decisión final a una caché. Mantener SQL directo en el piloto. D11 y D18 siguen fuera, como la habilitación de tráfico distribuido.

## Evidencia y límites de R3

En una copia por candidata, registrar en Actas las referencias externas de D12 A y B, B59, D17 Romero y D17 titular con la versión y los lotes que cada acta acepta. Comparar contra Candidata y las 18 observaciones de RN08. Las referencias de las dos firmas deben ser distintas tras normalizar. Un cambio de versión o lote exige nueva copia, repetir evidencia y renovar actas antes de B61. El libro orienta la revisión humana.

AC3 verifica once referencias, dos canales y retorno manual. PR46 acredita recuperación. S05 se comprueba en Actas y Simulaciones. S06 se prueba con Jornadas, Intentos y Casos. S08 requiere Agenda y disponibilidad humana ratificada. Una evidencia parcial no acredita los demás controles.

El libro es un instrumento de revisión de la agencia y el equipo. No es un servicio de R3, ni emite credenciales ni autoriza tráfico. La verificación documental conserva los servicios, el aislamiento y las condiciones de recuperación. Ver [Control de candidata](Control.md) y [disponibilidad efectiva](control/Disponibilidad.csv).

## Alcance de los cambios de S6

El registro privado de precisión se consulta en el primario, sin modificar el alcance de ZEN ni confiar derechos a Redis. OP-P y OP-D son procedimientos restringidos de la aplicación existente, sin nuevas rutas HTTP. La evidencia documental permanece bajo custodia de la agencia. Para OP-D se propone un expediente lógico separado por agencia en el almacén privado de objetos de R3. El solicitante no aporta un estado de autorización. Cada folio se crea una vez con condición de ausencia y contenido inmutable. Los cambios de situación se registran por separado. Ante indisponibilidad del expediente, se difiere sólo el descarte sin revisión que requiere ese cotejo. La pérdida de almacenamiento o del motor no condiciona la orden urgente de ocultar o proteger si el primario y los controles necesarios están disponibles.

El control común de membresía activa y agencia activa aplica a R, O y S en acciones comerciales. Clerk prueba identidad. El backend resuelve el contexto por acción, sin herencia entre perfiles. U sólo puede consultar su identidad y gestionar la propia invitación según su contrato. V consulta las tres rutas públicas de ensayo y no recibe contenido de una suspendida. La suspensión corta el acceso comercial, el procesamiento ordinario y las preparaciones. Sólo permite la baja restrictiva interna de F02, además del control administrativo. Ninguna nueva lectura puede servir una respuesta vieja.

P requiere identidad verificada y facultad administrativa de plataforma sobre la agencia. E01_02 admite alta sin agencia previa. E01_04 responde a P exclusivamente con EstadoPlataforma, incluso en Activa. E01_03 devuelve la misma vista. Durante la suspensión sólo se admiten para P la lectura mínima, la conciliación ET_01 sobre sus propias E01_02 o E01_03 y el restablecimiento mediante E01_03. Mantener aislados los demás comandos HTTP y la cartera. La excepción privada de baja OP_P_BAJA se limita a R activo y no habilita rutas comerciales. R, O y S sólo reciben Agencia en E01_04 cuando la agencia y su vínculo están activos.

Si se pierde la respuesta a la suspensión, P consulta ET_01 con la clave original. Ausencia no prueba fallo. Reconciliar o repetir la intención antes de una orden distinta. Consultar E01_04 para obtener la versión vigente y luego pedir estado activa con motivo, clave nueva y X-Version-Esperada. La plataforma verifica localmente una identidad responsable habilitada con vínculo R vigente, permisos revisados y constancia del control. P no consulta cartera ni listados comerciales. Responder 409 por versión vieja, 422 si falta un requisito o 503 si la comprobación es incierta. Sólo después del control correcto pasar a Activa con 200. Recalcular elegibilidad por recurso, sin reabrir lo oculto, retirado o vencido ni restaurar preparaciones caducadas. La agencia B no cambia.

[Fuente Mermaid](diagramas/Plataforma.mmd) · [Gráfico](diagramas/Plataforma.svg)

```mermaid
flowchart LR
 A["P suspende A"] --> B["ET_01 propio"]
 B --> C["E01_04 mínimo"]
 C --> D{"Versión y controles"}
 D -->|Válidos| E["Activar y revalidar"]
 D -->|Faltan| F["Mantener suspensión"]
```

En B94 restaurar y reconciliar las constancias, revocaciones y expedientes junto con los datos de oferta, archivos, trabajos y asignación RN08. No reabrir mientras la vigencia sea incierta. [Ver secuencia de comprobación](Resolucion.md).

## Recuperación y dependencias de S6

No se agregan servicios ni rutas. Redis permanece opcional en B100 y B101. El primario y la autorización local gobiernan las lecturas. La pérdida de un expediente OP-D no debe impedir la protección urgente de otra oferta.

### S5-A04 · La confirmación puede omitir datos de cotejo

ET_01 devuelve 200 Resultado al consultar un comando accesible. El campo operacion identifica el comando HTTP y codigo conserva su estado HTTP original. Para E02_12 y E02_13 exigir ID de oferta, código 200 y versión resultante de oferta. Para E05_02 exigir ID de reserva, código 200 y versión resultante de oferta. Para E04_04 exigir ID de preparación, código 201 y versión propia inicial. El identificador de operación es el operationId registrado por el servicio. La confirmación de estas cuatro operaciones requiere los tres campos no nulos y versión positiva. En pendiente pueden faltar. No imponerlos indiscriminadamente al resto de operaciones.

La invariante se verifica al confirmar comando en la misma transacción. Un confirmado incompleto tras restauración bloquea la conciliación. No inventar una versión con el estado actual. Si el resultado indispensable no se puede verificar, 503 sin contenido y revisión operativa. Ausencia no demuestra ausencia del efecto. Mantener comprobación de autor, pertenencia e intención y excluir motivos, coordenadas y textos comerciales de la respuesta.

### S5-A06 · Faltan vínculos de baja y recuperación

H02 incluye explícitamente B32 en R08 para integrar la baja OP-P. H08 incluye B94 en R12 para conciliar el descarte OP-D. PR46 parte de una copia anterior a ambos hechos y del registro posterior bajo custodia. Verificar que la revocación, la barrera, el corte de descarga y la caducidad sobreviven a la restauración. Para el descarte sin revisión localizar por agencia, persona y clave un único folio, un comando confirmado y una actividad de oferta descartada, sin evento de publicación. Cotejar oferta, acción, código y versión, sin duplicar la operación.

Repetir con el folio faltante, duplicado, de otra agencia o con versión discordante. Mantener aislamiento y retorno manual mientras exista una diferencia. B94 exige además los tres objetivos D08 acordados y medidos. Sin conciliación completa B57 queda bloqueado. AC3 comprueba el retorno manual por separado. Registrar sólo referencias de prueba en Conciliacion-PR46.csv.

### S5-A08 · Falta decidir el reintento de preparación

Al perder un 201 de E04_04, consultar ET_01 con la identidad y clave originales. Antes de aplicar una orden nueva, comprobar acceso e intención, incluida oferta y versión comercial solicitada. Otra intención con la misma clave devuelve 409. Para la misma intención confirmada verificar la preparación original y la elegibilidad actual en el primario. Sólo si sigue preparada y vigente repetir 201 PreparacionCreada con el mismo ID, texto y url sin otra creación. No reiniciar el vencimiento. Si es caducada, cancelada, habilitada o ya no elegible, devolver 409 sin contenido. Acceso perdido sigue la denegación del contrato. Lectura esencial incierta da 503.

Conservar el 201 original en la conciliación aun si el reintento actual resulta 409. Una clave nueva crea otra intención y requiere versión comercial actual y elegibilidad. GET de la propia preparación usa Preparacion, que sí admite proyección caducada sin contenido. E04_06 usa la versión de la preparación. La medición termina al habilitar una respuesta correcta, sin acreditar envío.

[Comprobantes de PR46](control/Conciliacion-PR46.csv) · [Umbrales D08](control/Recuperacion-D08.csv)

```mermaid
flowchart TD
  A["Se pierde el 201 de E04_04. Consultar ET_01"] --> B["Pendiente o ausente"]
  A --> C["Confirmado con ID y versión originales"]
  B --> D["Conciliar sin duplicar el efecto"]
  C --> E["Al repetir, comprobar acceso, intención y vigencia"]
  E --> F["Preparada vigente"]
  E --> G["Ya no elegible"]
  E --> H["Lectura incierta"]
  F --> I["201 con el mismo ID"]
  G --> J["409 sin material"]
  H --> K["503 sin material"]
```

[Fuente editable](diagramas/Reintento.mmd) · [Ver diagrama](diagramas/Reintento.svg)


## Condiciones de aceptación de S6

Los procesos de baja y conciliación respetan los límites del backend. Sin nuevos servicios ni rutas. Redis continúa opcional. El ensayo de recuperación no acredita continuidad distribuida.

```mermaid
flowchart TD
 A["Aviso de baja con agencia suspendida"] --> B["Operación registra el aviso y bloquea la reactivación"]
 B --> C{"R con vínculo vigente y aviso verificado"}
 C -->|No| D["Mantener suspensión y escalar"]
 C -->|Sí| E["OP_P_BAJA interna en el primario"]
 E --> F{"Baja y efectos conciliados"}
 F -->|No| D
 F -->|Sí| G["P verifica los demás requisitos de reactivación"]
 G --> H["La barrera persiste al reactivar"]
```

[Mermaid editable](diagramas/BajaSuspendida.mmd) · [Gráfico](diagramas/BajaSuspendida.svg)

[Avisos](control/Avisos-suspension.csv) · [PR46](control/Conciliacion-PR46.csv)

### F01 · El control de RN08 admite códigos que ZEN rechaza

En B76 validar primero el objeto completo contra zen/Salida.json. Para decision CONFORME con lista vacía, transcribir CONFORME. Para COMPLETAR, transcribir los nombres de faltantes en el orden del caso aprobado, separados por una coma sin espacios. Mantener el JSON original como evidencia de API y trabajador por réplica, agencia, versión y lote. No reinterpretar una salida inválida ni corregirla automáticamente.

En la hoja RN08, M exige coincidencia literal de J con el resultado esperado de O y del caso, de I con la asignación y de N con la versión. Los identificadores de versión y lote distinguen mayúsculas y minúsculas en todas las comprobaciones del libro. Los folios siguen la política propia de N06. Una transcripción discordante mantiene pendiente el cotejo. Comparar contra el JSON original y documentar la rectificación. Si el resultado real difiere o no valida, marcar Diferencia en L y detener. El libro no ejecuta el esquema ni autentica el lote. B57 exige las 18 pruebas por candidata y la evidencia original.

### F02 · Una baja durante la suspensión carece de salida operativa

Propuesta para D03. Ante un aviso en una agencia suspendida, operación registra fecha, referencia reservada, agencia y responsable en el expediente restringido. Deja la comprobación de reactivación pendiente. El canal debe serializar la recepción de avisos y la comprobación de reapertura por agencia. Si no puede demostrar que revisó el último aviso, mantener suspensión. La planilla sólo documenta el ensayo.

Excepción limitada a la baja interna OP_P_BAJA. Sólo R identificado y con vínculo local vigente puede solicitar el corte usando la referencia del aviso verificado. El adaptador resuelve permiso y versión en el primario sin entregar inventario a R. Exigir motivo, clave y versión confirmada por el procedimiento. No conceder acceso comercial, consulta pública, alta de permisos ni otras mutaciones. Una discrepancia de versión requiere cotejo y nueva confirmación. Un vínculo inactivo jamás opera. Si no hay R habilitado o el aviso no está identificado, operación conserva el bloqueo y escala al titular.

El primario registra revocación y actividad y, cuando afecta a la revisión pública exacta, barrera, ocultación y caducidad en un único cambio. Conciliar por el canal interno y cotejar el expediente. P recibe sólo el resultado del control administrativo. E01_03 devuelve 422 si falta una constancia o queda un aviso pendiente y 503 si la comprobación es incierta. Con los requisitos completos puede reactivar. Recalcular entrega por recurso sin levantar la barrera. Verificar que B permanece independiente.

### F03 · La identidad del comando no está cerrada

El conjunto OperacionConciliable se deriva de las 24 mutaciones HTTP incluidas. Coincidencia literal, sin recorte ni alias. Un código mal formado invalida el resultado. Un cliente no debe interpretar una respuesta inválida como confirmación ni iniciar una intención distinta. El productor debe rechazar su propia proyección inconsistente con 503, sin material. Al confirmar E02_12 y E02_13 usar ID y versión resultante de oferta con código 200. E05_02 usa ID de reserva y versión de oferta con 200. E04_04 usa ID y versión inicial de preparación con 201.

OP_P_ALTA y OP_P_BAJA son identificadores internos de comando. La conciliación se realiza por el adaptador privado, previa verificación de autor, agencia y facultad vigente. El ámbito de unicidad sigue siendo agencia, persona y clave. La firma de intención vincula operación, destino, versión y contenido validado. Una clave reutilizada para otro propósito genera conflicto, sin efecto. ET_01 nunca devuelve esos nombres. Ante intento de consultar una clave exclusivamente interna por HTTP, aplicar las denegaciones de acceso y, sin recurso HTTP visible, 404 neutro.

Ante pérdida de confirmación recuperar primero el estado interno con la misma clave. Confirmado exige ID de permiso y versión resultante de la oferta. Pendiente mantiene la espera, sin una segunda escritura. Ante ausencia verificar antes de repetir la intención exacta. Si no se puede conciliar, bloquear y escalar. En suspensión sólo se permite conciliar la propia baja restrictiva. No transportar el punto, motivo ni documento en la confirmación.

### F04 · El reintento tardío del relevo queda ambiguo

Cambio contractual de ensayo. E02_12 devuelve 200 ResultadoRevision. Enviar, aprobar y rechazar devuelven Oferta. Sólo reemplazar_borrador devuelve ReciboRelevo. La operación de relevo no devuelve una instantánea de la oferta. El recibo registra accion, oferta_id, revision_reemplazada_id de v2, revision_trabajo_id de la sucesora v3 al confirmar y version_resultado de oferta en ese momento.

En la misma transacción conservar comando.recurso_id de la oferta, codigo 200 y version_resultado. La actividad revision_reemplazada de ese comando identifica v2. La sucesora corresponde a la misma agencia y oferta con número de v2 más uno. Exigir una única coincidencia y dos ID distintos. Validar estos invariantes en dominio y tras restauración. Si no se pueden reconstruir, bloquear con 503 y conciliar sin recrear el relevo. No añadir una tabla ni copiar motivos en el recibo.

Al perder la respuesta, consultar ET_01. Con acceso vigente, repetir exactamente la intención, incluida la versión inicial, antes de comparar con la versión actual. El resultado repetido identifica v3 aun si v4 ya existe. E02_06 determina la revisión editable y versión vigentes. Para otra intención con versión perdida responder 409. Comprobar en el cliente la rama correspondiente a la acción.

### F06 · La restauración no exige repetir toda la consulta

B38 y AC7 definen en R10 dos casos, uno con preparación todavía preparada y otro ya habilitado. Conservar ID, autor, agencia, versión y clave de habilitación cuando exista. B94 repite los casos con la candidata de recuperación en R12. Partir de una copia anterior a la baja, reconciliar primero los hechos posteriores y mantener aislamiento durante la comprobación.

En PR46 recuperar como autor vigente mediante E04_05. Exigir 200 caducada sin texto ni URL en ambos casos. E04_06 copiar con clave nueva devuelve 409 sin material. Para la que había sido habilitada repetir además la clave original con el mismo resultado de denegación. Verificar ausencia de nuevos efectos. Adjuntar las dos constancias a Conciliacion-PR46 junto con el expediente de baja y descarte. Cualquier omisión o diferencia bloquea B94 y B57. Comparar además las tres medidas D08 y renovar evidencia al cambiar de candidata.


## Precisión verificada antes de publicar

```mermaid
flowchart TD
 A["Propuesta privada en borrador"] --> B["R acredita la entrada mediante OP-P"]
 B --> C{"Permiso local vigente y coincidente"}
 C -->|Ausente o vencido| D["422 sin escritura"]
 C -->|Lectura incierta| E["503 sin contenido"]
 C -->|Sí| F["Guardar exacta por R"]
 F --> G["Confirmar difusión y aprobar"]
 G --> H{"Llegada autorizada y ficha elegible"}
 H -->|Sí| I["Navegación habilitada"]
 H -->|Sin permiso de llegada| J["Sin navegación"]
 G -->|Revocación o vencimiento| K["Cortar y proteger"]
 K --> L["Sucesora aproximada antes de mostrar"]
```

[Mermaid editable](diagramas/Precision.mmd) · [Gráfico](diagramas/Precision.svg)
