# API del ensayo · Perfil de 14 sprints · S3

**R14 · S3 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](../Supuestos.md) · [Reglas](../Reglas.md) · [Backlog](../Backlog.md) · [Casos de RN08](../Publicacion.md)

[Índice](../LEEME.md) · [OpenAPI 3.1](openapi.json) · [Impacto de las 80 operaciones](Matriz-80.csv) · [Matriz por rol](Permisos.csv) · [55 ejemplos de validación](Casos-contrato.json)

Esta edición propone un subconjunto para un entorno aislado. Se mantienen identificadores y rutas de referencia bajo /api/v1. El documento no promete compatibilidad con un consumidor del contrato completo. No reemplazar silenciosamente una API desplegada. Si conviven clientes de perfiles distintos, separar su entorno o acordar una versión compatible antes de publicar.

**Alcance.** 49 operaciones, 84 esquemas alcanzables, 31 operaciones fuera del piloto. E06, E08 y E09 no exponen rutas. E02 omite sugerencias y E07 omite el video. Verificar el bloqueo en interfaz, API, exportaciones y trabajadores. No ofrecer una respuesta de éxito vacía para simular una integración. Una operación fuera del contrato no autoriza acceso por otro medio.

R responsable de agencia · O operador · S soporte asignado · V visitante del catálogo de ensayo · U identidad autenticada · P plataforma. El asterisco indica acción restringida. No hay permiso por herencia de un rol a otro.



## Cambios de esta edición

Se conserva /api/v1 con perfil aislado 1.4.0-piloto.r14-s3. Los límites de Ficha y VistaPrevia son más estrictos. Los clientes deben comprobar compatibilidad antes de adoptar el perfil. Continúan las 49 operaciones activas, X-Revision-Id en E07_01 y el cuerpo cerrado de E04_06. [Cobertura](Cobertura-80.csv) · [Pruebas de dominio](Pruebas-dominio.csv).

**N02.** En PR22 usar cuatro ofertas independientes de tipo admitido, con versión vigente, sin reserva, con R habilitado y sin barrera previa. Una oculta para mostrar y tres publicadas para ocultar, retirar y proteger ubicación. Con lote ilegible sólo mostrar consulta RN08 y devuelve 503 sin cambio. Las otras tres devuelven 200 y quedan oculta, retirada y oculta con barrera.

**N03.** Una preparación habilitada caduca ante vencimiento o pérdida de vigencia por versión, disponibilidad, precisión o derechos. E04_05 autorizado devuelve 200 con estado caducada sin texto ni url. El GET proyecta ese estado sin escribir. La mutación invalidante registra la caducidad y aumenta versión cuando corresponde. E04_06 no reproduce una copia vencida ni al reintentar la misma clave. Requiere nueva preparación. Una copia local anterior no puede retirarse.

**N04.** Descartar significa E02_13 con accion retirar y motivo desde Borrador disponible. Sólo R, con versión y clave. Puede no existir revisión. Cambiar a Retirada y conservar referencia, comando y actividad de oferta descartada en una transacción. Sin revisión no insertar publicacion ni simular una FK. Si hay borrador, conservarlo inmutable y registrar retirar con su ID. Con revisión enviada, resolverla antes o devolver 422. Repetir la misma intención no duplica el hecho. La referencia retirada responde 410 neutro.

**N05.** Supuesto D04 pendiente. En casa admitir total informado o consulta expresa. Con base ha, aun con ofrecida_m2, conservar borrador y devolver previa con base_no_admitida sin ficha. Enviar, aprobar o mostrar falla con 422. Campo y lote pueden usar ha con ofrecida confirmada. El backend calcula, sin sustituir cubierta ni terreno. max_ha excluye casas y bases no comparables, max_total compara importes conocidos. Mapa y lista comparten resultado.

**N07.** PR36 usa en R07 datos sintéticos precargados en B12 con una revisión histórica aprobada y un solo borrador de la misma oferta. La foto histórica ya autorizada se asocia al borrador, sin alterar la histórica. Probar la carga nueva en el borrador por separado. En R08 completar el ciclo real de aprobación y copia por E02_12 y E02_08. En R09 comprobar PR39. El origen de archivo es inmutable y foto_revision identifica cada destino.

