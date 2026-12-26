# ET · Servicios transversales · S3

**R14 · S3 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](../Supuestos.md) · [Reglas](../Reglas.md) · [Backlog](../Backlog.md) · [Casos de RN08](../Publicacion.md)

[Índice](../LEEME.md) · [Revisión de consistencia](../Resolucion.md) · [Contrato del piloto](../api/Contratos.md) · [Modelo de datos](../datos/Modelo.md) · [Plan](../Plan.md)

**Plataforma y verificación** · R02–R13 · transversal · 564 h propias · USD 17.170 de equipo.

Conservar la arquitectura R3 necesaria para el piloto y probar que un fallo parcial no autoriza una respuesta incorrecta ni duplica efectos.

El esfuerzo corresponde a los trabajos cuyo titular es ET. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.



## Cambios y criterios de S3

**S05 · Evidencia de versión y lotes.** En una copia por candidata, registrar en Actas las referencias externas de D12 A y B, B59, D17 Romero y D17 titular con la versión y los lotes que cada acta acepta. Comparar contra Candidata y las 18 observaciones de RN08. Las referencias de las dos firmas deben ser distintas tras normalizar. Un cambio de versión o lote exige nueva copia, repetir evidencia y renovar actas antes de B61. El libro orienta la revisión humana.

**N01 · Custodia y autorización vigentes.** RN28 y RN50 son controles manuales vigentes del piloto. RN28 exige custodio, acceso por función y retiro documentado de muestras anónimas. RN50 exige la misma candidata y actas vigentes hasta B61. Sólo el CRM B44 y la habilitación de tráfico D18 se mantienen diferidos en estas dos reglas.

**N02 · Origen correcto ante caída de ZEN.** En PR22 usar cuatro ofertas independientes de tipo admitido, con versión vigente, sin reserva, con R habilitado y sin barrera previa. Una oculta para mostrar y tres publicadas para ocultar, retirar y proteger ubicación. Con lote ilegible sólo mostrar consulta RN08 y devuelve 503 sin cambio. Las otras tres devuelven 200 y quedan oculta, retirada y oculta con barrera.

**N03 · Caducidad después de copiar.** Una preparación habilitada caduca ante vencimiento o pérdida de vigencia por versión, disponibilidad, precisión o derechos. E04_05 autorizado devuelve 200 con estado caducada sin texto ni url. El GET proyecta ese estado sin escribir. La mutación invalidante registra la caducidad y aumenta versión cuando corresponde. E04_06 no reproduce una copia vencida ni al reintentar la misma clave. Requiere nueva preparación. Una copia local anterior no puede retirarse.

**N06 · Cronometraje y jornadas.** Supuesto D10 pendiente. Completar diez días hábiles distintos y verificados, con fecha y evidencia diaria. Registrar inicio y fin de cada intento, método, ronda, acierto, errores, segundos, minutos de ambos equipos y motivo si se repite o sustituye. Conciliar duración y jornada. Repetir ambos métodos, conservar errores y esfuerzo. Referencias de par únicas tras normalización. Un agregado manual sin fechas no acredita la muestra.

**N08 · Prioridad de errores de ubicación.** E03_02 verifica identidad y agencia antes del cuerpo. En un contexto autorizado para acceder, 400 si el cuerpo es inválido, 403 si O o S intenta confirmar o habilitar llegada con cuerpo válido y 422 para punto público derivado del privado o falta de permiso exacto de dominio con cuerpo válido de R. Exacta confirmada por R sin navegación admite 200 con permiso y permitir_llegada falso. Nunca proyectar llegada en ese caso.

**N11 · Evidencia adecuada a cada cierre.** AC3 verifica once referencias, dos canales y retorno manual. PR46 acredita recuperación. S05 se comprueba en Actas y Simulaciones. S06 se prueba con Jornadas, Intentos y Casos. S08 requiere Agenda y disponibilidad humana ratificada. Una evidencia parcial no acredita los demás controles.

[Resolución y evidencia](../Resolucion.md) · [Casos vigentes](../trazabilidad/Aceptacion-43.csv)

## Condiciones de S3

Conservar NGINX, web, API, trabajador y datos privados de R3. D02 identifica la ficha de carga antes de B93, con alertas probadas en B92. D08 exige metas y mediciones de pérdida, paso a manual y recuperación. B94 concilia cortes posteriores al respaldo y lote en API y trabajador antes de B57. D17 requiere dos conformidades válidas para la misma candidata. Ver [arquitectura y operación](../Arquitectura-R3.md).

## Aplicación de los supuestos

Preparar datos sintéticos y comprobar los ocho críticos antes de B10. Mantener la arquitectura R3 y RN08 embebida. Verificar la misma política en API y trabajador para cada agencia.

