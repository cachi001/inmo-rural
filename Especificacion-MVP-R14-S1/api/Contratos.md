# API del ensayo · Perfil de 14 sprints · S1

**R14 · S1 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](../Supuestos.md) · [Reglas](../Reglas.md) · [Backlog](../Backlog.md) · [Casos de RN08](../Publicacion.md)

[Índice](../LEEME.md) · [OpenAPI 3.1](openapi.json) · [Impacto de las 80 operaciones](Matriz-80.csv) · [Matriz por rol](Permisos.csv) · [21 ejemplos de validación](Casos-contrato.json)

Esta edición propone un subconjunto para un entorno aislado. Se mantienen identificadores y rutas de referencia bajo /api/v1. El documento no promete compatibilidad con un consumidor del contrato completo. No reemplazar silenciosamente una API desplegada. Si conviven clientes de perfiles distintos, separar su entorno o acordar una versión compatible antes de publicar.

**Alcance.** 49 operaciones, 84 esquemas alcanzables, 31 operaciones fuera del piloto. E06, E08 y E09 no exponen rutas. E02 omite sugerencias y E07 omite el video. Verificar el bloqueo en interfaz, API, exportaciones y trabajadores. No ofrecer una respuesta de éxito vacía para simular una integración. Una operación fuera del contrato no autoriza acceso por otro medio.

R responsable de agencia · O operador · S soporte asignado · V visitante del catálogo de ensayo · U identidad autenticada · P plataforma. El asterisco indica acción restringida. No hay permiso por herencia de un rol a otro.

## Qué cambia en S1

- En E02 el borrador admite datos incompletos. RN08 informa faltantes por tipo. La API distingue consulta expresa de precio pendiente, contrasta permisos y vigencia y no acepta una revisión incompleta. Ver [matriz de nueve escenarios](../Publicacion.md).
- En E04 la ficha textual autorizada admite una colección de imágenes vacía. Una oferta reservada no es una ficha disponible. La respuesta previa se revalida antes de copiar y no se puede abrir un canal externo.
- En E05 se ensaya el cierre directo documentado sin fabricar una reserva. Sólo R puede cerrar. Para S1 se propone conservar la referencia al respaldo en el acta externa, con oferta y fecha. La API no comprueba un adjunto inexistente. Si Romero exige cargar o bloquear por comprobante digital, revisar D01, D05, B31, contrato y persistencia antes de implementarlo.
- En E07 la revocación deniega nuevas descargas. El permiso de difusión de la ficha y el derecho sobre la imagen son independientes.
- No se incorporan rutas, columnas, roles ni permisos adicionales. E06, E08 y E09 siguen sin API comercial. La versión documental S1 añade notas de dominio a siete operaciones. Los ejemplos de estructura no ejecutan RN08, controles de autorización ni transacciones.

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

## Acciones y permisos

### E01 · Agencias, usuarios y permisos

