# Contratos de la API modular

[Índice](../LEEME.md) · [Contratos](../api/openapi.json) · [Diccionario de datos](../datos/Modelo.md) · [Matriz de permisos](../api/Permisos-y-operaciones.csv)

[Especificación OpenAPI 3.1.0](openapi.json) · [Acceso por acción](Permisos-y-operaciones.csv)

**R** Responsable de agencia · **O** Operador comercial · **S** Soporte de Coevo asignado · **V** Visitante · **U** Usuario autenticado · **P** Administrador de plataforma

## R3 · Capacidad y continuidad

Propuesta 1.2.0. Se conservan las 80 operaciones y los 122 esquemas. x-operacion-r3 es una extensión documental. Los controles de vida, disponibilidad y métricas son internos y no crean rutas en la API de negocio. El acceso al proxy sigue separado de la base.

Usar 429 LIMITE al exceder la cuota y Retry-After en segundos si corresponde. Usar 503 SIN_CONFIRMACION cuando una dependencia indispensable no está disponible. Conciliar cualquier escritura incierta con ET_01 antes de reintentar. El fallo de una caché prescindible activa el recorrido SQL limitado. El fallo del escritor impide servir inventario desde una clave previa.

| ID | Condición operativa |
| --- | --- |
| E01_01 | Establecer ámbito por transacción al reutilizar conexiones y comprobar que no se conserva la agencia anterior. |
| E01_13 | Revocación efectiva al siguiente control local sin consultar una caché de permisos. |
| E02_12 | Confirmar revisión y trabajo asociado de manera atómica. No crear trabajo tras una aprobación fallida. |
| E02_13 | Preservar capacidad para ocultar o retirar aun si fallan ZEN o Redis. Mantener las restricciones de dominio. |
| E03_01 | La geometría privada no se incorpora al índice de búsqueda pública ni a la caché. |
| E04_01 | Ejecutar filtros, bbox, orden estable y cursor en SQL. Paginar a 25 por defecto y 100 como máximo. No omitir campos obligatorios de PaginaFicha. Usar PostGIS directo en el piloto. |
| E04_02 | Consultar por agencia y referencia. Evitar agregar el catálogo. Releer estado vigente aun cuando se haya visto un resultado en el mapa. |
| E04_03 | No servir copias revocables por un CDN público. Comprobar permiso y estado en origen. |
| E04_06 | Releer en el escritor antes de habilitar la salida. Si falla la comprobación, no entregar texto para compartir. |
| E05_02 | La disponibilidad depende del escritor y la versión, sin bloqueos de Redis. Respetar capacidad reservada. |
| E05_04 | Conciliar un resultado incierto antes de repetir. No volver a cerrar una operación confirmada. |
| E06_04 | La baja no consume el cupo de tareas costosas ni depende de Redis. Anular pendientes antes de reanudar. |
| E06_09 | Mantener los filtros y RN31 sobre hechos actuales. No persistir avisos desde un GET. |
| E06_12 | Revalidar antes de marcar. El intento del trabajador no reemplaza la versión comercial ni la marca manual. |
| E07_01 | 201 identifica un objeto privado recibido. Puede quedar pendiente de copia. Consultar E07_03 para comprobar el resultado. |
| E07_03 | Una copia fallida o pendiente no aporta fotoApta. Verificar la autorización de la revisión antes del uso. |
| E07_05 | La revocación prevalece aunque el trabajador termine más tarde. |
| E08_01 | Separar hechos comerciales de indicadores de infraestructura. Sólo evaluar agregados cerrados para caché si se aprueba D16. |
| E09_07 | 201 acredita recepción de un lote. La conciliación puede continuar en segundo plano. Revisar en E09_08 y resolver diferencias en E09_09. Sólo la confirmación autorizada en E09_10 aplica el lote. Recibirlo no autoriza crear contactos. |
| E09_08 | Mostrar conteos confirmados y estado del lote. No aplicar automáticamente. |
| E09_10 | Exigir revisión concluida, confirmación humana, clave de origen y versión vigente. |
| ET_01 | La conciliación consulta el registro durable del comando propio y conserva el resultado confirmado sin reevaluar políticas. |

La respuesta 201 confirma recepción, no culminación de un proceso diferido. Mantener Archivo y Lote con sus estados existentes. La API conserva todos los campos requeridos de Ficha. Una proyección nueva de tarjeta exige revisión de compatibilidad antes de cambiar el contrato.

## ZEN · Decisiones internas

[Especificación de políticas y errores](../../ZEN/Politicas.md). Los siete contratos documentados aquí mantienen sus permisos. Cinco usan ZEN en determinadas acciones. Dos leen estado ya persistido. La tarea que genera pendientes corre en el trabajador, nunca dentro de un GET. Conservar los códigos de la API y las estructuras de respuesta. La extensión x-politicas es descriptiva.

| Operación | Modelo | Cuándo | Contrato adicional |
| --- | --- | --- | --- |
| E02_11 | RN08 | previa | Devolver los faltantes de RN08 junto con los mínimos generales. No adjuntar ficha si hay faltantes. |
| E02_12 | RN08 | enviar, aprobar | Reevaluar RN08 al enviar y aprobar. Devolver 422 si falta evidencia. Rechazar prescinde de ZEN. |
| E02_13 | RN08 | mostrar | Reevaluar RN08 al mostrar. Ocultar y retirar siguen las reglas de dominio sin consultar ZEN. |
| E06_09 | RN31 | coincidencias | Clasificar hechos calculados por el servidor. Excluir incompatibles. Mapear coincide o revisar y motivos sin crear avisos. |
| E06_10 | — | lista | Leer avisos persistidos y su vigencia sin recalcular políticas ni insertar pendientes. |
| E06_11 | — | detalle | Leer la opción con vigencia comprobada. El detalle por sí solo no habilita marcar. |
| E06_12 | RN31 RN33 | marcar | Al marcar revalidar ambas políticas y la clave comercial. Descartar prescinde de ZEN. |