D08 exige objetivos y pruebas de pérdida, retorno manual y recuperación. D12 acepta sólo el lote verificado. D17 exige dos firmas expresas posteriores a B59 y B60b. Un supuesto nunca las reemplaza.

**Caso de control S3** · Si se probó la versión V7 y el entorno cambió a V8, reabrir regresión y aceptación. Sin evidencia coincidente mantener B61 y B63 bloqueados, aunque las horas planificadas estén consumidas.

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

| ID | Alcance | Ejecución | Regla vigente de diseño |
| --- | --- | --- | --- |
| RN05 | Vigente | Backend y operación | La API verifica sesión, agencia y vínculo activo por acción. O prepara y reserva. R también gestiona vínculos, aprueba, oculta, libera, retira, cierra, reoferta y consulta importes privados. S sólo colabora donde fue asignado. Proteger al último R. |
| RN06 | Vigente | Backend y operación | Invitación aceptada genera vínculo pendiente. R usa activar para habilitar o reactivar y revocar para denegar o dar de baja. Revocada es terminal. Aplicar en la siguiente acción. Clerk verifica identidad. Excluir muestras de producción. Cambiar perfil conserva Activa. Exigir perfil, motivo y versión sin eliminar al último R. |
| RN08 | Acotada | API + RN08 + responsable | ZEN devuelve todos los faltantes por tipo. Campo exige ofrecida confirmada, casa cubierta confirmada, lote fracción y ofrecida confirmadas. La foto no es entrada. Sólo R aprueba. El backend exige mínimos comunes, vigencia, derechos y permiso textual. Las restricciones de base monetaria las aplica la API fuera del motor. |
| RN16 | Vigente | Backend y operación | Ofrecer sólo revisión aprobada, publicada y disponible. Reserva o cierre dejan estado mínimo sin acción de oferta. Ante duda o baja discordante frenar la oferta y conciliar. |
| RN23 | Acotada | Backend y operación | Ficha, mapa, QR, preparación y descarga requieren elegibilidad. En recuperación y antes de habilitar, releer en el primario versión, permisos y disponibilidad. Ante cambio caducar y omitir texto y URL. Ante incertidumbre, bloquear salida. Habilitada también caduca. GET proyecta caducada sin escritura. El reintento de copia nunca restaura material vencido. |
| RN28 | Manual | Responsables del piloto | Custodiar sólo muestras reconstruidas sin identificadores ni combinaciones que revelen compradores. Registrar custodio, acceso por función y retiro comprobado. Sin evidencia no cerrar B17. CRM diferido a B44 con D06 completa. |
| RN31 | Postergada | ZEN inactivo | Modelo inactivo en API y trabajador. No hay cruce de interesados ni explicación de coincidencias. B79 sigue diferida. |
| RN33 | Postergada | ZEN inactivo | Modelo inactivo. Sin novedades, avisos ni marcas por rebaja o reingreso. B80 sigue diferida. |
| RN42 | Acotada | Persistencia interna | Registrar la actividad de negocio junto al comando, fecha, actor y recurso cuando corresponda. Las comparaciones en sombra no producen actividad comercial. Un clic no constituye un negocio. Al descartar sin revisión registrar actividad de oferta y comando sin fila de publicacion. |
| RN46 | Acotada | Backend y operación | NGINX, web, API y trabajador separados en Docker, PostgreSQL con PostGIS privado. RN08 local con lote compatible por agencia y réplica. Sin acceso del navegador al motor ni a SQL. |
| RN47 | Vigente | Backend y operación | Detener ante cruce de agencias, dato privado, precio incorrecto u oferta retirada difundida. Conservar incidente. Exigir candidata y evidencia de ocho críticos, 43 pruebas y 18 evaluaciones. Sin B94 conciliado o con discrepancias no avanzar. Cotejar actas independientes para versión y ambos lotes. Nunca inferir firmas. |
| RN48 | Acotada | Backend y operación | Conciliar con ET_01 antes de reintentar con igual clave e intención. Restaurar SQL, archivos, permisos, trabajos y RN08 en conjunto. Contrastar pérdida, paso a manual y tiempo de recuperación contra metas acordadas. |
| RN49 | Vigente | Backend y operación | Original privado. Identidad inmutable por agencia, revisión de origen y archivo. Una revocación corta toda descarga nueva del archivo, incluso tras recuperación. Para reautorizar, cargar otro archivo. No se recuperan copias previas. La revisión de asociación puede diferir del origen dentro de la misma oferta. |
| RN50 | Manual | Responsables del piloto | B57 requiere B94 y B60b. B59 exige D08 y D12. Tras acordar D10, dos firmas D17 distintas y vigentes. B61 verifica alcance, versión y lotes contra actas externas. Cualquier cambio exige repetir evidencia y renovar actas antes de B63. Tráfico de producción reservado a D18. |