| ID | Sprint | Método y ruta | Rol | Entrada | HTTP y resultado | Condición |
| --- | --- | --- | --- | --- | --- | --- |
| E01_01 | R04 | GET `/api/v1/me` | U | - | 200 Sesion | El sujeto proviene de Clerk. Devuelve únicamente sus propios vínculos activos. |
| E01_02 | R04 | POST `/api/v1/agencias` | P | AltaAgencia | 201 Agencia | Alta asistida de una agencia de ensayo y su primer responsable verificado en una unidad. Conservar el identificador propuesto para conciliar. |
| E01_03 | R04 | PUT `/api/v1/agencias/{agenciaId}/estado` | P | EstadoAgencia | 200 Agencia | Acción administrativa fuera del panel. La suspensión exige invalidar acceso, enlaces y procesamiento comercial. |
| E01_04 | R04 | GET `/api/v1/agencias/{agenciaId}` | R O S P | - | 200 Agencia | P sólo accede a la configuración de plataforma. No obtiene cartera. |
| E01_05 | R04 | PUT `/api/v1/agencias/{agenciaId}` | R | CambiarAgencia | 200 Agencia | Mantener el slug reservado y registrar el cambio. |
| E01_06 | R04 | GET `/api/v1/agencias/{agenciaId}/invitaciones` | R | - | 200 PaginaInvitacion | Filtrar por agencia y estado. |
| E01_07 | R04 | POST `/api/v1/agencias/{agenciaId}/invitaciones` | R | Invitar | 201 Invitacion | Alta pendiente con prueba de destinatario. El mecanismo de envío queda fuera del contrato de datos. |
| E01_08 | R04 | GET `/api/v1/agencias/{agenciaId}/invitaciones/{invitacionId}` | R | - | 200 Invitacion | Refrescar versión y comprobar vencimiento. |
| E01_09 | R04 | POST `/api/v1/agencias/{agenciaId}/invitaciones/{invitacionId}/cancelacion` | R | Motivo | 200 Invitacion | Exigir pendiente y sin vencer. Impedir uso posterior. |
| E01_10 | R04 | POST `/api/v1/aceptaciones/{invitacionId}` | U | Aceptar | 201 Miembro | Resolver agencia y correo verificado por comprobante de un uso. Sólo genera membresía pendiente. |
| E01_11 | R04 | GET `/api/v1/agencias/{agenciaId}/miembros` | R O | - | 200 PaginaMiembro | Para asignación sólo se devuelven miembros locales y sus identificadores. |
| E01_12 | R04 | GET `/api/v1/agencias/{agenciaId}/miembros/{miembroId}` | R | - | 200 Miembro | Limitar lectura a la agencia sobre la que se administra. |
| E01_13 | R04 | POST `/api/v1/agencias/{agenciaId}/miembros/{miembroId}/cambios` | R | CambiarMiembro | 200 Miembro | Requiere perfil sólo con acción perfil. No dejar la agencia sin responsable. Revocación final. |

### E02 · Inventario y publicación

| ID | Sprint | Método y ruta | Rol | Entrada | HTTP y resultado | Condición |
| --- | --- | --- | --- | --- | --- | --- |
| E02_01 | R04 | GET `/api/v1/agencias/{agenciaId}/inmuebles` | R O S | - | 200 PaginaBien | Filtrar por tipo o código, incluidos los que carecen de oferta. |
| E02_02 | R04 | POST `/api/v1/agencias/{agenciaId}/inmuebles` | R O S | AltaBien | 201 Bien | Validar código y relación de lote en esa agencia. Comprobar conflictos antes de crear. |
| E02_03 | R04 | GET `/api/v1/agencias/{agenciaId}/inmuebles/{inmuebleId}` | R O S | - | 200 Bien | Nunca incluir ventas privadas en los datos del inmueble. |
| E02_04 | R04 | POST `/api/v1/agencias/{agenciaId}/ofertas` | R O S | CrearOferta | 201 Oferta | Iniciar disponible y en borrador. Exigir referencia no reservada. Para activos con negocio cerrado usar reoferta. |
| E02_05 | R04 | GET `/api/v1/agencias/{agenciaId}/ofertas` | R O S | - | 200 PaginaOferta | Filtros por referencia, inmueble, visibilidad y disponibilidad. Borradores restringidos al panel. |
| E02_06 | R04 | GET `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}` | R O S | - | 200 Oferta | Devuelve los identificadores de la revisión de trabajo y última aprobada cuando existen. |
| E02_08 | R05 | PUT `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/borrador` | R O S | Edicion | 200 Revision | Guardado manual sin texto_origen. Mantener versión, pendientes explícitos y ubicación separada. No editar una revisión enviada hasta resolverla. |
| E02_09 | R05 | GET `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}` | R O S | - | 200 Revision | Sólo revisión propia de esa oferta y agencia. El contenido de la edición nunca devuelve texto_origen. |
| E02_10 | R08 | PUT `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/difusion` | R | PermisoDifusion | 200 Revision | Sólo en borrador. Se invalida al cambiar contenido, fotos o lugar. Sin permiso conservar fuera de publicación. |
| E02_11 | R08 | GET `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/previa` | R O S | - | 200 VistaPrevia | Devolver los faltantes por tipo en la previa. Admitir modalidad textual autorizada. No incluir ficha si falta un requisito ni revelar acceso privado. |
| E02_12 | R08 | POST `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revision` | R O* S* | DecidirRevision | 200 Oferta | R, O y S asignado envían a revisión. Sólo R aprueba o rechaza. Rechazo motivado. Mantener ocultación al aprobar. Revalidar RN08 al enviar o aprobar, sin avisos. |
| E02_13 | R08 | POST `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/visibilidad` | R | CambioVisibilidad | 200 Oferta | Retirar termina la difusión definitivamente. Una reserva activa debe resolverse antes de retirar. Ocultar se admite de inmediato. |
| E02_14 | R08 | GET `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/publicaciones` | R O S | - | 200 PaginaEventoEditorial | Orden descendente por versión resultante. Nunca exponer el dossier privado en el catálogo. |