Una entrada de negocio válida que incumple mínimos da 422 REGLA en escritura. Un conflicto de versión da 409. Un fallo de contrato interno, modelo o tiempo en una acción que requiere ZEN da 503 SIN_CONFIRMACION. Una lectura afectada no devuelve resultados parciales como si fueran completos. Verificar el comando antes de repetir una escritura incierta.

## Contrato común

**Superficie.** Todas las rutas se resuelven bajo /api/v1. Los caminos relativos de las tablas se completan con /agencias/{agenciaId}/ y los que comienzan con barra sólo con el prefijo de API. El archivo OpenAPI contiene las rutas completas relativas al servidor. Las rutas web históricas se conservan por agencia y referencia.

**Lecturas y listas.** JSON con campos explícitos. Las propiedades opcionales se omiten. Las respuestas personales y las fichas susceptibles de retiro usan Cache-Control no-store. Página de 25 elementos por defecto, de 1 a 100. El cursor opaco conserva filtros, agencia y último orden. Un cursor ajeno o incongruente da 400. siguiente se omite al terminar.

**Escritura.** POST crea o ejecuta la acción indicada. PUT reemplaza los campos definidos en su contrato. No enviar agencia, versiones internas ni autor en el cuerpo salvo los identificadores de negocio previstos. Usar UUID en Idempotency-Key para toda modificación. La consulta de sugerencias no persiste nada.

**Concurrencia.** Enviar X-Version-Esperada con la versión indicada en cada operación. La edición de una revisión, su ubicación, permiso, publicación, reserva y cierre inicial comparten oferta.version. El número editorial no sustituye ese control. Cambiar el importe privado usa cierre.version. Tras guardar, releer el agregado si el resultado no expone su versión nueva.

**Versiones comerciales.** Incrementar oferta.version en cada cambio del agregado. Incrementar version_comercial al publicar por primera vez, ante un cambio económico confirmado o reingreso real. Una corrección de ortografía no genera nuevos avisos. Si sólo cambió el borrador, pedir recargar por precaución sin sustituir el enlace público.

**Idempotencia y resultado incierto.** Distinguir ámbito, persona, clave, operación, recurso, versión solicitada y contenido canónico. Tras verificar autorización, repetir la misma clave con idéntica intención retorna el resultado previo antes de comparar la versión. Mismo identificador con otra intención produce 409. Consultar ET_01 por clave o repetir con la misma clave. Un 404 no certifica que no hubo escritura.

**Acciones especiales.** Al aceptar invitación resolver agencia desde comprobante verificado y conciliar reintentando la misma solicitud si aún no hay membresía activa. En alta de agencia, el identificador solicitado permite reconciliar el resultado por P. El rechazo anterior a crear una agencia no crea un comando huérfano.

**Falla segura.** Ante una caída de lectura, devolver 503 y no simular éxito. Ante una escritura incierta mostrar pendiente, bloquear otro intento local del mismo negocio y comprobar resultado. En un retiro pendiente de confirmación, inhibir difusión cuando el servicio detecte la intención. Una caída de red antes de que la petición llegue impide garantizar una baja remota.

**Errores y compatibilidad.** Usar application/problem+json, estado HTTP, código de dominio y trace_id. Reservar 404 para evitar revelar recursos ajenos. Nunca incluir datos privados en los errores. Los cambios incompatibles requieren nueva versión y pruebas de convivencia. El ensayo opcional A15 debe poder deshabilitarse sin afectar las rutas obligatorias.

## Identidad y ámbito

**Identidad y permisos.** El proxy deriva /api/v1 a la API modular. La web usa una sesión Clerk por Authorization Bearer. La API verifica firma y emisor de la instancia, vigencia, origen autorizado y audiencia cuando esté configurada. El usuario se resuelve por emisor y sujeto. El ID de ruta selecciona contexto y jamás concede permisos. Sin sesión verificable, denegar el panel.

**Ámbito local.** Exigir agencia activa y membresía activa con permiso por acción. R, O y S sólo en esa agencia. P se limita a plataforma y no lee datos comerciales por defecto. U actúa únicamente sobre su propia identidad o invitación. V usa las tres rutas públicas. Sin permiso aplicar denegación por defecto.

**Aislamiento de datos.** Clave compuesta por agencia e identificador en tablas locales. Validar cada relación y contexto de transacción. Proponer seguridad por filas como segunda protección con un rol ordinario sin privilegios para eludirla. Probar cambio de agencia reutilizando conexiones. También separar caché, exportaciones, tareas e imágenes.

**Datos restringidos.** La lectura de montos de cierre requiere R y el contrato privado específico. Soporte S puede preparar revisiones, geografía y material sólo con asignación y autorización de la agencia. Nunca recibe listados de contactos ni cierres privados. Los informes sólo muestran indicadores de integridad.

**Sesiones y fallos.** Si el proveedor no permite verificar el acceso, no ampliar la sesión. Una revocación remota puede tardar en conocerse. La revocación local debe ser efectiva en el siguiente control. P puede suspender y reactivar una agencia sin entrar a su cartera.

**Trazabilidad.** Registrar actor, ámbito, fecha, tipo de acción y referencia. Evitar persistir tokens, textos de respuesta, teléfonos, coordenadas e importes en registros técnicos. Las políticas, las implementaciones de seguridad y la retención definitiva requieren revisión antes de construirlas.