**N08.** E03_02 verifica identidad y agencia antes del cuerpo. En un contexto autorizado para acceder, 400 si el cuerpo es inválido, 403 si O o S intenta confirmar o habilitar llegada con cuerpo válido y 422 para punto público derivado del privado o falta de permiso exacto de dominio con cuerpo válido de R. Exacta confirmada por R sin navegación admite 200 con permiso y permitir_llegada falso. Nunca proyectar llegada en ese caso.

**N09.** En R08 B30 y B31 comprueban proyecciones internas. En R09 B33 y B89 ejecutan PR03, PR04, PR08, PR14, PR39 y PR40. Comprobar 404 oculta, 410 retirada, estado mínimo al reservar o cerrar, referencia nueva sin redirección y descarga revocada. Repetir sobre la candidata en B57.

**N10.** E01_13 admite accion perfil de Activa a Activa por R, con perfil nuevo, motivo, clave y versión. Verificar el último responsable dentro de la transacción. Ausencia del perfil requerido da 400, versión obsoleta 409 y origen o degradación no permitidos 422. Los cambios rigen en la siguiente solicitud.

### E03_02 en orden de evaluación

| Acceso | Precondición | HTTP | Efecto |
| --- | --- | --- | --- |
| Identidad o acceso general inválido | Cualquier cuerpo | 401 o 403 | No procesar datos de dominio |
| Actor con acceso | Exacta sin entrada o confirmar_entrada falso, o navegación sin exactitud | 400 | Corregir cuerpo |
| O o S | Cuerpo válido que confirma o habilita llegada | 403 | Sólo R confirma |
| R | Versión obsoleta o conflicto de intención | 409 | Recargar y conciliar |
| R | Cuerpo válido sin permiso de precisión exacta o con zona derivada del punto privado | 422 | No guardar. Exigir respaldo verificable |
| R | Entrada confirmada y permiso de precisión, permitir_llegada falso | 200 | Guardar. Sin llegada ni navegación pública |
| R | Entrada confirmada, permiso preciso y navegación expresa | 200 | La llegada sólo se proyecta en ficha elegible |

### Validación de la proyección

VistaPrevia sin faltantes exige ficha. Si el estado no admite esa proyección, incluir un código de motivo y omitir ficha. La solicitud de revisión y la validación del precio son independientes de los permisos para exponer la oferta. El backend valida el total exacto antes del redondeo. Una Ficha admite hasta 30 imágenes y 12 destacados. T-S3-17 demuestra por qué la validez de forma no basta para un total calculado.

## Reglas comunes

- Obtener identidad verificada y agencia activa para la acción. Las tres consultas públicas de E04 se ensayan con cartera y datos institucionales controlados. No exponer la base o un catálogo de clientes reales. Para R, O y S la autorización es local. P no obtiene permisos comerciales. U sólo actúa sobre su identidad o invitación.
- Las escrituras tienen Idempotency-Key. Las que modifican un agregado identificado usan X-Version-Esperada cuando lo indica el contrato. En E04_04 la versión de la oferta viaja en el cuerpo. En E04_06 la cabecera versiona la preparación y el backend relee la oferta antes de copiar.
- Misma clave y misma intención devuelven el resultado conciliado sin repetir el efecto. No reproducir texto que perdió vigencia. Misma clave con contenido distinto o edición obsoleta corresponde a conflicto. Ante resultado incierto consultar ET_01 si el autor conserva permiso. Un 404 no demuestra ausencia de escritura. En E01_10 sin membresía activa, reintentar con la clave original según el contrato de invitación. P concilia el alta con el ID propuesto.
- Fallos del cuerpo o campo excluido dan 400. Aplicar 401 o 403 según identidad y permiso, 404 o 410 según visibilidad y retiro, 409 por conflicto y 422 por regla donde se declare. La saturación controlada devuelve 429. Ante pérdida de una dependencia indispensable, 503. Preservar no-store en respuestas privadas o revocables.
- Los sprints de integración por operación son una asignación propuesta a partir del backlog. La prueba de aceptación se repite sobre la candidata en R13.
- La consulta de mapa interpreta bbox como oeste, sur, este, norte en SRID 4326, sin cruce del antimeridiano. Límite 25 por defecto y máximo 100. Conservar cursor, orden y semántica al pasar de mapa a lista. Un cursor ajeno a los filtros da 400. El catálogo puede seguir si falla el proveedor de mapas y la base confirma los datos.

