# API del ensayo · Perfil de 14 sprints · S4

**R14 · S4 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](../Supuestos.md) · [Reglas](../Reglas.md) · [Backlog](../Backlog.md) · [Casos de RN08](../Publicacion.md)

[Índice](../LEEME.md) · [OpenAPI 3.1](openapi.json) · [Impacto de las 80 operaciones](Matriz-80.csv) · [Matriz por rol](Permisos.csv) · [55 ejemplos de validación](Casos-contrato.json)

Esta edición propone un subconjunto para un entorno aislado. Se mantienen identificadores y rutas de referencia bajo /api/v1. El documento no promete compatibilidad con un consumidor del contrato completo. No reemplazar silenciosamente una API desplegada. Si conviven clientes de perfiles distintos, separar su entorno o acordar una versión compatible antes de publicar.

**Alcance.** 49 operaciones, 86 esquemas alcanzables, 31 operaciones fuera del piloto. E06, E08 y E09 no exponen rutas. E02 omite sugerencias y E07 omite el video. Verificar el bloqueo en interfaz, API, exportaciones y trabajadores. No ofrecer una respuesta de éxito vacía para simular una integración. Una operación fuera del contrato no autoriza acceso por otro medio.

R responsable de agencia · O operador · S soporte asignado · V visitante del catálogo de ensayo · U identidad autenticada · P plataforma. El asterisco indica acción restringida. No hay permiso por herencia de un rol a otro.



## Contrato S4 y cambios de compatibilidad

Se mantiene /api/v1 en el entorno de ensayo. El perfil 1.5.0-piloto.r14-s4 cambia la proyección de E01_03 y E01_04, los blancos en Texto y el significado explícito de version_oferta en preparaciones. Actualizar clientes de ensayo antes de cambiar de perfil. Los identificadores T-S3 corresponden a casos anteriores que se repiten. Los nuevos ejemplos T-S4 amplían el control.

| Contexto | Permitido | Control de acceso |
| --- | --- | --- |
| P sin agencia previa | E01_02 | Alta con ID propuesto y R inicial verificado. |
| P con suspendida | E01_04, E01_03 y ET_01 propio administrativo | Sin marca ni cartera. E01_04 y E01_03 devuelven EstadoPlataforma. |
| R, O y S asignado | Acción comercial privada en agencia activa | Comprobar identidad y vínculo por acción. En suspensión bloquear. |
| U | E01_01 y E01_10 según contrato | Sólo identidad e invitación propia. No habilita comercio. |
| V | E04_01 a E04_03 en agencia habilitada | No exponer resultados de una suspendida. |

El control común de membresía activa y agencia activa aplica a R, O y S en acciones comerciales. Clerk prueba identidad. El backend resuelve el contexto por acción, sin herencia entre perfiles. U sólo puede consultar su identidad y gestionar la propia invitación según su contrato. V consulta las tres rutas públicas de ensayo y no recibe contenido de una suspendida. La suspensión conserva inventario y corta accesos, procesamiento y preparaciones. Ninguna nueva lectura puede servir una respuesta vieja.

P requiere identidad verificada y facultad administrativa de plataforma sobre la agencia. E01_02 admite alta sin agencia previa. E01_04 responde a P exclusivamente con EstadoPlataforma, incluso en Activa. E01_03 devuelve la misma vista. Durante la suspensión sólo se admiten para P la lectura mínima, la conciliación ET_01 sobre sus propias E01_02 o E01_03 y el restablecimiento mediante E01_03. Mantener aislados el resto de los comandos y la cartera. R, O y S sólo reciben Agencia en E01_04 cuando la agencia y su vínculo están activos.

Si se pierde la respuesta a la suspensión, P consulta ET_01 con la clave original. Ausencia no prueba fallo. Reconciliar o repetir la intención antes de una orden distinta. Consultar E01_04 para obtener la versión vigente y luego pedir estado activa con motivo, clave nueva y X-Version-Esperada. La plataforma verifica localmente una identidad responsable habilitada con vínculo R vigente, permisos revisados y constancia del control. P no consulta cartera ni listados comerciales. Responder 409 por versión vieja, 422 si falta un requisito o 503 si la comprobación es incierta. Sólo después del control correcto pasar a Activa con 200. Recalcular elegibilidad por recurso, sin reabrir lo oculto, retirado o vencido ni restaurar preparaciones caducadas. La agencia B no cambia.