## Secuencia de publicación

[Abrir diagrama vectorial](../diagramas/Secuencia.svg) · [Fuente editable](../diagramas/Secuencia.mmd)


```mermaid
sequenceDiagram
    actor R as Responsable
    participant A as API modular
    participant D as PostgreSQL
    participant Z as ZEN local
    R->>A: Aprobar con clave y versión
    A->>D: Verificar permiso, idempotencia y revisión
    alt Resultado definitivo existente
        A-->>R: Resultado autorizado ya confirmado
    else Comando nuevo y habilitado
        A->>Z: RN08 con hechos mínimos
        alt Falta un requisito
            A-->>R: 422 con faltantes
        else Motor no disponible
            A-->>R: 503 sin publicar
        else Conforme
            A->>D: Revalidar, confirmar versión, evento y trabajo
            D-->>A: Conflicto o confirmación atómica
            A-->>R: 409 o 200
        end
    end
```


## Errores

| HTTP | Código | Respuesta esperada |
| --- | --- | --- |
| 400 | FORMATO | Formato, cabecera o parámetro ausente o inválido. |
| 401 | SESION | Sesión ausente o inválida. |
| 403 | PERMISO | Membresía o atribución insuficiente. |
| 404 | NO_VISIBLE | El recurso no existe, no pertenece al ámbito o se oculta. |
| 409 | CONFLICTO | Versión obsoleta, transición no permitida o clave con otro contenido. |
| 410 | RETIRADA | El enlace ya no corresponde a una oferta accesible. |
| 413 | TAMANO | Carga superior al límite. |
| 415 | MEDIO | Formato de archivo no admitido. |
| 422 | REGLA | Contenido válido con reglas incumplidas. |
| 429 | LIMITE | Demasiadas solicitudes. |
| 503 | SIN_CONFIRMACION | Dependencia indisponible o resultado incierto. Conciliar la clave antes de repetir. |

### Ejemplo de un conflicto de reserva

```json
{
  "type": "https://example.invalid/problemas/conflicto",
  "title": "Versión obsoleta, transición no permitida o clave con otro contenido.",
  "status": 409,
  "code": "CONFLICTO",
  "detail": "La oferta cambió. Volvé a leer su estado antes de reservar.",
  "trace_id": "00000000-0000-4000-8000-000000000019",
  "version_actual": 8
}
```

### Solicitud de ejemplo

Valores ficticios. Sustituir los marcadores en una futura implementación autorizada.

```http
POST /api/v1/agencias/00000000-0000-4000-8000-000000000001/ofertas/00000000-0000-4000-8000-000000000002/reservas HTTP/1.1
Host: example.invalid
Authorization: Bearer <sesion>
Content-Type: application/json
Idempotency-Key: 00000000-0000-4000-8000-000000000019
X-Version-Esperada: 7

{"confirmado":true}
```

Repetir con la misma clave, intención y versión devuelve el resultado original autorizado. Si una segunda persona reservó antes, la solicitud obtiene 409. Releer la oferta y nunca sustituir la versión a ciegas.

## E01 | Agencias, usuarios y permisos

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| E01_01 | GET `/me` | U | - | 200 Sesion | — |
| E01_02 | POST `/agencias` | P | AltaAgencia | 201 Agencia | — |
| E01_03 | PUT `/agencias/{agenciaId}/estado` | P | EstadoAgencia | 200 Agencia | agencia |
| E01_04 | GET `/agencias/{agenciaId}` | ROSP | - | 200 Agencia | — |
| E01_05 | PUT `/agencias/{agenciaId}` | R | CambiarAgencia | 200 Agencia | agencia |
| E01_06 | GET `invitaciones` | R | - | 200 PaginaInvitacion | — |
| E01_07 | POST `invitaciones` | R | Invitar | 201 Invitacion | — |
| E01_08 | GET `invitaciones/{invitacionId}` | R | - | 200 Invitacion | — |
| E01_09 | POST `invitaciones/{invitacionId}/cancelacion` | R | Motivo | 200 Invitacion | invitacion |
| E01_10 | POST `/aceptaciones/{invitacionId}` | U | Aceptar | 201 Miembro | — |
| E01_11 | GET `miembros` | RO | - | 200 PaginaMiembro | — |
| E01_12 | GET `miembros/{miembroId}` | R | - | 200 Miembro | — |
| E01_13 | POST `miembros/{miembroId}/cambios` | R | CambiarMiembro | 200 Miembro | membresia |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| E01_01 | Consultar mi perfil y las agencias activas | — | El sujeto proviene de Clerk. Devuelve únicamente sus propios vínculos activos. |
| E01_02 | Alta asistida de inmobiliaria | — | Registrar agencia y primer responsable verificado en una unidad. El ID se propone para conciliar un alta con resultado incierto. |
| E01_03 | Suspender o reactivar la agencia | — | Acción administrativa fuera del panel. La suspensión exige invalidar acceso, enlaces y procesamiento comercial. |
| E01_04 | Consultar configuración de marca | — | P sólo accede a la configuración de plataforma. No obtiene cartera. |
| E01_05 | Editar identidad de la agencia | — | Mantener el slug reservado y registrar el cambio. |
| E01_06 | Revisar invitaciones | cursor, limite, estado | Filtrar por agencia y estado. |
| E01_07 | Invitar a una persona | — | Alta pendiente con prueba de destinatario. El mecanismo de envío queda fuera del contrato de datos. |
| E01_08 | Consultar invitación | — | Refrescar versión y comprobar vencimiento. |
| E01_09 | Cancelar una invitación | — | Exigir pendiente y sin vencer. Impedir uso posterior. |
| E01_10 | Aceptar una invitación propia | — | Resolver agencia y correo verificado por comprobante de un uso. Sólo genera membresía pendiente. |
| E01_11 | Listar integrantes de la agencia | cursor, limite | Para asignación sólo se devuelven miembros locales y sus identificadores. |
| E01_12 | Revisar un vínculo | — | Limitar lectura a la agencia sobre la que se administra. |
| E01_13 | Cambiar perfil o vigencia | — | Requiere perfil sólo con acción perfil. No dejar la agencia sin responsable. Revocación final. |

