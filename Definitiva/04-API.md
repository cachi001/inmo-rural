# API y permisos

Perfil R14-S6. Las once decisiones siguen pendientes: esto no autoriza el piloto. El contrato ejecutable es [openapi.json](anexos/openapi.json).

[Índice](LEEME.md) · [OpenAPI 3.1](anexos/openapi.json) · Impacto de las 80 operaciones · [Matriz por rol](anexos/permisos.csv) · [208 casos de validación](anexos/casos-contrato.json)

Esta edición propone un subconjunto para un entorno aislado. Se mantienen identificadores y rutas de referencia bajo /api/v1. El documento no promete compatibilidad con un consumidor del contrato completo. No reemplazar silenciosamente una API desplegada. Si conviven clientes de perfiles distintos, separar su entorno o acordar una versión compatible antes de publicar.

**Alcance.** 52 operaciones, 107 esquemas alcanzables, 31 operaciones fuera del piloto. C-14 reemplazó las cinco de invitación (E01_06 a E01_10) por ocho nuevas (E01_14 a E01_21); los números eliminados no se reutilizan. E06, E08 y E09 no exponen rutas. E02 omite sugerencias y E07 omite el video. Verificar el bloqueo en interfaz, API, exportaciones y trabajadores. No ofrecer una respuesta de éxito vacía para simular una integración. Una operación fuera del contrato no autoriza acceso por otro medio.

R responsable de agencia · O operador · S soporte asignado · V visitante del catálogo de ensayo · U identidad autenticada · P plataforma. El asterisco indica acción restringida. No hay permiso por herencia de un rol a otro.

## Contrato S6 y cambios de compatibilidad

Se mantiene /api/v1 en el entorno de ensayo. El perfil 1.8.0-piloto.r14-s6 incorpora reemplazar_borrador, distingue la vista de agencia activa y restringe las respuestas de confirmación y preparación. Actualizar clientes de ensayo antes de cambiar de perfil. Las series T-S3 y T-S4 son antecedentes. T-S5 añade las pruebas de esta versión.

| Contexto | Permitido | Control de acceso |
| --- | --- | --- |
| P sin agencia previa | E01_02, E01_15, E01_16 y E01_17 | Alta con ID propuesto, solicitudes y lista de inmobiliarias con su contacto, sin equipo ni cartera. |
| P con suspendida | E01_04, E01_03, E01_21 y ET_01 propio administrativo | Sin marca ni cartera. E01_04 y E01_03 devuelven EstadoPlataforma. |
| R, O y S asignado | Acción comercial privada en agencia activa | Comprobar identidad y vínculo por acción. En suspensión bloquear. |
| U | E01_01 y E01_20 según contrato | Sólo su identidad y su contraseña temporal. Hasta cambiarla no se admite ninguna otra operación privada. |
| V | E04_01 a E04_03 en agencia habilitada | No exponer resultados de una suspendida. |
| V | E01_14 | Pedir el alta. No crea inmobiliaria, cuenta ni permiso. |

El control común de membresía activa y agencia activa aplica a R, O y S en acciones comerciales. Clerk prueba identidad. El backend resuelve el contexto por acción, sin herencia entre perfiles. U sólo puede consultar su identidad y cambiar su contraseña temporal. V consulta las tres rutas públicas de catálogo, puede pedir un alta y no recibe contenido de una suspendida. La suspensión corta el acceso comercial, el procesamiento ordinario y las preparaciones. Sólo permite la baja restrictiva interna de F02, además del control administrativo. Ninguna nueva lectura puede servir una respuesta vieja.

P requiere identidad verificada y facultad administrativa de plataforma sobre la agencia. E01_02 admite alta sin agencia previa. E01_04 responde a P exclusivamente con EstadoPlataforma, incluso en Activa. E01_03 devuelve la misma vista. Durante la suspensión sólo se admiten para P la lectura mínima, la conciliación ET_01 sobre sus propias E01_02, E01_03, E01_16 o E01_21, el reemplazo de la contraseña inicial y el restablecimiento mediante E01_03. Mantener aislados los demás comandos HTTP y la cartera. La excepción privada de baja OP_P_BAJA se limita a R activo y no habilita rutas comerciales. R, O y S sólo reciben Agencia en E01_04 cuando la agencia y su vínculo están activos.

Si se pierde la respuesta a la suspensión, P consulta ET_01 con la clave original. Ausencia no prueba fallo. Reconciliar o repetir la intención antes de una orden distinta. Consultar E01_04 para obtener la versión vigente y luego pedir estado activa con motivo, clave nueva y X-Version-Esperada. La plataforma verifica localmente una identidad responsable habilitada con vínculo R vigente, permisos revisados y constancia del control. P no consulta cartera ni listados comerciales. Responder 409 por versión vieja, 422 si falta un requisito o 503 si la comprobación es incierta. Sólo después del control correcto pasar a Activa con 200. Recalcular elegibilidad por recurso, sin reabrir lo oculto, retirado o vencido ni restaurar preparaciones caducadas. La agencia B no cambia.

En Texto exigir de 1 a 500 caracteres y al menos una letra del alfabeto de control o cifra 0–9. Ver F07. Tratar espacio ordinario, tabulación, salto de línea, espacio no separable, U+0085, U+200B y U+FEFF como blancos a estos efectos. Con identidad y acceso válidos, una ausencia obligatoria o sólo blancos da 400 antes de crear hechos de negocio. Q27–Q30 se convirtieron en T-S4-01 a T-S4-12. Cada familia prueba espacios, mezcla de blancos y una referencia de forma válida. Una referencia significativa no prueba vigencia, autenticidad ni alcance.

| Objeto | Versión que se compara | Ejemplo de PR10 |
| --- | --- | --- |
| Guardar edición privada | Oferta.version, concurrencia de la oferta | 12 pasa a 13. La comercial sigue en 7. |
| Preparar o recuperar | Oferta.version_comercial y revision_publica_id | E04_04 recibe version_oferta 7. La edición privada aislada conserva la preparación. |
| Habilitar copia | Preparacion.version en cabecera y comprobación de vigencia pública | Se revalida la oferta, la precisión y los derechos. La copia local no acredita envío. |
| Cambio comercial | La aprobación con nuevo precio incrementa version_comercial | 7 pasa a 8. GET propio 200 caducada. Copiar 409 sin texto ni URL. |