En todos los campos Texto, exigir entre 1 y 500 caracteres y al menos uno significativo fuera del conjunto de blancos del patrón. Tratar espacio ordinario, tabulación, salto de línea, espacio no separable, U+0085, U+200B y U+FEFF como blancos a estos efectos. Con identidad y acceso válidos, una ausencia obligatoria o sólo blancos da 400 antes de crear hechos de negocio. Q27–Q30 se convirtieron en T-S4-01 a T-S4-12. Cada familia prueba espacios, mezcla de blancos y una referencia de forma válida. Una referencia significativa no prueba vigencia, autenticidad ni alcance.

| Objeto | Versión que se compara | Ejemplo de PR10 |
| --- | --- | --- |
| Guardar edición privada | Oferta.version, concurrencia de la oferta | 12 pasa a 13. La comercial sigue en 7. |
| Preparar o recuperar | Oferta.version_comercial y revision_publica_id | E04_04 recibe version_oferta 7. La edición privada aislada conserva la preparación. |
| Habilitar copia | Preparacion.version en cabecera y comprobación de vigencia pública | Se revalida la oferta, la precisión y los derechos. La copia local no acredita envío. |
| Cambio comercial | La aprobación con nuevo precio incrementa version_comercial | 7 pasa a 8. GET propio 200 caducada. Copiar 409 sin texto ni URL. |

## Condiciones que se conservan

Se conserva /api/v1 con perfil aislado 1.5.0-piloto.r14-s4. Los límites de Ficha y VistaPrevia son más estrictos. Los clientes deben comprobar compatibilidad antes de adoptar el perfil. Continúan las 49 operaciones activas, X-Revision-Id en E07_01 y el cuerpo cerrado de E04_06. [Cobertura](Cobertura-80.csv) · [Pruebas de dominio](Pruebas-dominio.csv).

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
| R | Cuerpo y versión válidos. No se puede verificar el respaldo | 503 | Sin escritura ni entrega por incertidumbre |
| R | Exacta sin permiso_precision vigente y coincidente, o zona derivada del punto privado | 422 | No guardar. Exigir respaldo verificable |
| R | Entrada confirmada y permiso de precisión, permitir_llegada falso | 200 | Guardar. Sin llegada ni navegación pública |
| R | Entrada confirmada, permiso preciso y navegación expresa | 200 | La llegada sólo se proyecta en ficha elegible |

### Validación de la proyección

VistaPrevia sin faltantes exige ficha. Si el estado no admite esa proyección, incluir un código de motivo y omitir ficha. La solicitud de revisión y la validación del precio son independientes de los permisos para exponer la oferta. El backend valida el total exacto antes del redondeo. Una Ficha admite hasta 30 imágenes y 12 destacados. T-S3-17 demuestra por qué la validez de forma no basta para un total calculado.

## Reglas comunes

- Para comercio privado de R, O o S exigir identidad verificada, agencia y vínculo activos. Aplicar los contextos específicos de P, U y V definidos arriba. Las tres consultas públicas de E04 se ensayan con cartera y datos institucionales controlados. No exponer la base o un catálogo de clientes reales. Para R, O y S la autorización es local. P no obtiene permisos comerciales. U sólo actúa sobre su identidad o invitación.
- Las escrituras tienen Idempotency-Key. Las que modifican un agregado identificado usan X-Version-Esperada cuando lo indica el contrato. En E04_04 la versión comercial de la oferta viaja en el cuerpo. En E04_06 la cabecera versiona la preparación y el backend relee la oferta antes de copiar.
- Misma clave y misma intención devuelven el resultado conciliado sin repetir el efecto. No reproducir texto que perdió vigencia. Misma clave con contenido distinto o edición obsoleta corresponde a conflicto. Ante resultado incierto consultar ET_01 si el autor conserva permiso. Un 404 no demuestra ausencia de escritura. En E01_10 sin membresía activa, reintentar con la clave original según el contrato de invitación. P concilia el alta con el ID propuesto.
- Fallos del cuerpo o campo excluido dan 400. Aplicar 401 o 403 según identidad y permiso, 404 o 410 según visibilidad y retiro, 409 por conflicto y 422 por regla donde se declare. La saturación controlada devuelve 429. Ante pérdida de una dependencia indispensable, 503. Preservar no-store en respuestas privadas o revocables.
- Los sprints de integración por operación son una asignación propuesta a partir del backlog. La prueba de aceptación se repite sobre la candidata en R13.
- La consulta de mapa interpreta bbox como oeste, sur, este, norte en SRID 4326, sin cruce del antimeridiano. Límite 25 por defecto y máximo 100. Conservar cursor, orden y semántica al pasar de mapa a lista. Un cursor ajeno a los filtros da 400. El catálogo puede seguir si falla el proveedor de mapas y la base confirma los datos.