### E01_07 | Invitar a una persona

Ejemplo sintético independiente. POST `/api/v1/agencias/{agenciaId}/invitaciones`.

Entrada

```json
{
  "destino": "prueba@example.invalid",
  "perfil": "operador",
  "vence_en": "2027-01-01T12:00:00Z"
}
```

Respuesta 201

```json
{
  "id": "00000000-0000-4000-8000-000000000005",
  "estado": "pendiente",
  "version": 1,
  "destino": "prueba@example.invalid",
  "perfil": "operador",
  "vence_en": "2027-01-01T12:00:00Z"
}
```

## E02 | Inventario y publicación

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| E02_01 | GET `inmuebles` | ROS | - | 200 PaginaBien | — |
| E02_02 | POST `inmuebles` | ROS | AltaBien | 201 Bien | — |
| E02_03 | GET `inmuebles/{inmuebleId}` | ROS | - | 200 Bien | — |
| E02_04 | POST `ofertas` | ROS | CrearOferta | 201 Oferta | — |
| E02_05 | GET `ofertas` | ROS | - | 200 PaginaOferta | — |
| E02_06 | GET `ofertas/{ofertaId}` | ROS | - | 200 Oferta | — |
| E02_07 | POST `sugerencias` | ROS | Sugerir | 200 Sugerencias | — |
| E02_08 | PUT `ofertas/{ofertaId}/borrador` | ROS | Edicion | 200 Revision | oferta |
| E02_09 | GET `ofertas/{ofertaId}/revisiones/{revisionId}` | ROS | - | 200 Revision | — |
| E02_10 | PUT `ofertas/{ofertaId}/revisiones/{revisionId}/difusion` | R | PermisoDifusion | 200 Revision | oferta |
| E02_11 | GET `ofertas/{ofertaId}/revisiones/{revisionId}/previa` | ROS | - | 200 VistaPrevia | — |
| E02_12 | POST `ofertas/{ofertaId}/revision` | ROS | DecidirRevision | 200 Oferta | oferta |
| E02_13 | POST `ofertas/{ofertaId}/visibilidad` | R | CambioVisibilidad | 200 Oferta | oferta |
| E02_14 | GET `ofertas/{ofertaId}/publicaciones` | ROS | - | 200 PaginaEventoEditorial | — |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| E02_01 | Consultar inmuebles | cursor, limite, tipo, codigo | Filtrar por tipo o código, incluidos los que carecen de oferta. |
| E02_02 | Cargar un activo físico | — | Validar código y relación de lote en esa agencia. Comprobar conflictos antes de crear. |
| E02_03 | Leer datos del activo | — | Nunca incluir ventas privadas en los datos del inmueble. |
| E02_04 | Abrir primera oferta | — | Iniciar disponible y en borrador. Exigir referencia no reservada. Para activos con negocio cerrado usar reoferta. |
| E02_05 | Buscar ofertas internas | cursor, limite, referencia, inmueble_id, visibilidad, disponibilidad | Filtros por referencia, inmueble, visibilidad y disponibilidad. Borradores restringidos al panel. |
| E02_06 | Leer oferta y versión | — | Devuelve los identificadores de la revisión de trabajo y última aprobada cuando existen. |
| E02_07 | Extraer datos tentativos | — | Consulta sin persistir ni inferir datos confirmados. Mantener edición manual si falla. |
| E02_08 | Guardar una revisión editable | — | Reemplaza los campos editoriales de trabajo, conserva ubicación por separado. Tras enviar se requiere rechazo o aprobación antes de editar. |
| E02_09 | Consultar una versión | — | Verificar que pertenece a esa oferta. Datos privados sólo en el panel. |
| E02_10 | Confirmar vigencia y permiso | — | Sólo en borrador. Se invalida al cambiar contenido, fotos o lugar. Sin permiso conservar fuera de publicación. |
| E02_11 | Revisar contenido y faltantes | — | Simular ficha disponible sólo cuando sea completa. Nunca emitir enlace de acceso privado. Devolver los faltantes de RN08 junto con los mínimos generales. No adjuntar ficha si hay faltantes. |
| E02_12 | Enviar o resolver una revisión | — | R, O y S envían. Sólo R aprueba o rechaza. Rechazar exige motivo. Aprobar publica en una operación y mantiene oculta una oferta previamente oculta. Reevaluar RN08 al enviar y aprobar. Devolver 422 si falta evidencia. Rechazar prescinde de ZEN. |
| E02_13 | Ocultar, mostrar o retirar | — | Retirar termina la difusión definitivamente. Una reserva activa debe resolverse antes de retirar. Ocultar se admite de inmediato. Reevaluar RN08 al mostrar. Ocultar y retirar siguen las reglas de dominio sin consultar ZEN. |
| E02_14 | Ver decisiones editoriales | cursor, limite | Orden descendente por versión resultante. Nunca exponer el dossier privado en el catálogo. |

### E02_08 | Guardar una revisión editable

Ejemplo sintético independiente. PUT `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/borrador`.

Entrada