## API y permisos

| ID | Sprint | Perfiles | Método y ruta | Entrada → salida | Condición |
| --- | --- | --- | --- | --- | --- |
| ET_01 | R03 | R O S P | GET /api/v1/agencias/{agenciaId}/comandos/{clave} | - → 200 Resultado | Sólo autor autenticado y autorizado para el recurso original. Ausencia no prueba que falló la operación. Reintentar con la misma clave. |


## Modelo de datos

[Modelo completo](../datos/Modelo.md) · [Relaciones](../datos/Relaciones.csv) · [Contrato OpenAPI](../api/openapi.json)

### comando

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| persona_id | uuid | No | FK | Autor autenticado. |
| clave | uuid | No |  | Clave de idempotencia del cliente. |
| operacion | text | No |  | Identificador de operación API. |
| firma | text | No |  | Identidad del contenido y ruta solicitados. |
| estado | text | No |  | pendiente, confirmado o rechazado. |
| recurso_id | uuid | Sí |  | Resultado mínimo si existe. |
| codigo | integer | Sí |  | Estado HTTP definitivo. |
| version_resultado | bigint | Sí |  | Versión confirmada. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |
| politicas | jsonb | Sí |  | Sólo la decisión activa RN08 cuando corresponde, con versión y motivo. Sin hechos privados ni ejecuciones en sombra. |

### trabajo

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| comando_id | uuid | No | FK | Operación que generó la tarea. |
| tipo | text | No |  | Únicamente preparar_copia. No generar tareas de CRM, portales o planilla. |
| recurso_id | uuid | No |  | Archivo de la misma agencia verificado por el trabajador. No aceptar otros tipos de recurso. |
| estado | text | No |  | pendiente, procesando, completo o revision. |
| intentos | integer | No |  | Número de concesión creciente. Inicia en cero y aumenta en cada adquisición, incluso tras una expiración. |
| disponible_en | timestamptz | No |  | Fecha del próximo intento o vencimiento de la concesión si está procesando. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |


## Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| comando | agencia_id | agencia | id |
| comando | persona_id | persona | id |
| trabajo | agencia_id | agencia | id |
| trabajo | agencia_id, comando_id | comando | agencia_id, id |


## Estados y recorrido


[Mermaid editable](../diagramas/ET.mmd) · [Gráfico](../diagramas/ET.svg)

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



## Trabajo propio y compartido

Se conserva la imputación al titular de cada línea. Ver los tres criterios completos en el [backlog](../Backlog.md).