## Condiciones que se conservan

Se conserva /api/v1 con perfil aislado 1.8.0-piloto.r14-s6. Los límites de Ficha y VistaPrevia son más estrictos. Los clientes deben comprobar compatibilidad antes de adoptar el perfil. Continúan las demás operaciones activas, X-Revision-Id en E07_01 y el cuerpo cerrado de E04_06. Cobertura · Pruebas de dominio.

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
| R, O o S habilitado | Cambiar la entrada de una revisión respaldada con cuerpo y versión válidos | 422 | Sin cambio. Solicitar otra revisión a R. |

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

Un loteo es un agrupador, sin primera oferta ni recorrido de publicación. En local y departamento la previa devuelve tipo_fuera_piloto sin ficha. Impedir envío, aprobación y exhibición con 422 sin evaluar el motor. Registrar la decisión si hay un conflicto de estado. Ver [barrera sobre el acceso](03-Modulos.md).

## Contrato funcional E03

**Cuando se retira el permiso de ubicación exacta**

1. O o S informa al R de guardia sin copiar coordenadas privadas al registro de soporte. Escalar al suplente si no responde. Si el riesgo persiste, suspender el canal afectado por el procedimiento de contingencia. La alerta por sí sola no cambia permisos.
2. R solicita proteger_ubicacion por E02_13, con motivo, versión de oferta e idempotencia. Desde publicada u oculta, registrar el evento en publicacion con la revisión pública y su versión resultante. Mantener Oculta, incrementar versión comercial e invalidar preparaciones juntos. No consultar ZEN. En conflicto recargar y repetir con la intención actual. Si no se puede verificar vigencia, interrumpir la entrega.
3. Toda lectura controlada consulta elegibilidad en el primario. Hasta aprobar una sucesora aproximada, prohibir mostrar la protegida, también después de restaurar. Mientras está oculta devolver 404 público. Editar un borrador por sí solo no produce ese corte.
4. R valida punto público independiente y sin llegada, confirma difusión de la nueva revisión y la aprueba. Sigue oculta hasta mostrar expresamente. Para volver a exacta exigir una revisión posterior con nueva autorización y entrada confirmada. Nunca calcular el portón desde el contorno. Ver [invariantes](05-Datos.md).

## Contrato funcional E04