```json
{
  "titulo": "Campo de 50 ha",
  "zona": "Zona de prueba",
  "ofrecida_m2": "500000.0000",
  "precio": {
    "modo": "informado",
    "importe": "2000.00",
    "moneda": "USD",
    "base": "ha"
  },
  "pendientes": []
}
```

Respuesta 200

```json
{
  "id": "00000000-0000-4000-8000-000000000004",
  "oferta_id": "00000000-0000-4000-8000-000000000002",
  "numero": 1,
  "version_oferta": 3,
  "estado": "borrador",
  "contenido": {
    "titulo": "Campo de 50 ha",
    "zona": "Zona de prueba",
    "ofrecida_m2": "500000.0000",
    "precio": {
      "modo": "informado",
      "importe": "2000.00",
      "moneda": "USD",
      "base": "ha"
    },
    "pendientes": []
  }
}
```

### E02_12 | Enviar o resolver una revisión

Ejemplo sintético independiente. POST `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revision`.

Entrada

```json
{
  "revision_id": "00000000-0000-4000-8000-000000000004",
  "accion": "aprobar"
}
```

Respuesta 200

```json
{
  "id": "00000000-0000-4000-8000-000000000002",
  "version": 7,
  "inmueble_id": "00000000-0000-4000-8000-000000000003",
  "referencia": "campo-50",
  "operacion": "venta",
  "visibilidad": "publicada",
  "disponibilidad": "disponible",
  "revision_publica_id": "00000000-0000-4000-8000-000000000004",
  "version_comercial": 1
}
```

## E05 | Disponibilidad y operaciones

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| E05_01 | GET `ofertas/{ofertaId}/operaciones` | RO | - | 200 Historial | — |
| E05_02 | POST `ofertas/{ofertaId}/reservas` | RO | Reservar | 200 Reserva | oferta |
| E05_03 | POST `ofertas/{ofertaId}/reservas/{reservaId}/liberacion` | R | Motivo | 200 Reserva | oferta |
| E05_04 | POST `ofertas/{ofertaId}/cierres` | R | Cerrar | 200 Cierre | oferta |
| E05_05 | GET `cierres/{cierreId}` | RO | - | 200 Cierre | — |
| E05_06 | GET `cierres/{cierreId}/importes` | R | - | 200 DetallePrivado | — |
| E05_07 | POST `cierres/{cierreId}/importes` | R | ImportePrivado | 200 DetallePrivado | cierre |
| E05_08 | POST `ofertas/{ofertaId}/reofertas` | R | Reoferta | 200 Oferta | oferta |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| E05_01 | Consultar reservas y cierre | — | La respuesta omite importes y sólo resume la integridad de la venta. |
| E05_02 | Reservar una oferta disponible | — | Bloqueo transaccional de la oferta publicada. Sólo una reserva activa por negocio. |
| E05_03 | Liberar una reserva | — | Verificar identidad y estado de la reserva. Conservar visibilidad previa, incluso oculta. |
| E05_04 | Cerrar la operación | — | Tipo compatible, fecha efectiva no futura y reserva consumida si existe. El importe de venta es opcional. |
| E05_05 | Consultar el hecho histórico | — | Exponer el indicador de monto faltante. No mezclarlo con un precio público. |
| E05_06 | Leer importes privados | — | Sólo para venta. Ordenar por número de corrección. Lista vacía indica monto pendiente. |
| E05_07 | Completar o corregir una venta | — | Agregar una versión con motivo. Confirmar visualmente el importe argentino convertido al formato del contrato. |
| E05_08 | Abrir otro negocio | — | Desde una cerrada o retirada conservar inmueble y crear otra referencia, borrador y precio pendiente. No arrastrar reservas. |

### E05_02 | Reservar una oferta disponible

Ejemplo sintético independiente. POST `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/reservas`.

Entrada

```json
{
  "confirmado": true
}
```

Respuesta 200

```json
{
  "id": "00000000-0000-4000-8000-000000000009",
  "oferta_id": "00000000-0000-4000-8000-000000000002",
  "estado": "activa",
  "responsable_id": "00000000-0000-4000-8000-000000000006",
  "creado_en": "2026-12-25T13:00:00Z",
  "version_oferta": 8
}
```

### E05_04 | Cerrar la operación

Ejemplo sintético independiente. POST `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/cierres`.

Entrada

```json
{
  "tipo": "venta",
  "fecha": "2026-12-25T13:00:00Z",
  "importe_usd": "12500.00"
}
```

Respuesta 200

```json
{
  "id": "00000000-0000-4000-8000-000000000010",
  "oferta_id": "00000000-0000-4000-8000-000000000021",
  "tipo": "venta",
  "fecha": "2026-12-25T13:00:00Z",
  "actor_id": "00000000-0000-4000-8000-000000000006",
  "importe_pendiente": false,
  "version": 1,
  "version_oferta": 9
}
```

## E03 | Ubicación y lotes

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| E03_01 | GET `ofertas/{ofertaId}/revisiones/{revisionId}/ubicacion` | ROS | - | 200 Ubicacion | — |
| E03_02 | PUT `ofertas/{ofertaId}/revisiones/{revisionId}/lugar` | ROS | Lugar | 200 Ubicacion | oferta |
| E03_03 | PUT `ofertas/{ofertaId}/revisiones/{revisionId}/parcela` | ROS | Parcela | 200 Ubicacion | oferta |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| E03_01 | Consultar geografía privada | — | La lectura queda acotada a revisores y editores asignados. |
| E03_02 | Editar ubicación y acceso | — | R confirma el acceso y permite llegada. O y S sólo proponen puntos sin confirmar. Un cambio de coordenadas invalida confirmación anterior. |
| E03_03 | Delimitar la fracción ofrecida | — | Sólo R confirma. Guardar un contorno nunca mueve el acceso. Requiere lugar previo en borrador. |