## Ejemplo de preparación y salida

Con credenciales autorizadas y clave de idempotencia nueva, E04_04 admite una oferta y su versión. Un 201 sólo prepara la respuesta. Usar luego el identificador devuelto y la versión de la preparación en E04_06.

```json
{
  "oferta_id": "00000000-0000-4000-8000-000000000001",
  "version_oferta": 7
}
```

El segundo comando lleva su propia clave y un cuerpo de copia local. El enlace y el texto se recomponen únicamente tras comprobar la vigencia.

```json
{"accion": "copiar"}
```

Si la oferta se reservó entretanto, la preparación anterior no habilita la copia. Si se cancela, la respuesta no incluye texto ni enlace. No admitir pedido_id, destinatario ni la acción whatsapp en este perfil. La prohibición de envíos es funcional. Una vez copiado un texto, no es posible retirarlo de un dispositivo ajeno.



## Contrato funcional E01

E01_13 exige R, versión, clave y motivo. Un verbo desconocido da 400. Un origen incompatible da 422 y la versión vieja da 409. Comprobar el último R en la misma transacción. P administra la agencia sin recibir inventario. La suspensión debe cortar también accesos públicos y trabajo comercial.

| Origen | Acción API | Resultado | Condición |
| --- | --- | --- | --- |
| Pendiente | activar | Activa | Verificar identidad y perfil |
| Pendiente | revocar | Revocada | Denegación previa al acceso |
| Activa | suspender | Suspendida | Cortar acceso en la siguiente acción |
| Activa | perfil | Activa | Exigir perfil nuevo y preservar último R |
| Suspendida | activar | Activa | Reactivación con verificación |
| Activa o suspendida | revocar | Revocada | Salida definitiva |
| Revocada | Ninguna | Revocada | Exigir nueva invitación |


## Contrato funcional E02

Guardar no requiere el mínimo de publicación. Un dato inválido da 400. En la previa, listar todos los faltantes y omitir ficha si hay alguno. Al enviar o aprobar, un 422 conserva el estado inicial y la publicación anterior. Rechazada corresponde sólo a un rechazo motivado de R. Para mostrar se exige RN08 vigente. Una política necesaria indisponible da 503. Ocultar, retirar, proteger ubicación y rechazar continúan disponibles. Los derechos y la elegibilidad se controlan fuera de ZEN.

| Tipo | Alta | Oferta | Mínimo de RN08 | Difusión |
| --- | --- | --- | --- | --- |
| Campo | Sí | Sí | Ofrecida confirmada | Sí |
| Casa | Sí | Sí | Cubierta confirmada | Sí |
| Lote individual | Sí | Sí | Fracción y ofrecida confirmadas | Sí |
| Loteo | Sí, agrupador | No | No aplica | No |
| Departamento | Sí | Privado | No evaluar | No |
| Local | Sí | Privado | No evaluar | No |

Un loteo es un agrupador, sin primera oferta ni recorrido de publicación. En local y departamento la previa devuelve tipo_fuera_piloto sin ficha. Impedir envío, aprobación y exhibición con 422 sin evaluar el motor. Registrar la decisión si hay un conflicto de estado. Ver [barrera sobre el acceso](../modulos/E03.md).


## Contrato funcional E03

**Cuando se retira el permiso de ubicación exacta**