**Qué se mide.** E04_04 sólo devuelve 201 con texto y url en estado preparada vigente. E04_05 admite texto y url en preparada o habilitada vigentes. La revisión humana precede a E04_06. Al copiar, releer en el primario. Un cambio de precio, permiso, ubicación o disponibilidad obliga a descartar y preparar de nuevo. En el instante en que la respuesta habilitada correcta trae texto y enlace finaliza el tiempo. enlace representa la misma dirección vigente que url. No se requiere enviar. Cancelar siempre omite el contenido. El saludo predefinido sólo se compone localmente y no se transmite.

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
| E01_01 | R04 | GET /api/v1/me | U | - | 200 Sesion | 400, 401, 403, 404, 429, 503 | El sujeto proviene de Clerk. Devuelve únicamente sus propios vínculos activos. En AC9, usar persona_id de la sesión para el expediente OP-D. La API deriva y controla el autor. |
| E01_02 | R04 | POST /api/v1/agencias | P | AltaAgencia | 201 AltaRealizada | 400, 401, 403, 404, 409, 422, 429, 503 | Alta asistida de una inmobiliaria y su encargado en una unidad. Conservar el identificador propuesto para conciliar. 409 si la dirección web está ocupada; 422 si el correo tiene una cuenta sin verificar. La contraseña temporal se devuelve una única vez; un reintento o la conciliación nunca la repiten. |
| E01_03 | R04 | PUT /api/v1/agencias/{agenciaId}/estado | P | EstadoAgencia | 200 EstadoPlataforma | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo P administra estado, también desde Suspendida. Verificar versión y, al reactivar, responsable activo, vigencia y permisos. 409 por versión, 422 por control insuficiente. Suspender corta comercio, enlaces y procesamiento. Responder sólo id, estado y version. Motivo o evidencia de sólo blancos da 400. Aviso de baja pendiente da 422. Ante incertidumbre 503. Sólo P reactiva tras la conciliación completa. |
| E01_04 | R04 | GET /api/v1/agencias/{agenciaId} | R O S P | - | 200 VistaAgencia | 400, 401, 403, 404, 429, 503 | P recibe EstadoPlataforma con id, estado y version aun en suspensión. R, O y S asignado reciben Agencia sólo en Activa. Sin cartera para P. VistaAgencia sólo admite la rama ampliada con estado activa. Validar además el perfil en el servidor. |
| E01_05 | R04 | PUT /api/v1/agencias/{agenciaId} | R | CambiarAgencia | 200 Agencia | 400, 401, 403, 404, 409, 422, 429, 503 | Mantener el slug reservado y registrar el cambio. |
| E01_11 | R04 | GET /api/v1/agencias/{agenciaId}/miembros | R O | - | 200 PaginaMiembro | 400, 401, 403, 404, 429, 503 | Para asignación sólo se devuelven miembros locales y sus identificadores. |
| E01_12 | R04 | GET /api/v1/agencias/{agenciaId}/miembros/{miembroId} | R | - | 200 Miembro | 400, 401, 403, 404, 429, 503 | Limitar lectura a la agencia sobre la que se administra. |
| E01_13 | R04 | POST /api/v1/agencias/{agenciaId}/miembros/{miembroId}/cambios | R | CambiarMiembro | 200 Miembro | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R. activar desde pendiente o suspendida, suspender desde activa, revocar desde pendiente, activa o suspendida. perfil sólo en activa. Revocada es terminal. Motivo obligatorio. Proteger al último R activo. El cambio de perfil conserva Activa. Faltante 400, conflicto 409 y degradación del último R 422. Motivo o evidencia de sólo blancos da 400. |
| E01_14 | R04 | POST /api/v1/solicitudes | V | SolicitarAlta | 202 SolicitudRecibida | 400, 429, 503 | Pública. Queda pendiente y no crea inmobiliaria, cuenta ni permiso, ni reserva la dirección web propuesta. Con una pendiente del mismo correo responde igual y no crea otra. Límite por origen. |
| E01_15 | R04 | GET /api/v1/solicitudes | P | - | 200 PaginaSolicitud | 400, 401, 403, 404, 429, 503 | Solo P. Contiene datos personales. |
| E01_16 | R04 | POST /api/v1/solicitudes/{solicitudId}/resolucion | P | ResolverSolicitud | 200 SolicitudResuelta | 400, 401, 403, 404, 409, 422, 429, 503 | Solo P. Se aprueba una pendiente o una rechazada, y se rechaza solo una pendiente. Aprobar es definitivo: crea en una unidad la inmobiliaria activa y su encargado activo. 409 si el estado no lo admite o la dirección web está ocupada; 422 si el correo tiene una cuenta sin verificar. La contraseña temporal se devuelve una única vez; un reintento o la conciliación nunca la repiten. |
| E01_17 | R04 | GET /api/v1/agencias | P | - | 200 PaginaAgenciaAdministrada | 400, 401, 403, 404, 429, 503 | Solo P. Datos de contacto, encargado inicial y estado, sin equipo ni cartera. |
| E01_18 | R04 | POST /api/v1/agencias/{agenciaId}/miembros | R | SumarMiembro | 201 MiembroSumado | 400, 401, 403, 404, 409, 422, 429, 503 | Solo R. El vínculo queda activo. Una cuenta existente se vincula solo por correo verificado y sin cambiar su contraseña ni su nombre. 409 si ya está en el equipo; 422 si el correo está sin verificar. La contraseña temporal se devuelve una única vez; un reintento o la conciliación nunca la repiten. |
| E01_19 | R04 | POST /api/v1/agencias/{agenciaId}/miembros/{miembroId}/clave | R | - | 200 Acceso | 400, 401, 403, 404, 409, 422, 429, 503 | Solo R, si la emitió su inmobiliaria y la persona no eligió la suya; si no, 409. La anterior deja de servir. La contraseña temporal se devuelve una única vez; un reintento o la conciliación nunca la repiten. |
| E01_20 | R04 | PUT /api/v1/me/clave | U | CambiarClave | 204 | 400, 401, 403, 409, 422, 429, 503 | Solo con una contraseña temporal vigente: vencida da 403 y sin cambio pendiente da 409. Corta, filtrada o igual a la temporal da 422, y el cambio sigue pendiente. Cierra las otras sesiones. No se concilia: ante la duda se consulta /me. |
| E01_21 | R04 | POST /api/v1/agencias/{agenciaId}/clave-inicial | P | - | 200 Acceso | 400, 401, 403, 404, 409, 422, 429, 503 | Solo P, y mientras esa persona no haya elegido la suya; si no, 409. La anterior deja de servir. La contraseña temporal se devuelve una única vez; un reintento o la conciliación nunca la repiten. |
| E02_01 | R04 | GET /api/v1/agencias/{agenciaId}/inmuebles | R O S | - | 200 PaginaBien | 400, 401, 403, 404, 429, 503 | Filtrar por tipo o código, incluidos los que carecen de oferta. |
| E02_02 | R04 | POST /api/v1/agencias/{agenciaId}/inmuebles | R O S | AltaBien | 201 Bien | 400, 401, 403, 404, 409, 422, 429, 503 | Validar los seis tipos, código, conjunto y número de lote en la misma agencia. Loteo sólo agrupa, sin stock. |
| E02_03 | R04 | GET /api/v1/agencias/{agenciaId}/inmuebles/{inmuebleId} | R O S | - | 200 Bien | 400, 401, 403, 404, 429, 503 | Nunca incluir ventas privadas en los datos del inmueble. |
| E02_04 | R04 | POST /api/v1/agencias/{agenciaId}/ofertas | R O S | CrearOferta | 201 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | Loteo como agrupador no abre oferta y da 422. Local y departamento sólo admiten borrador privado. Referencia única e inmutable por agencia. La oferta puede existir sin revisión. Referencia única retenida aun tras descartar. |
| E02_05 | R04 | GET /api/v1/agencias/{agenciaId}/ofertas | R O S | - | 200 PaginaOferta | 400, 401, 403, 404, 429, 503 | Filtros por referencia, inmueble, visibilidad y disponibilidad. Borradores restringidos al panel. |
| E02_06 | R04 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId} | R O S | - | 200 Oferta | 400, 401, 403, 404, 429, 503 | Devuelve los identificadores de la revisión de trabajo y última aprobada cuando existen. Con borrador vigente incluir revision_trabajo_id actual. Obtener versión para editar mediante esta lectura. |
| E02_08 | R05 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/borrador | R O S | Edicion | 200 Revision | 400, 401, 403, 404, 409, 422, 429, 503 | Borrador editable. Pendientes expresos, sin texto de origen. Asociar fotos de la misma agencia y oferta por foto_revision. La asociación no otorga derechos. Una revisión enviada queda congelada. Casa con base ha sólo puede conservarse como borrador. Con permiso para otra entrada no modificar ese acceso en la misma revisión. R puede relevar el borrador mediante E02_12 desde R08. |
| E02_09 | R05 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId} | R O S | - | 200 Revision | 400, 401, 403, 404, 429, 503 | Sólo revisión propia de esa oferta y agencia. El contenido de la edición nunca devuelve texto_origen. |
| E02_10 | R08 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/difusion | R | PermisoDifusion | 200 Revision | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo en borrador. Se invalida al cambiar contenido, fotos o lugar. Sin permiso conservar fuera de publicación. Motivo o evidencia de sólo blancos da 400. |
| E02_11 | R08 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/previa | R O S | - | 200 VistaPrevia | 400, 401, 403, 404, 429, 503 | Si existen faltantes, devolver 200 con lista y sin ficha. Sin cubierta no hay ficha de casa. Usar tipo_fuera_piloto para los tipos sin política. Sin RN08 indispensable, 503. Si la casa tiene base ha agregar base_no_admitida. Sin faltantes, incluir ficha de previa sólo si es elegible para esa proyección. Si no puede proyectarse, indicar el motivo en faltantes. Total redondeado fuera del rango de Importe añade total_fuera_rango y excluye ficha. |
| E02_12 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revision | R O* S* | DecidirRevision | 200 ResultadoRevision | 400, 401, 403, 404, 409, 422, 429, 503 | R, O y S asignado envían. Sólo R aprueba o rechaza con motivo. RN08 al enviar y aprobar. Con faltantes devolver 422 sin transición, incluso si el tipo queda fuera del piloto. Rechazar no usa el motor. Aprobar no desoculta. Casa con base ha no pasa a revisión ni se aprueba. Devuelve 422. Motivo o evidencia de sólo blancos da 400. Sólo R puede usar reemplazar_borrador con revision_id y motivo sobre la revisión editable, aun incompleta. Sin RN08. Devuelve 200 ReciboRelevo con el ID histórico de la sucesora. Las demás acciones devuelven Oferta. Bajo barrera, aprobar sucesora exacta da 422. No publica. Total fuera de rango al enviar o aprobar da 422. Requerir motivo significativo para rechazar o reemplazar. Si falta, 400. |
| E02_13 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/visibilidad | R | CambioVisibilidad | 200 Oferta | 400, 401, 403, 404, 409, 422, 429, 503 | R puede ocultar, proteger_ubicacion o retirar sin ZEN. Proteger oculta y marca la revisión vigente incluso si ya estaba oculta. Reabrir sólo con sucesora aproximada aprobada. Mostrar exige RN08. Resolver reserva antes de retirar. Retirada es terminal. En borrador retirar equivale a descartar. Sin revisión usar actividad y comando. Sólo al descartar la oferta en Borrador con revisión en decisión devolver 422 por esa causa. Proteger prevalece aun con sucesora enviada o reserva y no cambia la decisión pendiente. Para mostrar partir de Oculta, sin barrera pendiente y con base admitida. Motivo o evidencia de sólo blancos da 400. Sin revisión, cotejar respaldo OP-D por agencia, persona y clave. Sin constancia válida, 422. Si es incierta, 503. Mostrar con total fuera de rango da 422. OP-P baja no depende de OP-D. Si hay barrera, no aprobar una sucesora exacta. Rechazar motivo sin letra ni cifra admitida con 400. En oferta oculta heredada, mostrar con total excesivo da 422. |
| E02_14 | R08 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/publicaciones | R O S | - | 200 PaginaEventoEditorial | 400, 401, 403, 404, 429, 503 | Orden descendente por versión resultante. Nunca exponer el dossier privado en el catálogo. Sin revisión no hay fila editorial en el descarte. Su constancia queda en actividad. |
| E03_01 | R05 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/ubicacion | R O S | - | 200 Ubicacion | 400, 401, 403, 404, 429, 503 | La lectura queda acotada a revisores y editores asignados. |
| E03_02 | R05 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/lugar | R O* S* | Lugar | 200 Ubicacion | 400, 401, 403, 404, 409, 422, 429, 503 | O y S proponen. R confirma y autoriza. Usar E02_13 antes de reducir precisión vigente. El borrador no despublica. Exacta sin confirmar_entrada o sin entrada da 400. Cuerpo válido sin rol da 403. Con R, origen privado de zona o ausencia de permiso de precisión da 422. Exacta permitida sin navegación da 200 sin llegada pública. Consultar permiso_precision por agencia, revisión y entrada antes de persistir. Si falta o venció, 422. Si la lectura falla, 503. Mover una entrada ya respaldada devuelve 422. Obtener primero otra revisión mediante E02_12. No trasladar permisos. |
| E03_03 | R05 | PUT /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/parcela | R O* S* | Parcela | 200 Ubicacion | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo R confirma. Guardar un contorno nunca mueve el acceso. Requiere lugar previo en borrador. |
| E04_01 | R09 | GET /api/v1/publico/{slug}/ofertas | V | - | 200 PaginaFicha | 400, 404, 429, 503 | Sólo elegibles. Sin geometría pública excluir de bbox. Medida obligatoria con min_m2/max_m2, min_m2 con minimo_exclusivo y moneda con max_total/max_ha. Rango invertido o combinación incompleta da 400. Comparar decimales sin redondear, misma base y moneda. Casas sólo por total o consulta. No participan en max_ha. No listar totales fuera de rango. |
| E04_02 | R09 | GET /api/v1/publico/{slug}/ofertas/{referencia} | V | - | 200 VistaPublica | 400, 404, 410, 429, 503 | Sólo ficha elegible con canal de ensayo o antecedente mínimo de reserva o cierre. Admitir texto autorizado sin fotos. Oculta o borrador 404, retirada 410 neutro. Una ficha con total fuera de rango no se entrega. Recurso no elegible da 404, sin alterar el 410 de una retirada. |
| E04_03 | R09 | GET /api/v1/publico/{slug}/ofertas/{referencia}/imagenes/{archivoId} | V | - | 200 JPEG / PNG | 400, 404, 410, 429, 503 | Revalidar publicación, disponibilidad, revisión y permiso del archivo. Desactivar caché compartida y no redirigir al original. |
| E04_04 | R10 | POST /api/v1/agencias/{agenciaId}/preparaciones | R O | Preparar | 201 PreparacionCreada | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo oferta y versión. Devolver 201 con preparación propia, texto y url para revisión. No termina la medición. Sin pedido, saludo ni destinatario. Enviar version_oferta igual a Oferta.version_comercial. Persistir ese valor y la revisión pública. Conflicto 409 si no coincide. Conciliar la misma intención antes de comparar la versión actual. Revalidar en primario. Sólo preparada vigente repite 201 con el mismo ID. Si caducó, fue habilitada o cancelada, devolver 409 sin contenido. Verificación incierta da 503. Texto significativo de 1 a 2.000 caracteres. No entregar material fuera de contrato. |
| E04_05 | R10 | GET /api/v1/agencias/{agenciaId}/preparaciones/{preparacionId} | R O | - | 200 Preparacion | 400, 401, 403, 404, 429, 503 | Sólo el autor autorizado. Revalidar en primario. Preparada o habilitada requiere texto y url. Cambios invalidan la preparación. Caducada o cancelada omite ambos. Habilitada también caduca por vencimiento, baja o cambio. GET autorizado 200 caducada sin texto ni url, sin escribir. Comparar versión comercial, revisión pública y elegibilidad. Editar sólo un borrador no caduca. Si hay contenido, conservar exactamente el texto revisado y la URL. Tras recuperar comprobar caducidad antes de servir. |
| E04_06 | R10 | POST /api/v1/agencias/{agenciaId}/preparaciones/{preparacionId}/salida | R O | Salida | 200 Habilitacion | 400, 401, 403, 404, 409, 422, 429, 503 | Sólo accion copiar o cancelar. Rechazar todo campo adicional con 400. Revalidar al copiar. Habilitada exige texto y enlace vigente, equivalente a url de la preparación. Cancelar omite ambos. Sin envío. Al copiar una preparación caducada devolver 409 sin texto ni enlace, incluso con la misma clave. Si falla la comprobación indispensable, 503. La cabecera usa Preparacion.version. Revalidar Oferta.version_comercial, revisión pública y derechos al copiar. Texto idéntico al revisado, de 1 a 2.000 caracteres y enlace igual a url. Si el material cambió, 409 sin contenido. |
| E05_01 | R08 | GET /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/operaciones | R O | - | 200 Historial | 400, 401, 403, 404, 429, 503 | La respuesta omite importes y sólo resume la integridad de la venta. |
| E05_02 | R08 | POST /api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reservas | R O | Reservar | 200 Reserva | 400, 401, 403, 404, 409, 422, 429, 503 | R u O confirman una reserva activa por oferta publicada. El bloqueo es transaccional y no vence solo. No cobrar señas. Conflicto de clave e intención por cambio de oferta válida da 409. Cuerpo inválido da 400. El confirmado de ET_01 identifica la reserva y devuelve 200 y la versión de oferta resultante. |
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
| ET_01 | R03 | GET /api/v1/agencias/{agenciaId}/comandos/{clave} | R O S P | - | 200 Resultado | 400, 401, 403, 404, 429, 503 | Sólo autor autenticado y autorizado para el recurso original. Ausencia no prueba que falló la operación. Reintentar con la misma clave. En suspensión sólo P concilia sus comandos E01_02 y E01_03 de esa agencia, sin datos comerciales. En confirmado de E02_13 y E05_02 exigir ID, versión y código 200. En E04_04 confirmado exigir ID y versión de la preparación y código 201. En pendiente pueden faltar. Aceptar sólo el operationId exacto entre las 24 mutaciones HTTP. E02_12 confirmado exige ID de oferta, versión y 200. OP-P se concilia en privado, fuera de esta ruta. |