### E03_02 | Editar ubicación y acceso

Ejemplo sintético independiente. PUT `/api/v1/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/lugar`.

Entrada

```json
{
  "precision": "zona",
  "punto_publico": {
    "type": "Point",
    "coordinates": [
      -60.2,
      -35.5
    ]
  },
  "permitir_llegada": false,
  "confirmar_entrada": false
}
```

Respuesta 200

```json
{
  "revision_id": "00000000-0000-4000-8000-000000000004",
  "lugar": {
    "precision": "zona",
    "punto_publico": {
      "type": "Point",
      "coordinates": [
        -60.2,
        -35.5
      ]
    },
    "permitir_llegada": false,
    "confirmar_entrada": false
  },
  "version_oferta": 4
}
```

## E04 | Catálogo y respuesta comercial

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| E04_01 | GET `/publico/{slug}/ofertas` | V | - | 200 PaginaFicha | — |
| E04_02 | GET `/publico/{slug}/ofertas/{referencia}` | V | - | 200 VistaPublica | — |
| E04_03 | GET `/publico/{slug}/ofertas/{referencia}/imagenes/{archivoId}` | V | - | 200 bin | — |
| E04_04 | POST `preparaciones` | RO | Preparar | 201 Preparacion | — |
| E04_05 | GET `preparaciones/{preparacionId}` | RO | - | 200 Preparacion | — |
| E04_06 | POST `preparaciones/{preparacionId}/salida` | RO | Salida | 200 Habilitacion | preparacion |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| E04_01 | Buscar en mapa o lista | cursor, limite, tipo, operacion, zona, medida, min_m2, max_m2, minimo_exclusivo, max_total, max_ha, moneda, bbox | Sólo elegibles de una agencia activa. Misma semántica para topes y superficie. Sin geometría autorizada queda fuera de una ventana espacial. |
| E04_02 | Consultar un enlace o QR | — | Devolver la ficha activa o el antecedente mínimo según estado. Borrador u oculta da 404. Retirada da 410 neutro. |
| E04_03 | Descargar imagen depurada | — | Revalidar publicación, disponibilidad, revisión y permiso del archivo. Desactivar caché compartida y no redirigir al original. |
| E04_04 | Preparar una respuesta | — | Comparar la versión vista con la vigente. Si se indica pedido, validar contacto permitido y compatibilidad. |
| E04_05 | Recuperar una preparación propia | — | Recomponer con datos vigentes sólo si la oferta conserva versión y estado. Omitir texto si venció. |
| E04_06 | Revalidar antes de copiar o abrir WhatsApp | — | Verificar de nuevo. Dejar destino vacío si es dudoso. Al cancelar omitir texto y enlace. Nunca registrar aviso automáticamente. |

### E04_02 | Consultar un enlace o QR

Ejemplo sintético independiente. GET `/api/v1/publico/{slug}/ofertas/{referencia}`.

Respuesta 200

```json
{
  "referencia": "campo-50",
  "agencia": "Agencia de ensayo",
  "contacto": "Canal de ensayo",
  "url": "https://example.invalid/ensayo/campo-50",
  "operacion": "venta",
  "tipo": "campo",
  "titulo": "Campo de 50 ha",
  "zona": "Zona de prueba",
  "precio": {
    "modo": "informado",
    "importe": "2000.00",
    "moneda": "USD",
    "base": "ha"
  },
  "total": "100000.00",
  "ofrecida_m2": "500000.0000",
  "imagenes": [],
  "estado": "disponible",
  "ubicacion": {
    "precision": "zona",
    "punto": {
      "type": "Point",
      "coordinates": [
        -60.2,
        -35.5
      ]
    }
  }
}
```

## E06 | Interesados y seguimiento

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| E06_01 | GET `contactos` | RO | - | 200 PaginaContacto | — |
| E06_02 | POST `contactos` | RO | ContactoEntrada | 201 Contacto | — |
| E06_03 | GET `contactos/{contactoId}` | RO | - | 200 Contacto | — |
| E06_04 | PUT `contactos/{contactoId}/permiso` | RO | CambioPermiso | 200 Contacto | contacto |
| E06_05 | POST `pedidos` | RO | AltaPedido | 201 Pedido | — |
| E06_06 | GET `pedidos` | RO | - | 200 PaginaPedido | — |
| E06_07 | GET `pedidos/{pedidoId}` | RO | - | 200 Pedido | — |
| E06_08 | PUT `pedidos/{pedidoId}` | RO | EditarPedido | 200 Pedido | pedido |
| E06_09 | GET `pedidos/{pedidoId}/coincidencias` | RO | - | 200 PaginaCoincidencia | — |
| E06_10 | GET `avisos` | RO | - | 200 PaginaAviso | — |
| E06_11 | GET `avisos/{avisoId}` | RO | - | 200 Aviso | — |
| E06_12 | POST `avisos/{avisoId}/decision` | RO | DecisionAviso | 200 Aviso | aviso |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| E06_01 | Buscar contactos | cursor, limite, nombre | Mostrar sólo los de la agencia. Restringir acceso a la cartera comercial. |
| E06_02 | Registrar interesado | — | Advertir de posibles duplicados sin fusionar. Crear con permiso pendiente. |
| E06_03 | Leer el contacto | — | Retornar estado actual de permiso y versión. |
| E06_04 | Registrar autorización o baja | — | La baja exige anular pendientes y pausar búsquedas. Una autorización nueva no las reactiva sola. |
| E06_05 | Abrir una búsqueda | — | Crear activo si la autorización lo permite. En otro caso, pausado. Responsable y acción faltantes quedan visibles. |
| E06_06 | Filtrar solicitudes | cursor, limite, contacto_id, responsable_id, estado | Admite contacto, estado y responsable de la misma agencia. |
| E06_07 | Consultar solicitud | — | Devolver sólo esta búsqueda y sus criterios. |
| E06_08 | Corregir, pausar o cerrar | — | Reemplazo completo conservando la persona. No reabrir pedidos cerrados. Volver a evaluar alertas pendientes. |
| E06_09 | Explicar coincidencias | cursor, limite | Una opción sin valor comparable va a revisión. No preparar contacto al consultar. Clasificar hechos calculados por el servidor. Excluir incompatibles. Mapear coincide o revisar y motivos sin crear avisos. |
| E06_10 | Revisar avisos | cursor, limite, pedido_id, estado | Filtrar por pedido y estado. Excluir de pendientes marcas anteriores de la misma versión. Leer avisos persistidos y su vigencia sin recalcular políticas ni insertar pendientes. |
| E06_11 | Leer aviso | — | Revisar vigencia y versión antes de presentar las acciones. Leer la opción con vigencia comprobada. El detalle por sí solo no habilita marcar. |
| E06_12 | Confirmar o descartar aviso | — | Al marcar exigir permiso, pedido activo y misma versión comercial. No equivale a confirmación de recepción. Al marcar revalidar ambas políticas y la clave comercial. Descartar prescinde de ZEN. |