1. O o S informa al R de guardia sin copiar coordenadas privadas al registro de soporte. Escalar al suplente si no responde. Si el riesgo persiste, suspender el canal afectado por el procedimiento de contingencia. La alerta por sí sola no cambia permisos.
2. R solicita proteger_ubicacion por E02_13, con motivo, versión de oferta e idempotencia. Desde publicada u oculta, registrar el evento en publicacion con la revisión pública y su versión resultante. Mantener Oculta, incrementar versión comercial e invalidar preparaciones juntos. No consultar ZEN. En conflicto recargar y repetir con la intención actual. Si no se puede verificar vigencia, interrumpir la entrega.
3. Toda lectura controlada consulta elegibilidad en el primario. Hasta aprobar una sucesora aproximada, prohibir mostrar la protegida, también después de restaurar. Mientras está oculta devolver 404 público. Editar un borrador por sí solo no produce ese corte.
4. R valida punto público independiente y sin llegada, confirma difusión de la nueva revisión y la aprueba. Sigue oculta hasta mostrar expresamente. Para volver a exacta exigir una revisión posterior con nueva autorización y entrada confirmada. Nunca calcular el portón desde el contorno. Ver [invariantes](../datos/Modelo.md).


## Contrato funcional E04

**Qué se mide.** E04_04 y E04_05 devuelven texto y url cuando la preparación está preparada o habilitada. La revisión humana precede a E04_06. Al copiar, releer en el primario. Un cambio de precio, permiso, ubicación o disponibilidad obliga a descartar y preparar de nuevo. En el instante en que la respuesta habilitada correcta trae texto y enlace finaliza el tiempo. enlace representa la misma dirección vigente que url. No se requiere enviar. Cancelar siempre omite el contenido. El saludo predefinido sólo se compone localmente y no se transmite.

**Filtros monetarios.** Comparar sin redondear y sin conversión. max_total y max_ha requieren moneda. Si se indican ambos, aplicar la intersección. max_ha sólo acepta base por ha. Un total conocido no permite deducir precio por ha. Excluir consulta expresa de los filtros monetarios. min_m2 y max_m2 exigen medida. minimo_exclusivo exige min_m2. Siempre respetar la clase. Combinación incompleta o rango invertido da 400. Una dependencia obligatoria caída da 503.

**Presentación.** Calcular con decimales exactos. Mitad hacia arriba a dos decimales para mostrar. Con 15.000 m² a USD 100,01/ha el total 150,015 supera 150,01 y se muestra como 150,02. Omitir total si es menor de 0,01 y conservar el precio unitario. Un total que no cabe en Importe impide enviar o aprobar con 422. Estas convenciones requieren D04.


## Contrato funcional E05

**Hipótesis D01 y D05.** Toda fecha efectiva es no futura y la clase de cierre debe corresponder a la operación. Consumir la reserva y cerrar es una operación atómica. Sin reserva exigir el respaldo en el acta externa por oferta y fecha. Una oculta reservada nunca se hace visible por liberar o cerrar. Una retirada no se reabre. El nuevo negocio requiere otra referencia.

| Visibilidad | Disponibilidad | Reservar | Cierre directo | Con reserva | Retiro por R |
| --- | --- | --- | --- | --- | --- |
| Borrador | Disponible | No | No | No | Sí, retirar equivale a descartar por R |
| Publicada | Disponible | R u O | R con respaldo | No | Sí |
| Publicada | Reservada | No | No | R libera o consume al cerrar | Resolver antes |
| Oculta | Disponible | No | No | No | Sí |
| Oculta | Reservada | No | No | R libera o consume sin desocultar | Resolver antes |
| Publicada u oculta | Vendida o alquilada | No | No | No | Sí, sin borrar cierre |
| Retirada | Sin reserva activa | No | No | No | Terminal |

Denegar combinaciones no enumeradas. Sólo R consulta importes privados por E05_06 o añade versiones mediante E05_07 con motivo. Una venta sin monto queda pendiente. Conservar las versiones previas y la evidencia de corrección. Una versión vieja produce 409. Un alquiler no admite importe de venta.


## Contrato funcional E07

**Origen y derechos.** Crear primero la revisión de trabajo. E07_01 exige X-Revision-Id, agencia local, autenticación y clave. Verificar borrador editable antes de la carga. Conservar revisión de origen, huella del contenido y ruta en la intención. El objeto es privado. 201 acredita recepción. Registrar el comando, archivo y trabajo en una transacción. Conciliar objetos huérfanos tras respuesta incierta.