## OP-P y validación de exactitud

OP-P es el procedimiento interno propuesto para R en el entorno aislado. Reutiliza la identidad, la autorización local y la transacción de la API. Usa un comando operativo restringido, sin agregar una ruta HTTP abierta, otro motor ni acceso directo de personas a SQL. El alta se implementa con B22 y B23. La baja integrada con E02_13 se verifica en B32. El registro de verdad es permiso_precision en el primario. La planilla de control sólo referencia evidencia del ensayo.

1. O, S asignado o R carga una zona y propone la entrada de una revisión en borrador con E03_02, manteniendo precisión aproximada, confirmar_entrada falso y permitir_llegada falso. La propuesta queda privada. El respaldo de precisión se tramita antes del PUT exacto y es independiente de E02_10.
2. R verifica la fuente y solicita OP-P alta con clave, versión de concurrencia, agencia, revisión, referencia del documento e intervalo. El servicio comprueba vínculo activo de R, pertenencia a la oferta, borrador editable, entrada propuesta y plazo. Toma entrada del primario, responsable de la sesión y registrada_en del servidor. Registrar una sola fila por agencia y revisión, comando y actividad en una transacción. No escribir el documento ni el punto en trazas. Devolver confirmación privada, clave y versión actualizada de oferta. Misma clave e intención sólo reconcilian. Una segunda constancia distinta exige nueva revisión.
3. El PUT exacto posterior de R usa la versión actual. Verificar en la misma transacción agencia, revisión, entrada idéntica en SRID 4326 y fecha de servidor en desde, hasta), con revocada_en nulo. Un permiso de otra agencia no se busca ni se revela. Con recurso local y permiso ausente, no iniciado, ajeno al punto, vencido o revocado devolver 422. Un recurso ajeno sigue sujeto al control de acceso. Con primario incierto devolver 503. Un cuerpo válido no crea la constancia. La navegación requiere además permitir_llegada verdadero. Guardar lugar invalida el permiso de difusión previo, nunca la prueba ya verificada para la misma entrada. Tras el cambio R debe confirmar difusión sobre el contenido final.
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