| Trabajo | Titular | Sprint | P | Horas | Criterio S3 |
| --- | --- | --- | --- | --- | --- |
| B01 · Decidir las once referencias | E02 | R01 | P0 | 17 | Clasificar las once referencias como verificadas para revisión u ocultas con motivo. Exigir fuente y fecha. Las 188 ha siguen ocultas ante duda. |
| B02 · Aislar las muestras | E04 | R01 | P0 | 10 | Separar ejemplos sintéticos de material de cartera. Sin conexión, las rutas de muestra no reaparecen ni sustituyen al catálogo. |
| B06 · Bloquear fichas ocultas | E02 | R02 | P0 | 16 | Una ocultación bloquea las vías de oferta y descarga controladas incluso desde una selección previa. Conservar gestión autorizada. |
| B07 · Frenar ofertas cerradas | E04 | R02 | P0 | 16 | Una reserva o cierre impide preparar y copiar. En el enlace visible sólo permanece el antecedente mínimo, sin monto privado. |
| B09 · Aceptar la contención inicial | ET | R02 | P0 | 18 | Exigir resultado, entrada, versión y constancia por los ocho críticos antes de B10. Los supuestos no son evidencia de contención. Bloquear estimaciones con ID, sprint u horas inválidas. Identificar la versión documental vigente. |
| B10 · Arrancar los servicios en Docker | ET | R02 | P0 | 27 | Verificar separación de NGINX, web, API y base privada. La autorización de cambios sensibles sigue siendo humana. |
| B12 · Ensayar el esquema de datos | ET | R02 | P0 | 24 | Cotejar 19 tablas, 198 campos, 55 relaciones y seis índices parciales. Probar integridad de archivo.revision_origen_id y persistencia del corte de acceso. Preparar el conjunto aislado de PR36 con una revisión histórica aprobada y un borrador. Verificar índice parcial y origen distinto de asociación. |
| B11 · Separar la API del frontend | ET | R03 | P0 | 26 | Comprobar el recorrido por NGINX. Una API no disponible no habilita contenido simulado ni expone la base al navegador. |
| B13 · Acordar roles y casos de referencia | E01 | R03 | P1 | 12 | Acordar acciones por rol y dos agencias, alcance anónimo, custodio y retiro por conjunto. Sin aval, sólo casos ficticios y privilegios denegados. Documentar custodia de muestras y cambio de perfil de Activa a Activa. |
| B83 · Automatizar entregas y reversión | ET | R03 | P0 | 28 | Registrar versión y vuelta a la última entrega sana. Tras incorporar RN08, incluir su manifiesto en la misma verificación. |
| B84 · Limitar conexiones y separar capacidad | ET | R03 | P0 | 27 | Verificar capacidad reservada de escritura y operación. Documentar el pico de conexiones y el margen real sin inventar cupos. |
| B85 · Instrumentar rutas y estado de las réplicas | ET | R03 | P0 | 27 | Correlacionar eventos por código opaco. Revisar que diagnóstico y trazas excluyan compradores, mensajes y coordenadas privadas. |
| B15 · Entrar al panel con Clerk | E01 | R04 | P0 | 29 | Tras autorización técnica, demostrar que sesión Clerk sin vínculo activo no abre el panel. Probar invitación aceptada pendiente y revocación. |
| B16 · Autorizar en la API por agencia | E01 | R04 | P0 | 27 | Traducir reactivación a activar y denegación a revocar. Rechazar origen incompatible. Revocada exige nueva invitación. Proteger al último R aun con concurrencia. Aplicar perfil con motivo y versión. Proteger al último R incluso ante dos degradaciones. |
| B17 · Probar el aislamiento de forma continua | E01 | R04 | P0 | 11 | Verificar PR01 y PR02, dos agencias y último responsable. Repetir AC1 al integrar cada recurso. Cero accesos de CRM o avisos. Reservar la dedicación diaria indicada en Agenda de S3. Sin custodio, alcance y retiro comprobado de las muestras no aceptar. Ejecutar AC5 y PR02. |
| B18 · Crear un inmueble y su primera oferta | E02 | R04 | P1 | 30 | Permitir alta de los seis tipos. Loteo sólo agrupador sin oferta propia. Local y departamento admiten borrador privado. Probar tipo desconocido y prohibición de publicación. Permitir oferta inicialmente sin revisión. Especificar su referencia ocupada y el descarte integrado en R08. |
| B22 · Separar punto privado y zona pública | E03 | R05 | P1 | 27 | Separar punto privado y público. Si se revoca, diseñar barrera sobre la versión publicada y probar proyección sin coordenadas privadas. Integración E02_13 en R08. Separar forma, rol y permiso de precisión según E03_02. |
| B23 · Verificar la entrada real | E03 | R05 | P0 | 19 | Distinguir modificación de borrador y baja de acceso vigente. Ante riesgo O/S escalan a R. Sólo R confirma entrada y corta publicación. Probar contrato en R05, comando en R08 y enlaces en R09. 400 por forma, 403 por rol, 422 por falta de permiso preciso y 200 para exacta permitida sin navegación. |
| B75 · Empaquetar ZEN en la API y el trabajador | ET | R06 | P0 | 23 | Comprobar localmente el mismo paquete RN08 en API y trabajador. Mantener RN31 y RN33 sin ejecución. |
| B76 · Aislar y versionar las decisiones | ET | R06 | P0 | 23 | Separar error estructural 400, tipo válido no difundible 422 al escribir y dependencia de política no disponible 503. Persistir sólo huella, versión y códigos. |
| B77 · Modelar mínimos por tipo en RN08 | E02 | R06 | P0 | 22 | Validar Entrada y Salida de RN08-S2.1. Z05 pide cubierta aun con foto, Z06 admite texto, Z08 lista fracción y ofrecida, Z09 sólo ofrecida. Ensayar 9 × 2 por agencia. |
| B78 · Ensayar fallas y reversión del paquete | ET | R06 | P0 | 16 | Ante error de RN08, bloquear exhibición dependiente. Probar reversión a lote sano sin impedir ocultar, rechazar o retirar con controles propios. Preparar en adaptador los cuatro escenarios de PR22. Completar con E02_13 en R08. |
| B87 · Reclamar trabajos pendientes en forma atómica | ET | R06 | P0 | 30 | Un único trabajo de copia por intención y revisión. Un intento vencido no confirma. Registrar efecto y comando juntos. |
| B86 · Preparar almacenamiento privado de objetos | E07 | R07 | P0 | 29 | E07_01 exige X-Revision-Id. Validar borrador, agencia y oferta. Repetir clave y contenido no duplica. Otra revisión con la misma clave da 409. Distinguir revisión de origen y de destino sin alterar la histórica de PR36. |
| B88 · Preparar derivados en segundo plano | E07 | R07 | P1 | 21 | Confirmar sólo el intento vigente, sin baja, de la revisión de origen. Si R revocó en Pendiente, el intento actual y el vencido quedan sin efecto. Una copia y varios destinos de la misma oferta. Verificar ambos permisos al revocar. |
| B26 · Preparar fotos y portada | E07 | R07 | P1 | 26 | Vincular dos revisiones de una oferta al mismo archivo. Rechazar cruce de oferta o agencia. Revocar afecta a ambas. No confundir listo con autorizado. PR36 usa la histórica y el único borrador precargados en B12. Asociar la foto histórica al borrador. PR21 completa en R08 y PR39 en R09. |
| B27 · Restringir la descarga de archivos | E07 | R07 | P0 | 30 | Comprobar acceso en adaptador y anulación pendiente. PR14 y PR39 verifican descarga anterior mediante E04_03 en R09. |
| B28 · Revisar la vista previa | E02 | R08 | P1 | 28 | Con faltantes devolver previa sin ficha. La escritura 422 conserva estado y publicación. No confundir rechazo de validación con rechazo editorial. Sin foto admitir texto autorizado. Probar casa por ha y verificar el ciclo editorial de la foto en PR21 tras integrar B29. |
| B29 · Publicar una versión aprobada | E02 | R08 | P0 | 28 | Probar barrera de acceso e inmutabilidad de revisión. RN08 se exige al aprobar y mostrar. Fallas de ZEN permiten rechazar, ocultar o proteger. Verificar HTTP público en R09. Ejecutar PR22 con orígenes correctos y verificar permiso preciso, aprobación de sucesora y PR21. |
| B30 · Reservar y liberar | E05 | R08 | P0 | 25 | Sólo publicada disponible admite reserva por R u O. Ocultar no libera. En oculta reservada, R puede liberar o consumir al cerrar. No retirar con reserva. En R08 comprobar internamente el estado mínimo. PR40 abre el enlace real en R09. |
| B32 · Retirar la publicación | E02 | R08 | P0 | 13 | Resolver reserva aun estando oculta antes de retirar. Proteger ubicación sin esperar liberación ni ZEN. Probar corte interno. Respuesta pública se verifica en B89. Descartar con retirar incluso sin revisión. Conservar comando y actividad. PR22 cubre cuatro acciones independientes. |
| B33 · Abrir una ficha con marca propia | E04 | R09 | P1 | 28 | Completar PR03, PR04 y PR08 sobre E04_01/02. Contrastar versión, protección, reserva, cierre, 404 oculta y 410 retirada. Cerrar la lectura pública de reservas, cierres y reofertas de B30/B31 con PR40 en B89. |
| B36 · Conservar QR e impresión existentes | E04 | R09 | P1 | 11 | Impresión de navegador sólo desde oferta elegible. El QR no redirige a la reoferta. Una retirada bloquea una impresión comercial nueva. |
| B89 · Demostrar acceso puntual y vigencia del QR | E04 | R09 | P0 | 21 | Cerrar pruebas públicas diferidas de B27, B29 y B32 mediante PR03/04/08/14/39/40. Conservar enlaces previos y evidencia de descarga tras revocar. Repetir en B57. Adjuntar PR40 con 410 retirado, 404 oculto, estados mínimos y reoferta. Incluir PR08 y repetir en B57. |
| B91 · Controlar presión por agencia y ruta | ET | R10 | P0 | 27 | Una agencia saturada no agota el margen para bloquear una oferta ni impide operar a la otra. Conservar evidencia del ensayo. |
| B37 · Armar la respuesta | E04 | R10 | P1 | 27 | Vista previa completa con texto y url. El saludo de catálogo es sólo local y queda fuera del cuerpo y de las trazas. El 201 no detiene el reloj. Caducar también una respuesta ya habilitada. Releer nunca entrega contenido previo tras invalidación. |
| B38 · Comprobar vigencia al salir | E04 | R10 | P0 | 25 | Recuperar y revalidar antes de copiar. Cualquier cambio de versión, estado, derechos o precisión invalida. Medir hasta la primera habilitación correcta. Cancelar sin texto ni enlace. PR10 tras habilitación y antes de ella. Recuperar devuelve 200 caducada. Copiar una preparación inválida da 409 sin material con clave nueva o anterior. |
| B39 · Demostrar el circuito comercial | E04 | R11 | P1 | 22 | Recorrer campo, casa y lote individual en dos teléfonos. Los tres ejemplos no cuentan automáticamente como los doce pares de B63. |
| B81 · Revalidar trabajos y cambios de versión | ET | R11 | P0 | 18 | Simular revocación de pendiente y vencer la concesión. Tanto el intento demorado como el sustituido deben fallar. Al revertir RN08 no usar una decisión vieja. |
| B82 · Comparar resultados en modo sombra | ET | R11 | P0 | 15 | Comparar las 18 filas con el lote asignado y la candidata. API y trabajador deben coincidir. Sombra sin escrituras comerciales. Toda diferencia bloquea B59. |
| B48 · Recuperar tareas sin repetir efectos | ET | R11 | P0 | 16 | Reclamar tras vencimiento y conservar un solo efecto válido. Dejar a conciliación los resultados inciertos, sin crear otra intención. |
| B54 · Restaurar base y archivos | ET | R11 | P0 | 29 | Acordar umbrales antes de aceptar el ensayo. Restaurar base y versiones de objetos aisladas. Medir pérdida y tiempo, cotejar permisos y diferencias. |
| B55 · Simular fallos parciales | ET | R12 | P0 | 29 | Cronometrar retorno manual y recuperación. Una reserva incierta se consulta por ET_01 antes de repetir con igual clave. Sin confirmación no ofrecer. |
| B92 · Crear paneles y alertas operativas | ET | R12 | P0 | 24 | Adjuntar ficha de carga D02 para B93 con umbrales por ruta, canal, guardia y evidencia. Medir p50/p95/p99, CPU, errores, espera, filas, bytes, edad, intentos, pérdida de concesión y última restauración. |
| B93 · Ensayar saturación y recuperación de colas | ET | R12 | P0 | 30 | Exigir ficha de carga D02 aprobada antes de medir. Probar aislamiento de cupos, latencia de baja en A, lectura de B, 429/503, reintentos con límite y recuperación de cola. Sin límites registrar pendiente. |
| B94 · Verificar una recuperación integral del piloto | ET | R12 | P0 | 28 | Medir contra tres límites D08 y conciliar copias, cola y versión RN08, revocaciones y barreras de ubicación con el registro posterior al respaldo. Ante duda mantener aislamiento y bloquear B57. PR46 sólo acredita recuperación. Asociar resultado y D08 a la misma versión de B59. |
| B60b · Ensayar operación y vuelta al circuito manual | E09 | R13 | P1 | 12 | Tras B56 repetir alta, cambio, baja y retorno en dos canales simulados. Un comprobante faltante queda pendiente. Adjuntar AC3 antes de B57. Reservar la dedicación diaria indicada en Agenda de S3. AC3 acredita sólo once referencias, dos canales y vuelta manual. |
| B57 · Regresión del piloto de respuestas | ET | R13 | P0 | 29 | Misma candidata en los ocho críticos, A01–A10, 43 casos con AC3 y 18 evaluaciones RN08. Exigir B94 conciliado y evidencia de las 49 operaciones. Bloquear diferencias. Adjuntar resultados PR40, AC5, PR22 y PR10 ampliados. AC3 sólo prueba retorno manual. Diferenciar comprobaciones del libro y de disponibilidad. |
| B59 · Aceptar la candidata del piloto acotado | ET | R13 | P0 | 31 | Acta única por candidata con B57/B94 y retorno B60b. Conciliar D08 y lote D12 por agencia en API y trabajador. Cambiar candidata invalida el cierre anterior. Cotejar Actas D12 y B59 contra versión y ambos lotes. Cualquier diferencia exige regresión y actas nuevas. |
| B61 · Autorizar el ensayo con Romero | ET | R13 | P1 | 19 | Exigir soporte y fechas, D10 cerrado antes de firmar, B59 y B60b aceptados y dos referencias D17 de Romero y titular para la candidata vigente. Sin ellas no iniciar B63. Cotejar las cinco filas de Actas y dos firmas normalizadas distintas. Definir jornadas y horas en D10 antes de las firmas. Revisar disponibilidad. |
| B63 · Comparar doce respuestas | E04 | R14 | P1 | 25 | Doce códigos únicos, cuatro por tipo y alternancia. Durante diez días hábiles registrar ambos métodos por intento, tiempos positivos, referencias, errores y minutos incluso fallidos. Un incidente crítico detiene la prueba. Jornadas distintas con evidencia. Registrar fecha, inicio y fin. Comprobar segundos y referencias normalizadas, sustituciones y repeticiones. |
| B64 · Decidir la continuidad | E09 | R14 | P1 | 18 | Con B63 aceptado, cotejar intentos, doce pares y días. Anotar por separado alta, abono y soporte. Decidir con Romero después del corte. Sin evidencia suficiente diferir el dictamen. Verificar al menos diez días hábiles completos coincidentes con la bitácora y las fechas de los intentos. Sin evidencia no decidir favorablemente. |