## Ejemplo de preparación y salida

Con credenciales autorizadas y clave de idempotencia nueva, E04_04 admite una oferta y su versión comercial. Un 201 sólo prepara la respuesta. Usar luego el identificador devuelto y la versión de la preparación en E04_06.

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
| E01_03 | R04 | PUT /api/v1/agencias/{agenciaId}/estado | P | EstadoAgencia | 200 EstadoPlataforma | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo P administra estado, también desde Suspendida. Verificar versión y, al reactivar, responsable activo, vigencia y permisos. 409 por versión, 422 por control insuficiente. Suspender corta comercio, enlaces y procesamiento. Responder sólo id, estado y version. Motivo o evidencia de sólo blancos da 400. |
| E01_04 | R04 | GET /api/v1/agencias/{agenciaId} | R O S P | - | 200 VistaAgencia | 400, 401, 403, 404, 429, 503 | P recibe EstadoPlataforma con id, estado y version aun en suspensión. R, O y S asignado reciben Agencia sólo en Activa. Sin cartera para P. |
| E01_05 | R04 | PUT /api/v1/agencias/{agenciaId} | R | CambiarAgencia | 200 Agencia | 400, 401, 403, 404, 409, 422, 429, 503 | Mantener el slug reservado y registrar el cambio. |
| E01_06 | R04 | GET /api/v1/agencias/{agenciaId}/invitaciones | R | - | 200 PaginaInvitacion | 400, 401, 403, 404, 429, 503 | Filtrar por agencia y estado. |
| E01_07 | R04 | POST /api/v1/agencias/{agenciaId}/invitaciones | R | Invitar | 201 Invitacion | 400, 401, 403, 404, 409, 422, 429, 503 | Alta pendiente con prueba de destinatario. El mecanismo de envío queda fuera del contrato de datos. |
| E01_08 | R04 | GET /api/v1/agencias/{agenciaId}/invitaciones/{invitacionId} | R | - | 200 Invitacion | 400, 401, 403, 404, 429, 503 | Refrescar versión y comprobar vencimiento. |
| E01_09 | R04 | POST /api/v1/agencias/{agenciaId}/invitaciones/{invitacionId}/cancelacion | R | Motivo | 200 Invitacion | 400, 401, 403, 404, 409, 422, 429, 503 | Exigir pendiente y sin vencer. Impedir uso posterior. |
| E01_10 | R04 | POST /api/v1/aceptaciones/{invitacionId} | U | Aceptar | 201 Miembro | 400, 401, 403, 404, 409, 422, 429, 503 | Resolver agencia y correo verificado por comprobante de un uso. Sólo genera membresía pendiente. |
| E01_11 | R04 | GET /api/v1/agencias/{agenciaId}/miembros | R O | - | 200 PaginaMiembro | 400, 401, 403, 404, 429, 503 | Para asignación sólo se devuelven miembros locales y sus identificadores. |
| E01_12 | R04 | GET /api/v1/agencias/{agenciaId}/miembros/{miembroId} | R | - | 200 Miembro | 400, 401, 403, 404, 429, 503 | Limitar lectura a la agencia sobre la que se administra. |
| E01_13 | R04 | POST /api/v1/agencias/{agenciaId}/miembros/{miembroId}/cambios | R | CambiarMiembro | 200 Miembro | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R. activar desde pendiente o suspendida, suspender desde activa, revocar desde pendiente, activa o suspendida. perfil sólo en activa. Revocada es terminal. Motivo obligatorio. Proteger al último R activo. El cambio de perfil conserva Activa. Faltante 400, conflicto 409 y degradación del último R 422. Motivo o evidencia de sólo blancos da 400. |
| E02_01 | R04 | GET /api/v1/agencias/{agenciaId}/inmuebles | R O S | - | 200 PaginaBien | 400, 401, 403, 404, 429, 503 | Filtrar por tipo o código, incluidos los que carecen de oferta. |
| E02_02 | R04 | POST /api/v1/agencias/{agenciaId}/inmuebles | R O S | AltaBien | 201 Bien | 400, 401, 403, 404, 409, 422, 429, 503 | Validar los seis tipos, código, conjunto y número de lote en la misma agencia. Loteo sólo agrupa, sin stock. |
| E02_03 | R04 | GET /api/v1/agencias/{agenciaId}/inmuebles/{inmuebleId} | R O S | - | 200 Bien | 400, 401, 403, 404, 429, 503 | Nunca incluir ventas privadas en los datos del inmueble. |
| E02_04 | R04 | POST /api/v1/agencias/{agenciaId}/ofertas | R O S | CrearOferta | 201 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | Loteo como agrupador no abre oferta y da 422. Local y departamento sólo admiten borrador privado. Referencia única e inmutable por agencia. La oferta puede existir sin revisión. Referencia única retenida aun tras descartar. |
| E02_05 | R04 | GET /api/v1/agencias/{agenciaId}/ofertas | R O S | - | 200 PaginaOferta | 400, 401, 403, 404, 429, 503 | Filtros por referencia, inmueble, visibilidad y disponibilidad. Borradores restringidos al panel. |
| E02_06 | R04 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId} | R O S | - | 200 Oferta | 400, 401, 403, 404, 429, 503 | Devuelve los identificadores de la revisión de trabajo y última aprobada cuando existen. |
| E02_08 | R05 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/borrador | R O S | Edicion | 200 Revision | 400, 401, 403, 404, 409, 422, 429, 503 | Borrador editable. Pendientes expresos, sin texto de origen. Asociar fotos de la misma agencia y oferta por foto_revision. La asociación no otorga derechos. Una revisión enviada queda congelada. Casa con base ha sólo puede conservarse como borrador. |
| E02_09 | R05 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId} | R O S | - | 200 Revision | 400, 401, 403, 404, 429, 503 | Sólo revisión propia de esa oferta y agencia. El contenido de la edición nunca devuelve texto_origen. |
| E02_10 | R08 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/difusion | R | PermisoDifusion | 200 Revision | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo en borrador. Se invalida al cambiar contenido, fotos o lugar. Sin permiso conservar fuera de publicación. Motivo o evidencia de sólo blancos da 400. |
| E02_11 | R08 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/previa | R O S | - | 200 VistaPrevia | 400, 401, 403, 404, 429, 503 | Si existen faltantes, devolver 200 con lista y sin ficha. Sin cubierta no hay ficha de casa. Usar tipo_fuera_piloto para los tipos sin política. Sin RN08 indispensable, 503. Si la casa tiene base ha agregar base_no_admitida. Sin faltantes, incluir ficha de previa sólo si es elegible para esa proyección. Si no puede proyectarse, indicar el motivo en faltantes. |
| E02_12 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revision | R O* S* | DecidirRevision | 200 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | R, O y S asignado envían. Sólo R aprueba o rechaza con motivo. RN08 al enviar y aprobar. Con faltantes devolver 422 sin transición, incluso si el tipo queda fuera del piloto. Rechazar no usa el motor. Aprobar no desoculta. Casa con base ha no pasa a revisión ni se aprueba. Devuelve 422. Motivo o evidencia de sólo blancos da 400. |
| E02_13 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/visibilidad | R | CambioVisibilidad | 200 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | R puede ocultar, proteger_ubicacion o retirar sin ZEN. Proteger oculta y marca la revisión vigente incluso si ya estaba oculta. Reabrir sólo con sucesora aproximada aprobada. Mostrar exige RN08. Resolver reserva antes de retirar. Retirada es terminal. En borrador retirar equivale a descartar. Sin revisión usar actividad y comando. Con revisión en decisión devolver 422. Para mostrar partir de Oculta, sin barrera pendiente y con base admitida. Motivo o evidencia de sólo blancos da 400. Sin revisión, cotejar respaldo OP-D por agencia, persona y clave. Sin constancia válida, 422. Si es incierta, 503. |
| E02_14 | R08 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/publicaciones | R O S | - | 200 PaginaEventoEditorial | 400, 401, 403, 404, 429, 503 | Orden descendente por versión resultante. Nunca exponer el dossier privado en el catálogo. Sin revisión no hay fila editorial en el descarte. Su constancia queda en actividad. |
| E03_01 | R05 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/ubicacion | R O S | - | 200 Ubicacion | 400, 401, 403, 404, 429, 503 | La lectura queda acotada a revisores y editores asignados. |
| E03_02 | R05 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/lugar | R O* S* | Lugar | 200 Ubicacion | 400, 401, 403, 404, 409, 422, 429, 503 | O y S proponen. R confirma y autoriza. Usar E02_13 antes de reducir precisión vigente. El borrador no despublica. Exacta sin confirmar_entrada o sin entrada da 400. Cuerpo válido sin rol da 403. Con R, origen privado de zona o ausencia de permiso de precisión da 422. Exacta permitida sin navegación da 200 sin llegada pública. Consultar permiso_precision por agencia, revisión y entrada antes de persistir. Si falta o venció, 422. Si la lectura falla, 503. |
| E03_03 | R05 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/parcela | R O* S* | Parcela | 200 Ubicacion | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R confirma. Guardar un contorno nunca mueve el acceso. Requiere lugar previo en borrador. |
| E04_01 | R09 | GET /api/v1/publico/{slug}/ofertas | V | - | 200 PaginaFicha | 400, 404, 429, 503 | Sólo elegibles. Sin geometría pública excluir de bbox. Medida obligatoria con min_m2/max_m2, min_m2 con minimo_exclusivo y moneda con max_total/max_ha. Rango invertido o combinación incompleta da 400. Comparar decimales sin redondear, misma base y moneda. Casas sólo por total o consulta. No participan en max_ha. |
| E04_02 | R09 | GET /api/v1/publico/{slug}/ofertas/{referencia} | V | - | 200 VistaPublica | 400, 404, 410, 429, 503 | Sólo ficha elegible con canal de ensayo o antecedente mínimo de reserva o cierre. Admitir texto autorizado sin fotos. Oculta o borrador 404, retirada 410 neutro. |
| E04_03 | R09 | GET /api/v1/publico/{slug}/ofertas/{referencia}/imagenes/{archivoId} | V | - | 200 JPEG / PNG | 400, 404, 410, 429, 503 | Revalidar publicación, disponibilidad, revisión y permiso del archivo. Desactivar caché compartida y no redirigir al original. |
| E04_04 | R10 | POST /api/v1/agencias/{agenciaId}/preparaciones | R O | Preparar | 201 Preparacion | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo oferta y versión. Devolver 201 con preparación propia, texto y url para revisión. No termina la medición. Sin pedido, saludo ni destinatario. Enviar version_oferta igual a Oferta.version_comercial. Persistir ese valor y la revisión pública. Conflicto 409 si no coincide. |
| E04_05 | R10 | GET /api/v1/agencias/{agenciaId}/preparaciones/{preparacionId} | R O | - | 200 Preparacion | 400, 401, 403, 404, 429, 503 | Sólo el autor autorizado. Revalidar en primario. Preparada o habilitada requiere texto y url. Cambios invalidan la preparación. Caducada o cancelada omite ambos. Habilitada también caduca por vencimiento, baja o cambio. GET autorizado 200 caducada sin texto ni url, sin escribir. Comparar versión comercial, revisión pública y elegibilidad. Editar sólo un borrador no caduca. |
| E04_06 | R10 | POST /api/v1/agencias/{agenciaId}/preparaciones/{preparacionId}/salida | R O | Salida | 200 Habilitacion | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo accion copiar o cancelar. Rechazar todo campo adicional con 400. Revalidar al copiar. Habilitada exige texto y enlace vigente, equivalente a url de la preparación. Cancelar omite ambos. Sin envío. Al copiar una preparación caducada devolver 409 sin texto ni enlace, incluso con la misma clave. Si falla la comprobación indispensable, 503. La cabecera usa Preparacion.version. Revalidar Oferta.version_comercial, revisión pública y derechos al copiar. |
| E05_01 | R08 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/operaciones | R O | - | 200 Historial | 400, 401, 403, 404, 429, 503 | La respuesta omite importes y sólo resume la integridad de la venta. |
| E05_02 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reservas | R O | Reservar | 200 Reserva | 400, 401, 403, 404, 409, 422, 429, 503 | R u O confirman una reserva activa por oferta publicada. El bloqueo es transaccional y no vence solo. No cobrar señas. Conflicto de clave e intención por cambio de oferta válida da 409. Cuerpo inválido da 400. |
| E05_03 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reservas/{reservaId}/liberacion | R | Motivo | 200 Reserva | 400, 401, 403, 404, 409, 422, 429, 503 | Verificar identidad y estado de la reserva. Conservar visibilidad previa, incluso oculta. Motivo o evidencia de sólo blancos da 400. |
| E05_04 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/cierres | R | Cerrar | 200 Cierre | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R. Fecha no futura y tipo compatible. Cierre directo respaldado sólo en publicada disponible. Consumir reserva en publicada u oculta sin desocultar. Sin cierres de borrador ni retirada. Importe privado opcional sólo para venta. |
| E05_05 | R08 | GET /api/v1/agencias/{agenciaId}/cierres/{cierreId} | R O | - | 200 Cierre | 400, 401, 403, 404, 429, 503 | Exponer el indicador de monto faltante. No mezclarlo con un precio público. |
| E05_06 | R08 | GET /api/v1/agencias/{agenciaId}/cierres/{cierreId}/importes | R | - | 200 DetallePrivado | 400, 401, 403, 404, 429, 503 | Sólo para venta. Ordenar por número de corrección. Lista vacía indica monto pendiente. |
| E05_07 | R08 | POST /api/v1/agencias/{agenciaId}/cierres/{cierreId}/importes | R | ImportePrivado | 200 DetallePrivado | 400, 401, 403, 404, 409, 422, 429, 503 | Agregar una versión con motivo. Confirmar visualmente el importe argentino convertido al formato del contrato. Motivo o evidencia de sólo blancos da 400. |
| E05_08 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reofertas | R | Reoferta | 200 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | Desde una cerrada o retirada conservar inmueble y crear otra referencia, borrador y precio pendiente. No arrastrar reservas. |
| E07_01 | R07 | POST /api/v1/agencias/{agenciaId}/archivos | R O S | bin | 201 Archivo | 400, 401, 403, 404, 409, 413, 415, 422, 429, 503 | JPEG o PNG válido. El mismo intento conserva la revisión. Repetir la clave con otra revisión da 409. Falta de cabecera da 400. Sin pertenencia o permiso, no registrar efectos. La revisión de destino en foto_revision no redefine el origen de archivo. |
| E07_02 | R07 | GET /api/v1/agencias/{agenciaId}/archivos | R O S | - | 200 PaginaArchivo | 400, 401, 403, 404, 429, 503 | Consultar disponibles y pendientes de procesamiento. |
| E07_03 | R07 | GET /api/v1/agencias/{agenciaId}/archivos/{archivoId} | R O S | - | 200 Archivo | 400, 401, 403, 404, 429, 503 | No exponer las claves de almacenamiento. |
| E07_04 | R07 | GET /api/v1/agencias/{agenciaId}/archivos/{archivoId}/contenido | R O S | - | 200 JPEG / PNG | 400, 401, 403, 404, 429, 503 | Sólo contenido privado de fotografía JPEG o PNG dentro de la agencia. Sin contenido revocado ni video. |
| E07_05 | R07 | POST /api/v1/agencias/{agenciaId}/archivos/{archivoId}/permiso | R | PermisoArchivo | 200 Archivo | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R con evidencia. Autorizar desde Listo. Revocar desde Pendiente, Listo o Autorizado. Revocado es terminal y afecta todas las revisiones vinculadas. Un intento tardío nunca habilita la imagen. Motivo o evidencia de sólo blancos da 400. |
| ET_01 | R03 | GET /api/v1/agencias/{agenciaId}/comandos/{clave} | R O S P | - | 200 Resultado | 400, 401, 403, 404, 429, 503 | Sólo autor autenticado y autorizado para el recurso original. Ausencia no prueba que falló la operación. Reintentar con la misma clave. En suspensión sólo P concilia sus comandos E01_02 y E01_03 de esa agencia, sin datos comerciales. |