## Comportamiento y precedencia de R14-S6

### Precisión S5-A02 · Falta una salida para un borrador con permiso

El reemplazo resuelve un error en la revisión de trabajo de una oferta que debe conservarse. Puede existir o no una publicación anterior. E02_12 admite la acción reemplazar_borrador con revision_id y motivo significativo de tipo Texto. Sólo R habilitado. Exigir Idempotency-Key y X-Version-Esperada de la oferta. El identificador debe apuntar al borrador actual de esa misma oferta y agencia. No aplicar a una oferta retirada o cerrada. Una revisión enviada debe resolverse por su circuito de decisión.

En una transacción del primario bloquear la oferta, comprobar versión, cerrar primero v2 como reemplazada y registrar el motivo sólo en esa revisión. Abrir v3 con nuevo ID, número consecutivo y autor actual. Copiar el contenido editorial de v2 y recalcular pendientes. No copiar asociaciones de fotos, ubicación, entrada, contorno, permisos de precisión, autorización de difusión ni aprobaciones. Conservar los antecedentes de v2 inmutables e inelegibles. El nuevo estado de ubicación es Sin punto. Asociar de nuevo sólo fotos con derechos verificados. Nunca modificar el origen del archivo.

La misma transacción registra comando y una actividad revision_reemplazada que apunta a v2, incrementa Oferta.version una vez y devuelve 200 ReciboRelevo con revision_trabajo_id de v3. Mantener referencia, revision_publica_id, visibilidad, disponibilidad, preparación elegible y version_comercial. Sin evento de publicación, OP-D ni RN08. En fallo revertir ambas transiciones. Una repetición autorizada recupera el mismo resultado. Dos intenciones distintas con igual versión producen un éxito y un 409. Motivo ausente o blanco da 400, rol insuficiente con cuerpo válido 403, origen inválido 422 e incertidumbre esencial 503.