Fuera del perfil de ensayo · E02_07.

### E03 · Ubicación y lotes

| ID | Sprint | Método y ruta | Rol | Entrada | HTTP y resultado | Condición |
| --- | --- | --- | --- | --- | --- | --- |
| E03_01 | R05 | GET `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/ubicacion` | R O S | - | 200 Ubicacion | La lectura queda acotada a revisores y editores asignados. |
| E03_02 | R05 | PUT `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/lugar` | R O* S* | Lugar | 200 Ubicacion | R confirma el acceso y permite llegada. O y S sólo proponen puntos sin confirmar. Un cambio de coordenadas invalida confirmación anterior. |
| E03_03 | R05 | PUT `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/parcela` | R O* S* | Parcela | 200 Ubicacion | Sólo R confirma. Guardar un contorno nunca mueve el acceso. Requiere lugar previo en borrador. |

### E04 · Catálogo y respuesta comercial

| ID | Sprint | Método y ruta | Rol | Entrada | HTTP y resultado | Condición |
| --- | --- | --- | --- | --- | --- | --- |
| E04_01 | R09 | GET `/api/v1/publico/{slug}/ofertas` | V | - | 200 PaginaFicha | Sólo elegibles de una agencia activa. Misma semántica para topes y superficie. Sin geometría autorizada queda fuera de una ventana espacial. |
| E04_02 | R09 | GET `/api/v1/publico/{slug}/ofertas/{referencia}` | V | - | 200 VistaPublica | Sólo ficha elegible con canal de ensayo o antecedente mínimo de reserva o cierre. Admitir texto autorizado sin fotos. Oculta o borrador 404, retirada 410 neutro. |
| E04_03 | R09 | GET `/api/v1/publico/{slug}/ofertas/{referencia}/imagenes/{archivoId}` | V | - | 200 JPEG / PNG | Revalidar publicación, disponibilidad, revisión y permiso del archivo. Desactivar caché compartida y no redirigir al original. |
| E04_04 | R10 | POST `/api/v1/agencias/{agenciaId}/preparaciones` | R O | Preparar | 201 Preparacion | Preparación propia basada en oferta y versión vigente. Rechazar pedido_id y datos del destinatario. No asociar contactos. |
| E04_05 | R10 | GET `/api/v1/agencias/{agenciaId}/preparaciones/{preparacionId}` | R O | - | 200 Preparacion | Sólo el autor autorizado. Revalidar agencia, versión, permiso y estado. Si caducó, omitir texto y URL. |
| E04_06 | R10 | POST `/api/v1/agencias/{agenciaId}/preparaciones/{preparacionId}/salida` | R O | Salida | 200 Habilitacion | Sólo copiar o cancelar. Antes de copiar releer vigencia, versión y derechos en el primario. Prohibir destinatario y apertura de canal. Cancelar omite texto y enlace. |

### E05 · Disponibilidad y operaciones