## OP-P y validación de exactitud

OP-P es el procedimiento interno propuesto para R en el entorno aislado. Reutiliza la identidad, la autorización local y la transacción de la API. Usa un comando operativo restringido, sin agregar una ruta HTTP abierta, otro motor ni acceso directo de personas a SQL. El alta se implementa con B22 y B23. La baja integrada con E02_13 se verifica en B32. El registro de verdad es permiso_precision en el primario. La planilla de control sólo referencia evidencia del ensayo.

1. O, S asignado o R carga una zona y propone la entrada de una revisión en borrador con E03_02, manteniendo precisión aproximada, confirmar_entrada falso y permitir_llegada falso. La propuesta queda privada. El respaldo de precisión se tramita antes del PUT exacto y es independiente de E02_10.
2. R verifica la fuente y solicita OP-P alta con clave, versión de concurrencia, agencia, revisión, referencia del documento e intervalo. El servicio comprueba vínculo activo de R, pertenencia a la oferta, borrador editable, entrada propuesta y plazo. Toma entrada del primario, responsable de la sesión y registrada_en del servidor. Registrar una sola fila por agencia y revisión, comando y actividad en una transacción. No escribir el documento ni el punto en trazas. Devolver confirmación privada, clave y versión actualizada de oferta. Misma clave e intención sólo reconcilian. Una segunda constancia distinta exige nueva revisión.
3. El PUT exacto posterior de R usa la versión actual. Verificar en la misma transacción agencia, revisión, entrada idéntica en SRID 4326 y fecha de servidor en [desde, hasta), con revocada_en nulo. Un permiso de otra agencia no se busca ni se revela. Con recurso local y permiso ausente, no iniciado, ajeno al punto, vencido o revocado devolver 422. Un recurso ajeno sigue sujeto al control de acceso. Con primario incierto devolver 503. Un cuerpo válido no crea la constancia. La navegación requiere además permitir_llegada verdadero. Guardar lugar invalida el permiso de difusión previo, nunca la prueba ya verificada para la misma entrada. Tras el cambio R debe confirmar difusión sobre el contenido final.
4. Al enviar, aprobar, mostrar, recuperar, copiar o entregar contenido exacto revalidar el respaldo. No deducir vigencia de Redis, un QR, el lote ZEN o el estado previo. Si se modifica o sustituye la entrada respaldada, no trasladar la autorización. Para otra entrada usar nueva revisión. Si la anterior es pública y existe riesgo, proteger primero.
5. OP-P baja de R exige motivo y versión actuales. Marcar revocada_en, revocada_por y motivo_revocacion juntos. Si la revisión respalda la oferta pública exacta, aplicar en esa transacción la barrera de E02_13, ocultar, incrementar contadores una vez y caducar preparaciones, incluso con reserva. Si sólo hay borrador, bloquear su exactitud sin afectar la versión pública independiente. La barrera de emergencia E02_13 puede activarse antes de completar el trámite de baja. Jamás depende de ZEN.
6. En el instante hasta, la lectura corta la precisión por la fecha incluso si el trabajador está detenido. Excluir de mapa y lista, denegar descarga y devolver 404 neutro en ficha y QR antes de exhibir antecedentes. Una retirada conserva 410 según el contrato. Ante incertidumbre devolver 503 sin material. En conciliación, un R registra la protección pendiente antes de cualquier reexhibición. Reabrir sólo tras aprobar una sucesora aproximada sin llegada y mostrarla expresamente. Una exacta posterior requiere respaldo nuevo. Conciliar permisos y bajas en B94 antes de abrir. Nunca asumir autorización para datos históricos.