## Pruebas de aceptación

| Caso | Sprint | Preparación | Resultado |
| --- | --- | --- | --- |
| PR06 · Confirmación perdida | R08 | El servidor confirma la reserva pero el dispositivo no recibe la respuesta. Consultar la clave y repetir el mismo pedido con idéntica clave y versión. | El usuario autorizado recupera el mismo ID de reserva. Si el contenido cambia con esa clave, se recibe 409. |
| PR20 · Política aislada | R11 | Agencias A y B comparten una referencia. Alternar contextos en la misma conexión y revocar el vínculo en A. | Se deniega la consulta en A. B sólo usa su lote asignado. |
| PR22 · Denegación y salida segura | R08 | R con versión vigente y RN08 ilegible. Una oculta para mostrar, tres publicadas independientes sin reserva para ocultar, retirar y proteger ubicación. Sin barrera previa. | Mostrar da 503 y sigue oculta. Las otras tres dan 200 sin llamar a ZEN y quedan oculta, retirada y oculta con barrera. Comparar versiones y traza. |
| PR30 · Modo sombra | R11 | Comparar en sombra los casos de RN08 para ambas agencias con versión registrada. Introducir una discrepancia controlada. | Registrar diferencia técnica sin actividad comercial. Resolverla antes de D12. No ejecutar RN31 ni RN33. |
| PR32 · Promoción y reversión | R08 | Interrumpir la promoción del lote RN08 y verificar retorno. Probar adaptador en R06 y confirmar con API en R08. | Paquete RN08 incompatible. Detener promoción y volver al lote anterior. Repetir con los otros modelos al reincorporarlos. |
| PR33 · Entrega defectuosa | R03 | Versión candidata y anterior estable Inyectar fallo de contrato o lote al promover | El tráfico se mantiene en la versión sana y se documenta reversión |
| PR34 · Reutilización de conexión | R04 | Usar un recurso real de prueba homónimo en A y B. Reutilizar conexión, revocar en A y consultar ambos perfiles y recursos. | Denegar el recurso de A tras revocar. Conservar el de B sin contaminación del ámbito. |
| PR35 · Exportador fuera de servicio | R12 | Desconectar el colector durante una escritura y revisar por clave. El panel comercial está fuera de alcance. | Detener el exportador y verificar escritura con ET_01. Sin datos personales ni efectos duplicados. Repetir con el panel y Loki al incorporarlos. |
| PR36 · Original y copia | R07 | Precargar aprobada histórica con foto autorizada y un único borrador de la misma oferta. Asociar esa foto al borrador. En otra carga usar X-Revision-Id, interrumpir y repetir, omitir cabecera, probar ajena y clave con intención distinta. | 400 si falta cabecera. Rechazo sin efectos si es ajena. 409 al cambiar intención. Un origen y una copia privada, ninguna exposición del original. Conciliar huérfanos y comprobar límites de asociación. No modificar la histórica. Completar flujo real en PR21. |
| PR37 · Atomicidad | R08 | Abortar una carga antes de confirmar la tarea de copia. Repetir la prueba con la aprobación y su actividad. | Abortar la transacción que registra una carga y su tarea de copia. Repetir con éxito una sola vez. Verificar también la atomicidad de publicación y actividad. |
| PR38 · Concesión vencida | R11 | Vencer la concesión de un derivado y reclamarlo de nuevo. Intentar completar primero con el intento vencido. | Reclamar dos veces el trabajo de una imagen tras vencer la concesión. El primer intento no confirma y queda una sola copia. |
| PR39 · Revocación durante procesamiento | R09 | Pausar copia en Pendiente. R revoca con evidencia. Reanudar intento y simular confirmación vencida. Repetir con archivo autorizado usado en dos revisiones. | Ambos intentos pierden la confirmación. Estado Revocado terminal. Ningún enlace sirve imagen, incluso el anterior. Mantener sólo texto elegible. |
| PR43 · Agencia saturada | R10 | El cupo de búsquedas de A está agotado Consultar en B y reservar o retirar en A | Se controla el exceso con 429. La capacidad reservada permite las escrituras habilitadas y la lectura en B |
| PR44 · Guardia y métricas | R12 | Se conoce la línea base Atrasar la cola y agotar conexiones de lectura de prueba | Se correlaciona el incidente, se activa la alerta y se acredita la recuperación sin exponer datos del usuario |
| PR45 · Carga interrumpida | R12 | Exigir ficha D02 vigente y alertas B92. Saturar cargas de A, ocultar en A, consultar en B, interrumpir trabajador y recuperar concesión. | Comparar tiempos con ficha. 429 por cupo y 503 ante dependencia indispensable. La baja conserva capacidad. Un intento vencido no confirma. Guardar métricas antes, durante y después. |
| PR46 · Restauración conjunta | R12 | Restaurar copia previa a revocación y protección de acceso. Conciliar registro de bajas posterior, archivos, permisos, cola y manifiesto. Medir tres umbrales D08. | Antes de abrir, verificar que no aparecen copias revocadas, ubicaciones protegidas ni versiones inconsistentes. Sin registro suficiente o metas aprobadas no cerrar B94. |
| AC1 · Acceso a funciones aplazadas | R04 | Verificar que las 31 operaciones excluidas y las tareas aplazadas estén fuera de servicio incluso por acceso directo. Repetir al integrar y en R13. | Probar accesos directos y tareas de seguimiento, importación, avisos y video. No se aceptan, ni se guardan contactos ni se envían mensajes. |
| AC2 · Salida sin pedido | R10 | Intentar por separado pedido, destinatario, canal y saludo en copia y cancelación. Probar una salida habilitada válida y otra cancelada. | 400 para campos adicionales. Copiar sólo con texto y enlace tras releer. Cancelar omite ambos. Sin saludo en red ni trazas y sin emitir contacto. |
| AC3 · Planilla y canal manual | R13 | Ensayar alta, cambio, baja y retorno con once referencias y dos canales de prueba. Una baja sin evidencia permanece pendiente. | Verificar once referencias en dos canales de prueba. Identificar titular, suplente, plazo y evidencia de cada baja. Una sin constancia sigue pendiente. Volver sin reactivar ofertas. |
| AC6 · Inventario y tipos no publicables | R08 | Crear los seis tipos, listar y consultar activos y ofertas con códigos iguales en A y B. Repetir primera oferta y referencia reservada. Abrir borrador, recuperar versión previa, intentar enviar y mostrar. | Sin cruce ni referencia duplicada. Loteo no abre oferta. Local y departamento sólo privados. Tipo desconocido 400, tipo fuera de piloto 422 al difundir, política no disponible 503. Conservar versión previa. |