| ID | Sprint | Método y ruta | Rol | Entrada | HTTP y resultado | Condición |
| --- | --- | --- | --- | --- | --- | --- |
| E05_01 | R08 | GET `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/operaciones` | R O | - | 200 Historial | La respuesta omite importes y sólo resume la integridad de la venta. |
| E05_02 | R08 | POST `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reservas` | R O | Reservar | 200 Reserva | R u O confirman una reserva activa por oferta publicada. El bloqueo es transaccional y no vence solo. No cobrar señas. |
| E05_03 | R08 | POST `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reservas/{reservaId}/liberacion` | R | Motivo | 200 Reserva | Verificar identidad y estado de la reserva. Conservar visibilidad previa, incluso oculta. |
| E05_04 | R08 | POST `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/cierres` | R | Cerrar | 200 Cierre | Sólo R, tipo compatible y fecha efectiva no futura. Consumir reserva si existe. Admitir en ensayo el cierre directo respaldado. El monto privado es opcional sólo en venta. |
| E05_05 | R08 | GET `/api/v1/agencias/{agenciaId}/cierres/{cierreId}` | R O | - | 200 Cierre | Exponer el indicador de monto faltante. No mezclarlo con un precio público. |
| E05_06 | R08 | GET `/api/v1/agencias/{agenciaId}/cierres/{cierreId}/importes` | R | - | 200 DetallePrivado | Sólo para venta. Ordenar por número de corrección. Lista vacía indica monto pendiente. |
| E05_07 | R08 | POST `/api/v1/agencias/{agenciaId}/cierres/{cierreId}/importes` | R | ImportePrivado | 200 DetallePrivado | Agregar una versión con motivo. Confirmar visualmente el importe argentino convertido al formato del contrato. |
| E05_08 | R08 | POST `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reofertas` | R | Reoferta | 200 Oferta | Desde una cerrada o retirada conservar inmueble y crear otra referencia, borrador y precio pendiente. No arrastrar reservas. |

### E06 · Interesados y seguimiento


Fuera del perfil de ensayo · E06_01, E06_02, E06_03, E06_04, E06_05, E06_06, E06_07, E06_08, E06_09, E06_10, E06_11, E06_12.

### E07 · Contenido y archivos

| ID | Sprint | Método y ruta | Rol | Entrada | HTTP y resultado | Condición |
| --- | --- | --- | --- | --- | --- | --- |
| E07_01 | R07 | POST `/api/v1/agencias/{agenciaId}/archivos` | R O S | bin | 201 Archivo | Validar bytes, tipo y tamaño. Registrar la carga privada y preparar la copia depurada en segundo plano. Mantenerla privada hasta autorización. Imágenes JPEG o PNG. |
| E07_02 | R07 | GET `/api/v1/agencias/{agenciaId}/archivos` | R O S | - | 200 PaginaArchivo | Consultar disponibles y pendientes de procesamiento. |
| E07_03 | R07 | GET `/api/v1/agencias/{agenciaId}/archivos/{archivoId}` | R O S | - | 200 Archivo | No exponer las claves de almacenamiento. |
| E07_04 | R07 | GET `/api/v1/agencias/{agenciaId}/archivos/{archivoId}/contenido` | R O S | - | 200 JPEG / PNG | Sólo contenido privado de fotografía JPEG o PNG dentro de la agencia. Sin contenido revocado ni video. |
| E07_05 | R07 | POST `/api/v1/agencias/{agenciaId}/archivos/{archivoId}/permiso` | R | PermisoArchivo | 200 Archivo | R autoriza o revoca la copia. Revocar impide descargas y obliga a revisar la ficha. Mantener sólo texto autorizado y elegible. Otra autorización exige nuevo archivo. |

Fuera del perfil de ensayo · E07_06, E07_07, E07_08.

### E08 · Panel de control


Fuera del perfil de ensayo · E08_01, E08_02, E08_03, E08_04.

### E09 · Operación asistida y portales


Fuera del perfil de ensayo · E09_01, E09_02, E09_03, E09_04, E09_05, E09_06, E09_07, E09_08, E09_09, E09_10, E09_11.

### ET · Servicios transversales

| ID | Sprint | Método y ruta | Rol | Entrada | HTTP y resultado | Condición |
| --- | --- | --- | --- | --- | --- | --- |
| ET_01 | R03 | GET `/api/v1/agencias/{agenciaId}/comandos/{clave}` | R O S P | - | 200 Resultado | Sólo autor autenticado y autorizado para el recurso original. Ausencia no prueba que falló la operación. Reintentar con la misma clave. |