### E06_05 | Abrir una búsqueda

Ejemplo sintético independiente. POST `/api/v1/agencias/{agenciaId}/pedidos`.

Entrada

```json
{
  "contacto_id": "00000000-0000-4000-8000-000000000007",
  "tipo": "campo",
  "operacion": "venta",
  "medida": "ofrecida",
  "moneda": "USD",
  "max_total": "100000.00",
  "max_ha": "2000.00"
}
```

Respuesta 201

```json
{
  "contacto_id": "00000000-0000-4000-8000-000000000007",
  "tipo": "campo",
  "operacion": "venta",
  "medida": "ofrecida",
  "moneda": "USD",
  "max_total": "100000.00",
  "max_ha": "2000.00",
  "id": "00000000-0000-4000-8000-000000000011",
  "estado": "activo",
  "version": 1,
  "incompleto": true
}
```

## E07 | Contenido y archivos

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| E07_01 | POST `archivos` | ROS | bin | 201 Archivo | — |
| E07_02 | GET `archivos` | ROS | - | 200 PaginaArchivo | — |
| E07_03 | GET `archivos/{archivoId}` | ROS | - | 200 Archivo | — |
| E07_04 | GET `archivos/{archivoId}/contenido` | ROS | - | 200 medio | — |
| E07_05 | POST `archivos/{archivoId}/permiso` | R | PermisoArchivo | 200 Archivo | archivo |
| E07_06 | POST `piezas` | ROS | CrearPieza | 201 Pieza | — |
| E07_07 | GET `piezas/{piezaId}` | ROS | - | 200 Pieza | — |
| E07_08 | POST `piezas/{piezaId}/exportacion` | ROS | Confirmar | 200 Pieza | pieza |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| E07_01 | Cargar foto al espacio privado | — | Validar bytes, tipo y tamaño. Registrar la carga privada y preparar la copia depurada en segundo plano. Mantenerla privada hasta autorización. Imágenes JPEG o PNG. |
| E07_02 | Listar archivos | cursor, limite | Consultar disponibles y pendientes de procesamiento. |
| E07_03 | Ver estado de imagen | — | No exponer las claves de almacenamiento. |
| E07_04 | Ver contenido privado | — | Entregar copia protegida de foto o video propio exportado. Sin acceso a revocados. Verificar la versión de las piezas. |
| E07_05 | Autorizar o revocar | — | Retirar nuevas descargas y anular piezas dependientes. Una nueva autorización requiere un nuevo archivo tras revocación. |
| E07_06 | Probar plantilla vertical | — | Opcional A15. Comprobar imágenes y versión pública vigente. Preparar un ensayo sin difusión automática. |
| E07_07 | Revisar plantilla | — | Opcional A15. Consultar estado de preparación y exportación. La vista previa se reconstruye en el cliente con la revisión indicada. |
| E07_08 | Exportar video revisado | — | Opcional A15. Volver a verificar derechos, oferta y versión. Sólo un resultado privado. No tocar la ubicación. |

### E07_03 | Ver estado de imagen

Ejemplo sintético independiente. GET `/api/v1/agencias/{agenciaId}/archivos/{archivoId}`.

Respuesta 200

```json
{
  "id": "00000000-0000-4000-8000-000000000012",
  "version": 2,
  "tipo": "image/jpeg",
  "bytes": 65000,
  "estado": "listo"
}
```

## E08 | Panel de control

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| E08_01 | GET `resumen` | RO | - | 200 Resumen | — |
| E08_02 | GET `pendientes` | RO | - | 200 PaginaPendienteJornada | — |
| E08_03 | GET `actividad` | RO | - | 200 PaginaActividad | — |
| E08_04 | GET `cierres` | RO | - | 200 PaginaCierre | — |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| E08_01 | Consultar indicadores | desde, hasta | Período local cerrado al inicio y abierto al fin. Pendientes al instante de consulta. Excluir montos. |
| E08_02 | Abrir pendientes | cursor, limite, tipo | Mostrar pedidos incompletos o con acción por realizar, avisos, portales y ventas sin monto. Una fila por tipo y recurso. |
| E08_03 | Consultar hechos recientes | cursor, limite, desde, hasta | Filtrar por tiempo y ordenar por fecha e ID. Navegar sólo con permiso actual sobre el origen. |
| E08_04 | Desglosar cierres históricos | cursor, limite, tipo, sin_monto, desde, hasta | Aplicar exactamente el período usado en el resumen. Una reoferta conserva el cierre original. |