## Decisiones pendientes

| ID | Ventana | Decide | Qué confirmar |
| --- | --- | --- | --- |
| D01 | R01 | Producto y Romero | Verificar las once fichas, en especial la de 188 ha, el evento de reserva, los responsables y el respaldo de cierre. No se supone que las fichas estén vigentes. |
| D02 | R01 | Responsable técnico | Responsable técnico debe identificar recursos, aprobar cambios sensibles y adjuntar las pruebas de aislamiento y recuperación. No se presume acceso ni entorno listo. Aprobar antes de B93 la ficha de carga por agencia, operación y versión. |
| D03 | R03 | Romero y Coevo | Completar canal, nombre, identificadores, matriz por persona, suplente y autorización técnica de acceso. Comprobar revocación y protección del último R. |
| D06 | R03 | Romero y Coevo | Acordar finalidad, campos, custodio, repositorio, acceso, fecha de retiro y comprobación sobre copias. Hasta entonces sólo casos sintéticos internos. Identificar custodio, permisos y evidencia de retiro comprobado. |
| D04 | R04 | Romero y producto | Romero y Producto deben ratificar mínimos, etiquetas, monedas y bases, derechos, precisión y ejemplos por tipo. No inferir autorización sobre ninguna ficha individual. Acordar seis tipos, retiro de acceso, revisión de origen, redondeo y filtros. Ratificar exclusión por ha en casa y tratamiento de exacta sin llegada. |
| D05 | R08 | Responsable comercial | Validar texto por estado, hechos y respaldo de cierre directo, rol, liberación, impresión y límite de salida. Un supuesto de diseño no autoriza cierres reales. Validar matriz comercial, cierre sólo en publicada disponible si es directo y saludo local. |
| D07 | R11 | Operación de Coevo | Operaciones confirma con Romero la fuente, dos canales de ensayo, responsables, suplencias, plazos y comprobantes. Canal sin dueño o sin verificación queda pendiente. |
| D08 | R11 | Responsable del servicio | Faltan los tres umbrales, horario, contacto de soporte, suplente, escalamiento, mediciones y aceptación del servicio. Sin límites ratificados no se declara cumplimiento. |
| D10 | R13 | Producto y Romero | Acordar casos, sustituciones, orden, criterio de error, meta, agenda y decisor económico. Los importes, las mediciones y la voluntad de pago siguen desconocidos. Ratificar reloj hasta E04_06 y ventana posterior al corte. Ratificar días completos, feriados, protocolo de sustitución y cronometraje. |
| D12 | R13 | Producto, Romero y técnica | Faltan lote y versión por agencia, cotejo de casos, prueba de retorno y conformidad de Producto, Romero y técnica. B59 requiere aceptación real del lote. El ejemplo RN08-S2.1 queda pendiente de ensayos en ambos servicios. Acreditar cada lote de API y trabajador, con ambas asignaciones en el acta. |
| D17 | R13 | Romero y titular del servicio | No hay firmas ni permiso de inicio en esta edición. Faltan actas de D08, D10 y D12, alcance, fechas, suplentes, autoridad de detención y dos conformidades. Sólo ensayos internos autorizados. Exigir ambas conformidades para la misma versión y período. Renovar la aprobación al cambiar versión o lote. Exigir referencias normalizadas distintas. |