Ejemplo de AC6. v1 publicada permanece igual. En v2 falta superficie y el permiso corresponde a A. No se obliga a completar o enviar v2 para poder sustituirla. R la reemplaza, propone B en v3 y obtiene otro respaldo si requiere precisión exacta. Si el riesgo se refiere a la ubicación publicada, protegerla primero.

### Precisión S5-A03 · La protección urgente y el 422 se superponen

Separar los estados de la oferta y de la revisión. Tras verificar identidad, agencia, rol, cuerpo, clave y versión, E02_13 con proteger_ubicacion sobre Publicada u Oculta tiene prioridad sobre la condición de revisión enviada. R puede proteger aunque la sucesora esté en decisión o la oferta reservada. La baja OP-P sobre la precisión vigente aplica la misma barrera en el commit. No requiere ZEN, Redis ni expediente OP-D. La barrera urgente también puede preceder a la baja formal. Conciliar una misma intención sin duplicar efectos.

Mantener la sucesora en decisión y la reserva intactas. Ocultar, marcar la revisión pública afectada, incrementar los contadores aplicables una vez e invalidar preparaciones en la misma transacción. La barrera exige una sucesora aprobada aproximada, sin llegada, y una orden posterior de mostrar. Si la enviada era exacta, bloquear su aprobación con 422 mientras rija la barrera. R puede rechazarla y crear una aproximada. No levantar el corte por aprobar, liberar la reserva, reiniciar ZEN ni restaurar una copia.

La restricción de 422 por revisión en decisión se aplica al descarte de oferta en Borrador mediante retirar. Las demás restricciones de retiro, incluido resolver antes la reserva, permanecen vigentes. Ante 409 recargar y conciliar. Ante incertidumbre esencial cortar entrega y responder 503. Si se comunica una baja durante la suspensión, mantener la entrega bloqueada y tramitar OP_P_BAJA según F02. Antes de reactivar, cotejar permisos y constancias. Si falta certeza, conservar la suspensión y escalar a operación. No habilitar OP-P a un vínculo inactivo. P no recibe ni modifica la cartera.

### Precisión S5-A04 · La confirmación puede omitir datos de cotejo

ET_01 devuelve 200 Resultado al consultar un comando accesible. El campo operacion identifica el comando HTTP y codigo conserva su estado HTTP original. Para E02_12 y E02_13 exigir ID de oferta, código 200 y versión resultante de oferta. Para E05_02 exigir ID de reserva, código 200 y versión resultante de oferta. Para E04_04 exigir ID de preparación, código 201 y versión propia inicial. El identificador de operación es el operationId registrado por el servicio. La confirmación de estas cuatro operaciones requiere los tres campos no nulos y versión positiva. En pendiente pueden faltar. No imponerlos indiscriminadamente al resto de operaciones.

La invariante se verifica al confirmar comando en la misma transacción. Un confirmado incompleto tras restauración bloquea la conciliación. No inventar una versión con el estado actual. Si el resultado indispensable no se puede verificar, 503 sin contenido y revisión operativa. Ausencia no demuestra ausencia del efecto. Mantener comprobación de autor, pertenencia e intención y excluir motivos, coordenadas y textos comerciales de la respuesta.

### Precisión S5-A05 · El esquema admite una agencia suspendida completa

E01_04 usa VistaAgencia con dos ramas. EstadoPlataforma contiene sólo id, estado y version. Agencia en esta unión sólo admite estado activa. Mantener el tipo general de otros usos. El backend elige la rama por acción y perfil. P recibe exclusivamente la mínima, incluso cuando A está activa. Un miembro de A sólo obtiene la amplia con permiso vigente y agencia activa. En suspensión, sin respuesta amplia. Verificar que B no cambia. La validación JSON no sustituye el control por perfil.

### Precisión S5-A06 · Faltan vínculos de baja y recuperación

H02 incluye explícitamente B32 en R08 para integrar la baja OP-P. H08 incluye B94 en R12 para conciliar el descarte OP-D. PR46 parte de una copia anterior a ambos hechos y del registro posterior bajo custodia. Verificar que la revocación, la barrera, el corte de descarga y la caducidad sobreviven a la restauración. Para el descarte sin revisión localizar por agencia, persona y clave un único folio, un comando confirmado y una actividad de oferta descartada, sin evento de publicación. Cotejar oferta, acción, código y versión, sin duplicar la operación.

Repetir con el folio faltante, duplicado, de otra agencia o con versión discordante. Mantener aislamiento y retorno manual mientras exista una diferencia. B94 exige además los tres objetivos D08 acordados y medidos. Sin conciliación completa B57 queda bloqueado. AC3 comprueba el retorno manual por separado. Registrar sólo referencias de prueba en Conciliacion-PR46.csv.

### Precisión S5-A07 · PR08 adelanta una comprobación de respuesta

PR08 se completa en R09 con B33 y B89. Verificar la salida de E04_01, ficha y QR por E04_02 y descarga de imagen depurada por E04_03. La pérdida de permiso exacto corta el acceso, con 404 neutro en ficha y QR de una publicada afectada. No se solicita respuesta comercial en esa etapa.

En R10, B38 ejecuta PR10. Preparar mientras la oferta es elegible y probar en escenarios independientes la baja OP-P, la expiración a la hora hasta y la protección con sucesora enviada. Para el autor aún autorizado E04_05 devuelve 200 caducada sin texto ni url. E04_06 copiar devuelve 409 sin material con clave previa o nueva. Repetir sobre la candidata en R13.

### Precisión S5-A08 · Falta decidir el reintento de preparación

Al perder un 201 de E04_04, consultar ET_01 con la identidad y clave originales. Antes de aplicar una orden nueva, comprobar acceso e intención, incluida oferta y versión comercial solicitada. Otra intención con la misma clave devuelve 409. Para la misma intención confirmada verificar la preparación original y la elegibilidad actual en el primario. Sólo si sigue preparada y vigente repetir 201 PreparacionCreada con el mismo ID, texto y url sin otra creación. No reiniciar el vencimiento. Si es caducada, cancelada, habilitada o ya no elegible, devolver 409 sin contenido. Acceso perdido sigue la denegación del contrato. Lectura esencial incierta da 503.