## Contadores y elegibilidad

La versión de concurrencia Oferta.version cambia con toda mutación del agregado, incluso privada. Se usa en las cabeceras de escritura de oferta y en Revision, Ubicacion, VistaPrevia, Reserva y Cierre cuando exponen version_oferta. Oferta.version_comercial aumenta una sola vez por cambio de material o elegibilidad pública de la oferta. No aumenta por abrir, editar, enviar o rechazar un borrador sin impacto público.

E02_06 aporta ambos contadores. Sólo Preparar.version_oferta, Preparacion.version_oferta y preparacion.version_oferta toman el valor de Oferta.version_comercial. E04_04 coteja ese valor al preparar, devuelve 409 ante desfase y captura la revisión pública. E04_06 usa X-Version-Esperada de la propia preparación. Una copia válida incrementa su versión y pasa a Habilitada. Cada nueva lectura o copia relee la revisión pública, versión comercial, disponibilidad, visibilidad, agencia, habilitación del actor, permiso exacto, canal y derechos de imagen en el primario, también al reintentar. Un actor sin autorización no obtiene contenido. Un fallo de lectura indispensable devuelve 503.

Al publicar otra revisión, modificar precio publicado, ocultar, proteger, retirar, mostrar, reservar, liberar o cerrar, actualizar el contador comercial y caducar las preparaciones previas en la transacción. Cambios externos a la oferta, como suspensión, cambio de canal institucional o baja de imagen, invalidan todas las preparaciones afectadas aunque no cambie el contador de la oferta. Un vencimiento por reloj se proyecta en lectura sin escribir. La reactivación no revive material inválido. Una invalidación persistida incrementa la versión de preparación una sola vez. Con autor autorizado, E04_05 da 200 caducada sin texto ni url y E04_06 copiar da 409 sin contenido incluso con una clave previa. Una cancelación tampoco entrega material. ET_01 sólo concilia el resultado mínimo.