El trabajador sólo genera una copia depurada por agencia, revisión de origen y archivo. El intento vigente verifica baja, estado, origen, vencimiento y versión antes de confirmar. Listo acredita saneamiento técnico. Sólo R autoriza luego con evidencia. Si R revoca mientras se procesa, marcar Revocado, incrementar versión y cancelar la posibilidad de confirmar en la misma transacción. Eliminar o aislar residuos privados sin servirlos. El permiso nunca se recupera por reintento.

foto_revision permite usar un archivo en otras revisiones de la misma oferta. Verificar la pertenencia de origen y destino. Una revocación alcanza todas sus asociaciones e invalida las preparaciones afectadas. La ficha textual sólo sigue visible si mantiene autorización y elegibilidad independientes. Volver a autorizar exige otro archivo. Probar el adaptador en R07 y el enlace público en R09.


## Acciones y permisos

| ID | Sprint | Método y ruta | Rol | Cuerpo | Éxito | Errores | Condición |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E01_01 | R04 | GET /api/v1/me | U | - | 200 Sesion | 400, 401, 403, 404, 429, 503 | El sujeto proviene de Clerk. Devuelve únicamente sus propios vínculos activos. |
| E01_02 | R04 | POST /api/v1/agencias | P | AltaAgencia | 201 Agencia | 400, 401, 403, 404, 409, 422, 429, 503 | Alta asistida de una agencia de ensayo y su primer responsable verificado en una unidad. Conservar el identificador propuesto para conciliar. |
| E01_03 | R04 | PUT /api/v1/agencias/{agenciaId}/estado | P | EstadoAgencia | 200 Agencia | 400, 401, 403, 404, 409, 422, 429, 503 | Acción administrativa fuera del panel. La suspensión exige invalidar acceso, enlaces y procesamiento comercial. |
| E01_04 | R04 | GET /api/v1/agencias/{agenciaId} | R O S P | - | 200 Agencia | 400, 401, 403, 404, 429, 503 | P sólo accede a la configuración de plataforma. No obtiene cartera. |
| E01_05 | R04 | PUT /api/v1/agencias/{agenciaId} | R | CambiarAgencia | 200 Agencia | 400, 401, 403, 404, 409, 422, 429, 503 | Mantener el slug reservado y registrar el cambio. |
| E01_06 | R04 | GET /api/v1/agencias/{agenciaId}/invitaciones | R | - | 200 PaginaInvitacion | 400, 401, 403, 404, 429, 503 | Filtrar por agencia y estado. |
| E01_07 | R04 | POST /api/v1/agencias/{agenciaId}/invitaciones | R | Invitar | 201 Invitacion | 400, 401, 403, 404, 409, 422, 429, 503 | Alta pendiente con prueba de destinatario. El mecanismo de envío queda fuera del contrato de datos. |
| E01_08 | R04 | GET /api/v1/agencias/{agenciaId}/invitaciones/{invitacionId} | R | - | 200 Invitacion | 400, 401, 403, 404, 429, 503 | Refrescar versión y comprobar vencimiento. |
| E01_09 | R04 | POST /api/v1/agencias/{agenciaId}/invitaciones/{invitacionId}/cancelacion | R | Motivo | 200 Invitacion | 400, 401, 403, 404, 409, 422, 429, 503 | Exigir pendiente y sin vencer. Impedir uso posterior. |
| E01_10 | R04 | POST /api/v1/aceptaciones/{invitacionId} | U | Aceptar | 201 Miembro | 400, 401, 403, 404, 409, 422, 429, 503 | Resolver agencia y correo verificado por comprobante de un uso. Sólo genera membresía pendiente. |
| E01_11 | R04 | GET /api/v1/agencias/{agenciaId}/miembros | R O | - | 200 PaginaMiembro | 400, 401, 403, 404, 429, 503 | Para asignación sólo se devuelven miembros locales y sus identificadores. |
| E01_12 | R04 | GET /api/v1/agencias/{agenciaId}/miembros/{miembroId} | R | - | 200 Miembro | 400, 401, 403, 404, 429, 503 | Limitar lectura a la agencia sobre la que se administra. |
| E01_13 | R04 | POST /api/v1/agencias/{agenciaId}/miembros/{miembroId}/cambios | R | CambiarMiembro | 200 Miembro | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R. activar desde pendiente o suspendida, suspender desde activa, revocar desde pendiente, activa o suspendida. perfil sólo en activa. Revocada es terminal. Motivo obligatorio. Proteger al último R activo. El cambio de perfil conserva Activa. Faltante 400, conflicto 409 y degradación del último R 422. |
| E02_01 | R04 | GET /api/v1/agencias/{agenciaId}/inmuebles | R O S | - | 200 PaginaBien | 400, 401, 403, 404, 429, 503 | Filtrar por tipo o código, incluidos los que carecen de oferta. |
| E02_02 | R04 | POST /api/v1/agencias/{agenciaId}/inmuebles | R O S | AltaBien | 201 Bien | 400, 401, 403, 404, 409, 422, 429, 503 | Validar los seis tipos, código, conjunto y número de lote en la misma agencia. Loteo sólo agrupa, sin stock. |
| E02_03 | R04 | GET /api/v1/agencias/{agenciaId}/inmuebles/{inmuebleId} | R O S | - | 200 Bien | 400, 401, 403, 404, 429, 503 | Nunca incluir ventas privadas en los datos del inmueble. |
| E02_04 | R04 | POST /api/v1/agencias/{agenciaId}/ofertas | R O S | CrearOferta | 201 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | Loteo como agrupador no abre oferta y da 422. Local y departamento sólo admiten borrador privado. Referencia única e inmutable por agencia. La oferta puede existir sin revisión. Referencia única retenida aun tras descartar. |
| E02_05 | R04 | GET /api/v1/agencias/{agenciaId}/ofertas | R O S | - | 200 PaginaOferta | 400, 401, 403, 404, 429, 503 | Filtros por referencia, inmueble, visibilidad y disponibilidad. Borradores restringidos al panel. |
| E02_06 | R04 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId} | R O S | - | 200 Oferta | 400, 401, 403, 404, 429, 503 | Devuelve los identificadores de la revisión de trabajo y última aprobada cuando existen. |
| E02_08 | R05 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/borrador | R O S | Edicion | 200 Revision | 400, 401, 403, 404, 409, 422, 429, 503 | Borrador editable. Pendientes expresos, sin texto de origen. Asociar fotos de la misma agencia y oferta por foto_revision. La asociación no otorga derechos. Una revisión enviada queda congelada. Casa con base ha sólo puede conservarse como borrador. |
| E02_09 | R05 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId} | R O S | - | 200 Revision | 400, 401, 403, 404, 429, 503 | Sólo revisión propia de esa oferta y agencia. El contenido de la edición nunca devuelve texto_origen. |
| E02_10 | R08 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/difusion | R | PermisoDifusion | 200 Revision | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo en borrador. Se invalida al cambiar contenido, fotos o lugar. Sin permiso conservar fuera de publicación. |
| E02_11 | R08 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/previa | R O S | - | 200 VistaPrevia | 400, 401, 403, 404, 429, 503 | Si existen faltantes, devolver 200 con lista y sin ficha. Sin cubierta no hay ficha de casa. Usar tipo_fuera_piloto para los tipos sin política. Sin RN08 indispensable, 503. Si la casa tiene base ha agregar base_no_admitida. Sin faltantes, incluir ficha de previa sólo si es elegible para esa proyección. Si no puede proyectarse, indicar el motivo en faltantes. |
| E02_12 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revision | R O* S* | DecidirRevision | 200 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | R, O y S asignado envían. Sólo R aprueba o rechaza con motivo. RN08 al enviar y aprobar. Con faltantes devolver 422 sin transición, incluso si el tipo queda fuera del piloto. Rechazar no usa el motor. Aprobar no desoculta. Casa con base ha no pasa a revisión ni se aprueba. Devuelve 422. |
| E02_13 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/visibilidad | R | CambioVisibilidad | 200 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | R puede ocultar, proteger_ubicacion o retirar sin ZEN. Proteger oculta y marca la revisión vigente incluso si ya estaba oculta. Reabrir sólo con sucesora aproximada aprobada. Mostrar exige RN08. Resolver reserva antes de retirar. Retirada es terminal. En borrador retirar equivale a descartar. Sin revisión usar actividad y comando. Con revisión en decisión devolver 422. Para mostrar partir de Oculta, sin barrera pendiente y con base admitida. |
| E02_14 | R08 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/publicaciones | R O S | - | 200 PaginaEventoEditorial | 400, 401, 403, 404, 429, 503 | Orden descendente por versión resultante. Nunca exponer el dossier privado en el catálogo. Sin revisión no hay fila editorial en el descarte. Su constancia queda en actividad. |
| E03_01 | R05 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/ubicacion | R O S | - | 200 Ubicacion | 400, 401, 403, 404, 429, 503 | La lectura queda acotada a revisores y editores asignados. |
| E03_02 | R05 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/lugar | R O* S* | Lugar | 200 Ubicacion | 400, 401, 403, 404, 409, 422, 429, 503 | O y S proponen. R confirma y autoriza. Usar E02_13 antes de reducir precisión vigente. El borrador no despublica. Exacta sin confirmar_entrada o sin entrada da 400. Cuerpo válido sin rol da 403. Con R, origen privado de zona o ausencia de permiso de precisión da 422. Exacta permitida sin navegación da 200 sin llegada pública. |
| E03_03 | R05 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/parcela | R O* S* | Parcela | 200 Ubicacion | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R confirma. Guardar un contorno nunca mueve el acceso. Requiere lugar previo en borrador. |
| E04_01 | R09 | GET /api/v1/publico/{slug}/ofertas | V | - | 200 PaginaFicha | 400, 404, 429, 503 | Sólo elegibles. Sin geometría pública excluir de bbox. Medida obligatoria con min_m2/max_m2, min_m2 con minimo_exclusivo y moneda con max_total/max_ha. Rango invertido o combinación incompleta da 400. Comparar decimales sin redondear, misma base y moneda. Casas sólo por total o consulta. No participan en max_ha. |
| E04_02 | R09 | GET /api/v1/publico/{slug}/ofertas/{referencia} | V | - | 200 VistaPublica | 400, 404, 410, 429, 503 | Sólo ficha elegible con canal de ensayo o antecedente mínimo de reserva o cierre. Admitir texto autorizado sin fotos. Oculta o borrador 404, retirada 410 neutro. |
| E04_03 | R09 | GET /api/v1/publico/{slug}/ofertas/{referencia}/imagenes/{archivoId} | V | - | 200 JPEG / PNG | 400, 404, 410, 429, 503 | Revalidar publicación, disponibilidad, revisión y permiso del archivo. Desactivar caché compartida y no redirigir al original. |
| E04_04 | R10 | POST /api/v1/agencias/{agenciaId}/preparaciones | R O | Preparar | 201 Preparacion | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo oferta y versión. Devolver 201 con preparación propia, texto y url para revisión. No termina la medición. Sin pedido, saludo ni destinatario. |
| E04_05 | R10 | GET /api/v1/agencias/{agenciaId}/preparaciones/{preparacionId} | R O | - | 200 Preparacion | 400, 401, 403, 404, 429, 503 | Sólo el autor autorizado. Revalidar en primario. Preparada o habilitada requiere texto y url. Cambios invalidan la preparación. Caducada o cancelada omite ambos. Habilitada también caduca por vencimiento, baja o cambio. GET autorizado 200 caducada sin texto ni url, sin escribir. |
| E04_06 | R10 | POST /api/v1/agencias/{agenciaId}/preparaciones/{preparacionId}/salida | R O | Salida | 200 Habilitacion | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo accion copiar o cancelar. Rechazar todo campo adicional con 400. Revalidar al copiar. Habilitada exige texto y enlace vigente, equivalente a url de la preparación. Cancelar omite ambos. Sin envío. Al copiar una preparación caducada devolver 409 sin texto ni enlace, incluso con la misma clave. Si falla la comprobación indispensable, 503. |
| E05_01 | R08 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/operaciones | R O | - | 200 Historial | 400, 401, 403, 404, 429, 503 | La respuesta omite importes y sólo resume la integridad de la venta. |
| E05_02 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reservas | R O | Reservar | 200 Reserva | 400, 401, 403, 404, 409, 422, 429, 503 | R u O confirman una reserva activa por oferta publicada. El bloqueo es transaccional y no vence solo. No cobrar señas. |
| E05_03 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reservas/{reservaId}/liberacion | R | Motivo | 200 Reserva | 400, 401, 403, 404, 409, 422, 429, 503 | Verificar identidad y estado de la reserva. Conservar visibilidad previa, incluso oculta. |
| E05_04 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/cierres | R | Cerrar | 200 Cierre | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R. Fecha no futura y tipo compatible. Cierre directo respaldado sólo en publicada disponible. Consumir reserva en publicada u oculta sin desocultar. Sin cierres de borrador ni retirada. Importe privado opcional sólo para venta. |
| E05_05 | R08 | GET /api/v1/agencias/{agenciaId}/cierres/{cierreId} | R O | - | 200 Cierre | 400, 401, 403, 404, 429, 503 | Exponer el indicador de monto faltante. No mezclarlo con un precio público. |
| E05_06 | R08 | GET /api/v1/agencias/{agenciaId}/cierres/{cierreId}/importes | R | - | 200 DetallePrivado | 400, 401, 403, 404, 429, 503 | Sólo para venta. Ordenar por número de corrección. Lista vacía indica monto pendiente. |
| E05_07 | R08 | POST /api/v1/agencias/{agenciaId}/cierres/{cierreId}/importes | R | ImportePrivado | 200 DetallePrivado | 400, 401, 403, 404, 409, 422, 429, 503 | Agregar una versión con motivo. Confirmar visualmente el importe argentino convertido al formato del contrato. |
| E05_08 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reofertas | R | Reoferta | 200 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | Desde una cerrada o retirada conservar inmueble y crear otra referencia, borrador y precio pendiente. No arrastrar reservas. |
| E07_01 | R07 | POST /api/v1/agencias/{agenciaId}/archivos | R O S | bin | 201 Archivo | 400, 401, 403, 404, 409, 413, 415, 422, 429, 503 | JPEG o PNG válido. El mismo intento conserva la revisión. Repetir la clave con otra revisión da 409. Falta de cabecera da 400. Sin pertenencia o permiso, no registrar efectos. La revisión de destino en foto_revision no redefine el origen de archivo. |
| E07_02 | R07 | GET /api/v1/agencias/{agenciaId}/archivos | R O S | - | 200 PaginaArchivo | 400, 401, 403, 404, 429, 503 | Consultar disponibles y pendientes de procesamiento. |
| E07_03 | R07 | GET /api/v1/agencias/{agenciaId}/archivos/{archivoId} | R O S | - | 200 Archivo | 400, 401, 403, 404, 429, 503 | No exponer las claves de almacenamiento. |
| E07_04 | R07 | GET /api/v1/agencias/{agenciaId}/archivos/{archivoId}/contenido | R O S | - | 200 JPEG / PNG | 400, 401, 403, 404, 429, 503 | Sólo contenido privado de fotografía JPEG o PNG dentro de la agencia. Sin contenido revocado ni video. |
| E07_05 | R07 | POST /api/v1/agencias/{agenciaId}/archivos/{archivoId}/permiso | R | PermisoArchivo | 200 Archivo | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R con evidencia. Autorizar desde Listo. Revocar desde Pendiente, Listo o Autorizado. Revocado es terminal y afecta todas las revisiones vinculadas. Un intento tardío nunca habilita la imagen. |
| ET_01 | R03 | GET /api/v1/agencias/{agenciaId}/comandos/{clave} | R O S P | - | 200 Resultado | 400, 401, 403, 404, 429, 503 | Sólo autor autenticado y autorizado para el recurso original. Ausencia no prueba que falló la operación. Reintentar con la misma clave. |