Conservar el 201 original en la conciliación aun si el reintento actual resulta 409. Una clave nueva crea otra intención y requiere versión comercial actual y elegibilidad. GET de la propia preparación usa Preparacion, que sí admite proyección caducada sin contenido. E04_06 usa la versión de la preparación. La medición termina al habilitar una respuesta correcta, sin acreditar envío.

### Precisión S5-A09 · AC9 no explicita el origen de persona_id

Antes de OP-D en AC9, la identidad autenticada U invoca E01_01. La persona habilitada como R en la agencia prepara el folio con su persona_id verificado, la agencia y la clave de la intención. La API deriva el autor de la sesión y comprueba su vínculo. No se incorpora persona_id al cuerpo de E02_13. Probar otra agencia y otro autor. Una constancia ajena no satisface la intención. Se incorpora E01 a la participación API de AC9 y se conserva su responsabilidad funcional en E02 y E05.

### Precisión S5-A10 · El total rural puede superar el formato de salida

Se propone conservar Importe con dos decimales y hasta 16 enteros. Con precio por ha calcular el total exacto en decimal de precisión suficiente antes de filtrar. Para la salida, si el total positivo exacto es inferior a 0,01 omitir total. En los demás casos redondear mitad hacia arriba y verificar el máximo 9.999.999.999.999.999,99. Para consulta expresa no hay total. Nunca truncar un exceso, convertirlo en consulta ni publicar una ficha monetaria incompleta para eludir la validación.

Si precio y superficie individuales son válidos, permitir el borrador. E02_11 devuelve 200 con total_fuera_rango en faltantes y sin ficha. E02_12 al enviar o aprobar y E02_13 al mostrar devuelven 422, sin transición. Para un dato previo fuera de rango, cortar proyección, excluirlo de lista y mapa y exigir corrección. La forma inválida de un importe individual sigue dando 400. ZEN RN08 no recibe importes.

PR11 compara un campo de 1 ha por 9.999.999.999.999.999,99 con otro de 2 ha por 5.000.000.000.000.000,00 por ha. El segundo excede el máximo en un centavo. Con 1,5 ha por 100,01 el total de 150,015 se compara sin redondear y se muestra como 150,02. Estos importes de frontera son sintéticos.