## Reserva e idempotencia

PR05 ejecuta primero la carrera sobre una publicada disponible, luego la ocultación con la versión resultante y por último la liberación por R con la versión actual. O no libera. En PR06 conciliar por ET_01 antes de reintentar. Misma persona, agencia, clave e intención devuelven el mismo identificador aunque la operación ya haya avanzado la versión. Cambiar a otra oferta propia y disponible en la ruta, con versión válida y cuerpo confirmado verdadero, da 409 por intención distinta. No reservar la segunda oferta. Cambiar confirmado a falso o añadir campos con clave nueva da 400 por forma.

## OP-D y descarte de borrador

OP-D se aplica al descarte sin revisión. El responsable R custodia el motivo en el registro externo restringido de la agencia. Antes de enviar, preparar el respaldo con agencia, persona_id de E01_01, Idempotency-Key, oferta, operación E02_13, acción retirar, folio y fecha. La clave única del registro es (agencia_id, persona_id, clave). No copiar el motivo a planillas compartidas ni a actividad, telemetría o resultado de API. El ejemplar externo conserva el motivo y el cotejo con el pedido. El folio nunca es la clave de otra agencia.

R coteja la constancia preparada y la versión antes de ejecutar. El adaptador operativo de la API comprueba por la clave compuesta un respaldo preparado e inmutable de esa intención y motivo, sin almacenar el texto en SQL. Falta o diferencia da 422. Si la consulta no es fiable, 503 y sin descarte. Si existe un comando confirmado, conciliar el resultado verificando identidad e intención antes de tratarlo como una acción nueva. El registro externo es una dependencia de este descarte y no condiciona el retiro de una publicación con revisión ni la protección de ubicación.

En el commit local conservar comando con su clave y una sola actividad oferta_descartada enlazada por comando_id. Si no hay revisión no crear publicacion. Con borrador existente conservar la revisión inmutable y el evento editorial. Tras la confirmación, R actualiza el estado externo y referencia el resultado mínimo. El registro externo y SQL no forman una única transacción. Si se pierde la respuesta, el autor con permiso consulta ET_01 y coteja recurso_id y versión. Si falta el resultado, mantener pendiente y reintentar con idéntica clave. El custodio autorizado reconcilia el folio mediante la clave compuesta sin exponer comando.id al cliente. Si el autor perdió acceso, escalar a conciliación operativa, sin otorgar acceso a terceros a ET_01. En B94 verificar que el mismo folio corresponde a un hecho y no rehacer el descarte.