### E08_01 | Consultar indicadores

Ejemplo sintético independiente. GET `/api/v1/agencias/{agenciaId}/resumen`.

Respuesta 200

```json
{
  "desde": "2026-12-01",
  "hasta": "2027-01-01",
  "zona_horaria": "America/Argentina/Buenos_Aires",
  "pendientes": 2,
  "ventas": 1,
  "alquileres": 0,
  "ventas_sin_monto": 1
}
```

## E09 | Operación asistida y portales

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| E09_01 | POST `anuncios` | RS | AltaAvisoPortal | 201 Anuncio | — |
| E09_02 | GET `anuncios` | ROS | - | 200 PaginaAnuncio | — |
| E09_03 | GET `anuncios/{anuncioId}` | ROS | - | 200 Anuncio | — |
| E09_04 | PUT `anuncios/{anuncioId}` | RS | GestionAnuncio | 200 Anuncio | anuncio |
| E09_05 | POST `anuncios/{anuncioId}/verificaciones` | RS | VerificarPortal | 200 Anuncio | anuncio |
| E09_06 | GET `anuncios/{anuncioId}/verificaciones` | ROS | - | 200 PaginaVerificacion | — |
| E09_07 | POST `cargas` | RS | Recibir | 201 Lote | — |
| E09_08 | GET `cargas/{loteId}` | RS | - | 200 Lote | — |
| E09_09 | POST `cargas/{loteId}/resoluciones` | RS | ResolverFila | 200 Lote | lote |
| E09_10 | POST `cargas/{loteId}/aplicacion` | R | Confirmar | 200 Lote | lote |
| E09_11 | POST `cargas/{loteId}/reversion` | R | Motivo | 200 Lote | lote |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| E09_01 | Asociar un aviso externo | — | La referencia del portal es única por agencia y canal. Asignar encargado y comprobación. |
| E09_02 | Revisar canales | cursor, limite, oferta_id, responsable_id, estado | Consultar por oferta, responsable y estado. El anuncio conserva su última versión objetivo. |
| E09_03 | Ver anuncio | — | Separar estado interno de evidencia del portal. |
| E09_04 | Actualizar responsable y vínculo | — | Un nuevo enlace exige comprobar el resultado otra vez. |
| E09_05 | Acreditar el estado externo | — | Registrar evidencia y versión objetivo vigente. Sólo dar de baja tras confirmación. Si hay duda, conservar pendiente. |
| E09_06 | Ver comprobaciones | cursor, limite | Mostrar historial y fecha real del control por canal. |
| E09_07 | Recibir planilla normalizada | — | Carga asistida de hasta 250 filas. La preparación puede terminar en segundo plano. No habilitar contactos ni aplicar automáticamente. |
| E09_08 | Revisar conciliación | — | Mostrar conteos y causa por fila, sin exponer datos de otras agencias. |
| E09_09 | Resolver diferencia | — | Vincular exige pedido local. Completar revisión cuando no queden decisiones pendientes. |
| E09_10 | Aplicar una carga revisada | — | Exigir revisión completa. Sólo crear filas de alta. Repetir por clave de origen no duplica. |
| E09_11 | Revertir altas sin cambios | — | Si hay modificaciones posteriores, dependientes o conflictos, detener toda la reversión y conciliar. |

### E09_01 | Asociar un aviso externo

Ejemplo sintético independiente. POST `/api/v1/agencias/{agenciaId}/anuncios`.

Entrada

```json
{
  "oferta_id": "00000000-0000-4000-8000-000000000002",
  "portal": "Portal de prueba",
  "referencia_externa": "aviso-01",
  "responsable_id": "00000000-0000-4000-8000-000000000006"
}
```

Respuesta 201

```json
{
  "oferta_id": "00000000-0000-4000-8000-000000000002",
  "portal": "Portal de prueba",
  "referencia_externa": "aviso-01",
  "responsable_id": "00000000-0000-4000-8000-000000000006",
  "id": "00000000-0000-4000-8000-000000000013",
  "estado": "pendiente",
  "version": 1,
  "version_objetivo": 7
}
```

## ET | Servicios transversales

Rutas relativas dentro de `/api/v1/agencias/{agenciaId}/`. Las que empiezan con barra se resuelven directamente bajo `/api/v1`. Las letras indican acceso potencial, sujeto al permiso específico por acción.

| ID | Método y ruta | Perfiles | Entrada | Resultado | Versión exigida |
| --- | --- | --- | --- | --- | --- |
| ET_01 | GET `comandos/{clave}` | ROSP | - | 200 Resultado | — |

| ID | Operación | Filtros | Regla y resultado |
| --- | --- | --- | --- |
| ET_01 | Conciliar un resultado incierto | — | Sólo autor autenticado y autorizado para el recurso original. Ausencia no prueba que falló la operación. Reintentar con la misma clave. |

## Referencias del contrato

[Clerk. Verificación de sesión](https://clerk.com/docs/guides/sessions/manual-jwt-verification)

[OpenAPI 3.1.0](https://spec.openapis.org/oas/v3.1.0.html)

[HTTP. Condiciones de actualización](https://www.rfc-editor.org/rfc/rfc9110.html)

[Formato de errores de la API](https://www.rfc-editor.org/rfc/rfc9457.html)