Los ejemplos T-S5-01 a 18 replican Z01–18 de la auditoría. Z01, Z03 y Z08 ahora se rechazan. Z17 sigue siendo válido por forma, pero el dominio impide publicar un exceso aunque se omita el total. T-S5-19 a 40 cubren el relevo, la respuesta de alta y los confirmados. Consultar [pruebas de dominio.

## Condiciones de aceptación de S6

Catálogo literal de comandos · Pruebas de dominio · [Validaciones de forma](anexos/casos-contrato.json)

```mermaid
flowchart TD
 A["R reemplaza v2 por v3 con clave K1"] --> B["Se confirma el relevo y se pierde el 200"]
 B --> C["Otro relevo autorizado crea v4 con clave K2"]
 C --> D["Consultar ET_01 y repetir K1"]
 D --> E["Recibo original con v2 y v3"]
 D --> F["E02_06 identifica v4 como vigente"]
```

Mermaid editable · Gráfico

Ejemplo de 200 en reemplazar_borrador. Los identificadores son sintéticos.

```json
{
  "accion": "reemplazar_borrador",
  "oferta_id": "00000000-0000-4000-8000-000000000002",
  "revision_reemplazada_id": "00000000-0000-4000-8000-000000000005",
  "revision_trabajo_id": "00000000-0000-4000-8000-000000000006",
  "version_resultado": 8
}
```

### Precisión F02 · Una baja durante la suspensión carece de salida operativa

Propuesta para D03. Ante un aviso en una agencia suspendida, operación registra fecha, referencia reservada, agencia y responsable en el expediente restringido. Deja la comprobación de reactivación pendiente. El canal debe serializar la recepción de avisos y la comprobación de reapertura por agencia. Si no puede demostrar que revisó el último aviso, mantener suspensión. La planilla sólo documenta el ensayo.

Excepción limitada a la baja interna OP_P_BAJA. Sólo R identificado y con vínculo local vigente puede solicitar el corte usando la referencia del aviso verificado. El adaptador resuelve permiso y versión en el primario sin entregar inventario a R. Exigir motivo, clave y versión confirmada por el procedimiento. No conceder acceso comercial, consulta pública, alta de permisos ni otras mutaciones. Una discrepancia de versión requiere cotejo y nueva confirmación. Un vínculo inactivo jamás opera. Si no hay R habilitado o el aviso no está identificado, operación conserva el bloqueo y escala al titular.

El primario registra revocación y actividad y, cuando afecta a la revisión pública exacta, barrera, ocultación y caducidad en un único cambio. Conciliar por el canal interno y cotejar el expediente. P recibe sólo el resultado del control administrativo. E01_03 devuelve 422 si falta una constancia o queda un aviso pendiente y 503 si la comprobación es incierta. Con los requisitos completos puede reactivar. Recalcular entrega por recurso sin levantar la barrera. Verificar que B permanece independiente.

### Precisión F03 · La identidad del comando no está cerrada

El conjunto OperacionConciliable se deriva de las 25 mutaciones HTTP que pertenecen a una agencia; E01_14 y E01_20 no se concilian. Ninguna conciliación devuelve una contraseña. Coincidencia literal, sin recorte ni alias. Un código mal formado invalida el resultado. Un cliente no debe interpretar una respuesta inválida como confirmación ni iniciar una intención distinta. El productor debe rechazar su propia proyección inconsistente con 503, sin material. Al confirmar E02_12 y E02_13 usar ID y versión resultante de oferta con código 200. E05_02 usa ID de reserva y versión de oferta con 200. E04_04 usa ID y versión inicial de preparación con 201.

OP_P_ALTA y OP_P_BAJA son identificadores internos de comando. La conciliación se realiza por el adaptador privado, previa verificación de autor, agencia y facultad vigente. El ámbito de unicidad sigue siendo agencia, persona y clave. La firma de intención vincula operación, destino, versión y contenido validado. Una clave reutilizada para otro propósito genera conflicto, sin efecto. ET_01 nunca devuelve esos nombres. Ante intento de consultar una clave exclusivamente interna por HTTP, aplicar las denegaciones de acceso y, sin recurso HTTP visible, 404 neutro.

Ante pérdida de confirmación recuperar primero el estado interno con la misma clave. Confirmado exige ID de permiso y versión resultante de la oferta. Pendiente mantiene la espera, sin una segunda escritura. Ante ausencia verificar antes de repetir la intención exacta. Si no se puede conciliar, bloquear y escalar. En suspensión sólo se permite conciliar la propia baja restrictiva. No transportar el punto, motivo ni documento en la confirmación.

### Precisión F04 · El reintento tardío del relevo queda ambiguo

Cambio contractual de ensayo. E02_12 devuelve 200 ResultadoRevision. Enviar, aprobar y rechazar devuelven Oferta. Sólo reemplazar_borrador devuelve ReciboRelevo. La operación de relevo no devuelve una instantánea de la oferta. El recibo registra accion, oferta_id, revision_reemplazada_id de v2, revision_trabajo_id de la sucesora v3 al confirmar y version_resultado de oferta en ese momento.

En la misma transacción conservar comando.recurso_id de la oferta, codigo 200 y version_resultado. La actividad revision_reemplazada de ese comando identifica v2. La sucesora corresponde a la misma agencia y oferta con número de v2 más uno. Exigir una única coincidencia y dos ID distintos. Validar estos invariantes en dominio y tras restauración. Si no se pueden reconstruir, bloquear con 503 y conciliar sin recrear el relevo. No añadir una tabla ni copiar motivos en el recibo.

Al perder la respuesta, consultar ET_01. Con acceso vigente, repetir exactamente la intención, incluida la versión inicial, antes de comparar con la versión actual. El resultado repetido identifica v3 aun si v4 ya existe. E02_06 determina la revisión editable y versión vigentes. Para otra intención con versión perdida responder 409. Comprobar en el cliente la rama correspondiente a la acción.

### Precisión F05 · Dos rechazos 422 quedan sin prueba dirigida

PR22 se ejecuta en B32. Usar una oferta con v1 exacta, reserva y v2 enviada exacta con permiso propio vigente. Activar la barrera, recuperar ZEN, releer versión y aislar la barrera como única causa de rechazo. E02_12 aprobar debe dar 422 sin tocar la versión, reserva ni decisión pendiente. Tras rechazar v2, aprobar otra aproximada sin llegada mantiene Oculta. Sólo una orden de mostrar con los demás controles válidos permite volver a exhibir.

PR11 en R09 utiliza una oferta anterior, oculta, disponible y válida en todo salvo un total por encima de 9.999.999.999.999.999,99 tras redondeo. Con permisos y ZEN vigentes E02_13 mostrar da 422 sin mutación. E04_01 la excluye de lista y mapa. E04_02 da 404 para ficha y QR. Conservar las comprobaciones de envío y aprobación de RN32. No confundir estos dos rechazos con el descarte de AC9.

### Precisión F06 · La restauración no exige repetir toda la consulta

B38 y AC7 definen en R10 dos casos, uno con preparación todavía preparada y otro ya habilitado. Conservar ID, autor, agencia, versión y clave de habilitación cuando exista. B94 repite los casos con la candidata de recuperación en R12. Partir de una copia anterior a la baja, reconciliar primero los hechos posteriores y mantener aislamiento durante la comprobación.

En PR46 recuperar como autor vigente mediante E04_05. Exigir 200 caducada sin texto ni URL en ambos casos. E04_06 copiar con clave nueva devuelve 409 sin material. Para la que había sido habilitada repetir además la clave original con el mismo resultado de denegación. Verificar ausencia de nuevos efectos. Adjuntar las dos constancias a Conciliacion-PR46 junto con el expediente de baja y descarte. Cualquier omisión o diferencia bloquea B94 y B57. Comparar además las tres medidas D08 y renovar evidencia al cambiar de candidata.

### Precisión F07 · Un motivo puede carecer de texto legible

Texto exige de 1 a 500 caracteres y al menos una letra A–Z, Ñ, vocal acentuada, Ü, su minúscula o una cifra 0–9. Los espacios, controles invisibles y signos solos no justifican una acción. Conservar el texto legítimo, incluidas tildes y puntuación. Este criterio lingüístico es una propuesta para el piloto en castellano. Antes de ampliar idiomas revisar el alfabeto de control.

Con identidad y acceso válidos, rechazar un motivo inválido con 400 antes de mutar, consumir la intención o crear actividad de negocio. Validar en E02_12 rechazar y reemplazar_borrador y en E02_13 retirar. Mantener los controles de pertinencia, autoridad y expediente en el dominio. La prueba estructural no acredita estos últimos.

### Precisión F08 · El texto revisado y el habilitado tienen límites distintos

Usar TextoComercial en Preparacion, su alta y Habilitacion. De 1 a 2.000 caracteres, con la misma comprobación de contenido significativo que los motivos. Revisar también operación, estado, precio o consulta, moneda y base cuando corresponda, zona y referencia. El saludo local no integra el material. La URL revisada debe ser exactamente el enlace habilitado. No truncar, agregar texto ni transformar separadores al copiar.

Fijar una única composición determinista por versión de candidata, revisión y canal. Antes de cambiar plantilla o canal, invalidar las preparaciones afectadas. Releer en primario y contrastar con la proyección revisada. Ante cambio de material caducar y devolver 409 sin contenido. Ante datos esenciales inciertos o una proyección interna inválida devolver 503 sin material. El cliente rechaza una salida que no coincida con su revisión. Incluir las correcciones en el reloj hasta habilitar una respuesta correcta.

Tras invalidar, la misma clave del alta no restaura contenido. La clave nueva de copia tampoco revive la anterior. Una clave nueva de alta con versión comercial vigente y oferta elegible puede crear otra preparación con ID distinto. Cancelar sigue sin entregar material.
