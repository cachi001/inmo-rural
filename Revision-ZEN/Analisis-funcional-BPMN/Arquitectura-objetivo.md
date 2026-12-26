# Coevo Inmobiliarias | Arquitectura objetivo · R2

[Índice R2](../LEEME.md) · [Políticas](../ZEN/Politicas.md) · [Backlog actualizado](../Backlog-MVP/Backlog-MVP-Coevo.md)

## 1. Arquitectura objetivo de Coevo

Diseño propuesto para la próxima versión. Los procesos BPMN se basan en 21a9866 y en la documentación de la agencia. Este anexo explica qué habría que cambiar y cómo comprobar el resultado.


```mermaid
flowchart TB
    Cliente["Navegador"] --> Clerk["Clerk"]
    Cliente --> Entrada["Entrada redundante"]
    Entrada --> Proxy["NGINX replicado"]
    Proxy --> Web["Next.js"]
    Web --> API
    Proxy --> API
    subgraph Servicios["Servicios propios en Docker"]
      API["API TypeScript · réplicas"] --> A["ZEN local · RN08, RN31, RN33"]
      W["Trabajador de avisos"] --> B["ZEN local · RN31, RN33"]
    end
    API --> Objetos["Archivos privados"]
    API --> SQL["Acceso SQL al líder"]
    W --> SQL
    SQL --> PG["PostgreSQL y PostGIS · trabajos y datos"]
    Lote["Mismo paquete JDM versionado"] -.-> A
    Lote -.-> B
```


**Decisiones solicitadas.** Proxy reverso, autenticación con Clerk, frontend y backend separados, PostgreSQL con PostGIS, servicios propios en contenedores Docker y tolerancia a fallas. El objetivo inicial propuesto es soportar la pérdida de un nodo sin entregar datos ajenos ni confirmar dos veces una operación.

**Decisiones de diseño propuestas.** Conservar Next.js y MapLibre. Crear una API TypeScript independiente y modular. Usar NGINX, una entrada redundante y Docker Swarm como opción concreta para producción. Mantener PostgreSQL fuera del ciclo de reemplazo de los servicios sin estado. Clerk es un proveedor externo.

**Cómo leer el flujo.** Las flechas indican quién invoca a quién. El navegador inicia sesión con Clerk. NGINX distribuye web y API bajo un mismo origen. Next.js también puede pedir datos al backend en el servidor. La API valida la identidad y decide qué datos devuelve. Las tareas diferidas pueden empezar con una tabla de trabajos.

**Alcance y límites.** Dos instancias en un mismo servidor no cubren una pérdida de máquina. El diseño requiere distribución en dominios de falla, capacidad de reserva y ensayos. Una caída regional completa necesita un plan adicional. No se han instalado servicios ni cambiado datos.

**Base actual.** [lib/tenants.ts · 30-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L44) · [components/Live.tsx · 8-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Live.tsx#L8-L16) · [lib/session.ts · 60-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/session.ts#L60-L83)

**Documentación técnica.** [Docker · servicios replicados](https://docs.docker.com/engine/swarm/services/) · [NGINX · proxy HTTP](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) · [Clerk · validación en servidor](https://clerk.com/docs/reference/backend/authenticate-request)

### 1.1. ZEN Engine embebido en los servicios de dominio

En R2 proponemos Node.js con TypeScript y el SDK [@gorules/zen-engine](https://docs.gorules.io/developers/sdks/nodejs). Cada proceso mantiene decisiones precargadas y evaluadas localmente, según el [despliegue embebido de GoRules](https://docs.gorules.io/developers/deployment/embedded). Las flechas punteadas representan el empaquetado. El trabajador consume trabajos persistidos en PostgreSQL. ZEN recibe únicamente hechos. No tiene credenciales, acceso SQL, endpoint en el proxy ni capacidad para enviar mensajes.

E02 consulta RN08 al validar una revisión. E06 consulta RN31 y RN33 para explicar opciones y revisar cambios. Los dominios conservan disponibilidad, permisos, integridad, geografía, precio exacto y transacciones. [Contrato y comportamiento ante fallas](../ZEN/Politicas.md). [Diagrama editable](../ZEN/diagramas/Arquitectura.mmd).

El despliegue embebido elimina una llamada de red y obliga a coordinar las versiones del SDK y las imágenes. Una falla nativa puede interrumpir el proceso completo. Probar el binario en la distribución, arquitectura y biblioteca de sistema de las imágenes reales. Mantener réplicas sanas de reserva y evitar cambiar todas a la vez. Si las mediciones muestran saturación o caídas, evaluar aislamiento en proceso separado antes de ampliar el tráfico.

## 2. Servicios y fronteras de red

La separación se comprueba si se puede publicar una nueva versión del frontend sin reconstruir la API y si el navegador deja de tener un camino de escritura directo a la base.

**Entrada, DNS y TLS.** Situar un balanceador redundante delante de al menos dos proxies NGINX en nodos diferentes. Permitir sólo dominios registrados y verificados. Rechazar hosts desconocidos, sin marca por defecto. Reemplazar encabezados de reenvío del cliente por valores de la cadena de confianza y renovar certificados sin interrumpir el servicio.

**Rutas del proxy.** Servir la web y sus recursos desde Next.js. Enviar /api/v1/ al backend. Restringir la red de administración. Fijar límites de tamaño, plazos y tiempos de espera por operación. Reintentar lecturas seguras de forma acotada. No repetir una escritura al cambiar de réplica sin una clave de operación verificada.

**Frontend.** Mantener mapa, panel, selección de fotos, vista previa e impresión en el cliente. Usar una imagen independiente por versión. El renderizado de servidor consume la API con el contexto apropiado. No distribuir secretos, credenciales SQL ni el contenido completo del panel al sitio público.

**Backend.** Un único servicio modular inicial puede reunir agencias, inventario, geografía, publicación, disponibilidad, interesados, contenido e informes. Una especificación OpenAPI versionada, pruebas de contrato y compatibilidad con la versión anterior permiten desplegarlo independientemente del frontend.

**Caché y retiro.** Usar caché larga sólo para recursos con versión. Evitar caché compartida de sesiones y respuestas privadas. Para disponibilidad y retiro, empezar con lectura vigente al preparar la respuesta. Si se añade caché pública, incluir agencia y versión y probar la invalidación entre todas las réplicas de Next.js.

**Puertos internos.** Separar tráfico de entrada, aplicación y datos. No exponer PostgreSQL, el coordinador de base, el control del clúster ni las consolas al navegador. Las comprobaciones del balanceador deben retirar una instancia no apta aunque el proceso siga vivo.

**Base actual.** [lib/tenants.ts · 20-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L20-L44) · [lib/session.ts · 60-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/session.ts#L60-L83) · [components/Actions.tsx · 5-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L5-L16)

**Documentación técnica.** [NGINX · proxy HTTP](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) · [Next.js · alojamiento propio](https://nextjs.org/docs/app/guides/self-hosting) · [Docker · servicios replicados](https://docs.docker.com/engine/swarm/services/)

## 3. Clerk y la autorización por inmobiliaria

P02 cambia de proveedor de identidad. Las reglas para operar inventario, ver interesados o registrar una venta deben permanecer explícitas en el backend.

**1. Enlace de identidades.** Clerk identifica a la persona. Mantener un identificador interno estable y una correspondencia única entre emisor y sujeto de Clerk. No convertir el identificador de Clerk a UUID. Hoy memberships.user_id referencia auth.users. Preservar el vínculo original durante la migración y revisar los casos ambiguos antes de habilitarlos.

**2. Autenticación de cada solicitud privada.** El frontend obtiene la sesión mediante Clerk. La API debe verificar el token con el SDK de servidor para la instancia correcta, firma, emisor, vigencia, origen autorizado y audiencia cuando corresponda. Si se usan cookies, proteger también las escrituras contra solicitudes cruzadas. No aceptar un ID de usuario declarado por el navegador.

**3. Autorización local.** Propuesta inicial de una única fuente de permisos en PostgreSQL. Resolver la agencia por ruta o dominio verificado y comprobar membresía activa y permiso para la acción en cada solicitud. Admitir varias agencias por persona. Clerk Organizations puede evaluarse después. Evitar dos administraciones de permisos que puedan discrepar.

**4. Transición desde Supabase.** Las políticas y funciones actuales dependen de auth.uid(). Cambiar únicamente la pantalla de acceso rompería ese contrato. Si la API usa SQL directo, llevar usuario y agencia verificados al contexto de cada transacción, adaptar las políticas y revisar funciones con privilegios elevados. El rol normal no debe ser propietario ni tener BYPASSRLS. Probar reutilización de conexiones entre agencias.

**5. Revocación y caída del proveedor.** La baja local impide nuevos accesos a esa agencia aunque el token aún no haya vencido. Con claves públicas válidas y disponibles se pueden verificar sesiones vigentes según política. No extenderlas ante una caída. Una revocación remota no se conoce al instante con validación local. Si no se puede verificar, cerrar el acceso privado y conservar la lectura pública independiente.

**Prueba de salida.** Ensayar una cuenta en dos agencias, otra sin membresía y una revocación con sesión activa. Verificar aislamiento en ficha, fotos, exportación, trabajos, caché y resumen. Ninguna identidad se enlaza únicamente por coincidencia de correo.

**Base actual.** [supabase/migrations/0001_panel.sql · 13-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L13-L19) · [supabase/migrations/0001_panel.sql · 76-98](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L76-L98) · [supabase/migrations/0001_panel.sql · 116-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L116-L122) · [supabase/migrations/0004_place.sql · 50-58](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L50-L58)

**Documentación técnica.** [Clerk · validación en servidor](https://clerk.com/docs/reference/backend/authenticate-request) · [Clerk · tokens de sesión](https://clerk.com/docs/guides/sessions/manual-jwt-verification) · [PostgreSQL · políticas por fila](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

## 4. PostgreSQL y PostGIS para el inventario

P04, P05, P06 y P13 requieren distinguir ubicación, precisión de publicación, geometría de apoyo y superficie comercial. Un cálculo geométrico no certifica una mensura.

**Punto privado y destino de acceso.** Conservar el punto de navegación confirmado en una geometría Point con SRID 4326 y orden longitud, latitud. Si la agencia necesita un acceso distinto del centro de parcela, guardarlo de forma explícita. El editor de video trabaja con la geometría del terreno. No debe modificar el destino sin una acción de ubicación.

**Contorno y lotes.** Representar contornos geográficos mediante MultiPolygon con origen y versión. Validar anillos, huecos, solapamientos y coordenadas antes de aceptar una migración. Las formas de lotes en la foto actual están en píxeles. Mantenerlas separadas hasta que exista una georreferenciación válida. Dejar para revisión los casos ambiguos.

**Superficie y precio.** Calcular áreas métricas de geometrías válidas mediante geography o una proyección métrica adecuada. Guardar por separado área calculada y superficie comercial confirmada. Una hectárea equivale a 10.000 m². Para precios guardar monto decimal, moneda y unidad. Cuando la unidad sea USD/ha, multiplicar el precio unitario por la superficie comercial confirmada en hectáreas. Sin ella el total queda pendiente.

**Mapa público.** Proyectar primero la ubicación pública autorizada y limitar la búsqueda al rectángulo visible. Aplicar filtros y agrupaciones sobre esa proyección, sin inferir la posición real mediante conteos. Evitar que el contorno privado salga en respuestas, archivos o imágenes sin autorización.

**Índices y medición.** Probar GiST en la geometría consultada y un índice por agencia, publicación y referencia. Usar ST_Intersects en la ventana cuando aplique. Comparar planes y latencia con datos desiguales. Recuperar una ficha por referencia y agencia, dividir el panel en consultas e impedir que una búsqueda descargue toda la cartera.

**Aceptación.** Cotejar pares de coordenadas conocidas, lotes dentro de un predio, multipolígonos y puntos en bordes de cuadrícula. Confirmar que las superficies no se duplican, que el QR conserva su referencia y que el video no cambia Cómo llegar.

**Base actual.** [supabase/migrations/0003_listings.sql · 17-39](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L39) · [supabase/migrations/0004_place.sql · 7-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L7-L24) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323) · [lib/public.ts · 5-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L5-L15)

**Documentación técnica.** [PostGIS · ST_Area](https://postgis.net/docs/ST_Area.html) · [PostGIS · ST_IsValid](https://postgis.net/docs/ST_IsValid.html) · [PostGIS · índices espaciales](https://postgis.net/documentation/faq/spatial-indexes/)

## 5. Servicios Docker y despliegue

La misma imagen debe poder promocionarse entre entornos. Cada servicio se recupera según si conserva datos, atiende solicitudes o procesa trabajos.

**Desarrollo y ensayo.** Docker Compose con contenedores de proxy, frontend, API y PostgreSQL con PostGIS. Incluir el trabajador para las tareas diferidas de E06, con el mismo lote JDM que la API. Usar una instancia de desarrollo de Clerk separada y registros sintéticos. Ensayar cada migración con una base descartable e imágenes de prueba. Compose en una sola máquina es útil para integración local.

**Producción distribuida.** Una opción es Docker Swarm con tres gestores en dominios de falla independientes. Se necesitan dos de tres para conservar el control del clúster. Usar nodos con capacidad suficiente para mantener la carga tras perder uno. Elegir si se separa el plano de control de las cargas según presupuesto y riesgo.

**Servicios sin estado.** Al menos dos réplicas de NGINX, Next.js y API repartidas en hosts distintos por servicio. Limitar CPU y memoria. Arrancar nuevas instancias antes de retirar las anteriores si hay capacidad. Declarar comprobaciones de arranque, salud y disponibilidad. Drenar conexiones y revertir la versión si aumentan los errores.

**Trabajos y efectos externos.** Guardar el cambio y el evento pendiente juntos en PostgreSQL. Consumir con reserva temporal de trabajo, número de intentos y clave única por agencia, operación y versión. Antes de ejecutar, volver a comprobar vigencia y permisos. Ante respuesta externa incierta, reconciliar antes de repetir. El flujo manual de WhatsApp se conserva.

**Persistencia y secretos.** Construir imágenes mínimas versionadas, ejecutar sin privilegios innecesarios y entregar secretos en tiempo de ejecución. Mantener roles y credenciales separados por servicio. Las fotos viven en almacenamiento de objetos redundante. Una carga abandonada requiere limpieza controlada y las URLs de entrega deben poder caducar.

**Control de despliegue.** Publicar primero cambios compatibles de esquema, después API y luego frontend. Ejecutar cada migración una vez. Mantener la versión anterior operativa mientras se verifica el cambio. Condicionar el retiro de columnas antiguas a conciliación y fin del plazo de reversión.

**Base actual.** [supabase/migrations/0001_panel.sql · 160-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L174) · [supabase/migrations/0003_listings.sql · 141-143](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L141-L143) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

**Documentación técnica.** [Docker · Compose](https://docs.docker.com/compose/how-tos/production/) · [Docker · servicios replicados](https://docs.docker.com/engine/swarm/services/) · [Docker · mayoría de gestores](https://docs.docker.com/engine/swarm/admin_guide/) · [Next.js · alojamiento propio](https://nextjs.org/docs/app/guides/self-hosting)

## 6. Conmutación y recuperación de datos

Opción de producción con base autogestionada en contenedores. Los procesos de datos tendrán identidad, volúmenes y ubicación estables. La aplicación utilizará un acceso de escritura que siga al primario vigente.

```mermaid
flowchart LR
    N0["API y trabajadores"]
    N1["Acceso SQL redundante"]
    N2["Primario con PostGIS"]
    N3["Réplica 1"]
    N4["Réplica 2"]
    N5["Patroni en cada nodo"]
    N6["etcd de tres miembros"]
    N7["Base y archivo WAL"]
    N8["Copia de objetos"]
    N9["Restauración aislada"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N2 --> N4
    N5 --> N6
    N7 --> N9
    N8 --> N9
```

**PostgreSQL con PostGIS.** Distribuir un primario y dos réplicas en dominios separados, con la misma versión de PostGIS. Proponer Patroni y tres miembros de etcd para coordinar la elección de líder. Reservar recursos y discos durables por instancia. Evitar que el orquestador cree un nuevo primario por el mero hecho de reiniciar un contenedor.

**Política ante una partición.** Usar dos o más instancias de HAProxy en la red privada y comprobar el rol en Patroni. Permitir a los clientes reconectar por otro proxy. Aislar al primario anterior antes de admitir escrituras en otro. Si no se puede garantizar un único escritor, pausar las mutaciones. Reintegrar el nodo reparado sólo tras comprobar su convergencia.

**Pérdida de datos frente a disponibilidad.** Proponer réplica síncrona estricta con al menos una copia confirmada para proteger los cambios aceptados. Sin una réplica válida pueden bloquearse escrituras. No rebajar el nivel de protección automáticamente. Definir con negocio el tiempo tolerable y cómo tratar respuestas inciertas.

**Recuperación independiente.** Conservar copias base y WAL continuos en otro dominio de falla, además de versiones de los objetos. Restaurar en aislamiento y reconciliar referencias y archivos. Un servicio administrado con PostGIS y alta disponibilidad es una alternativa si el equipo no puede operar la base continuamente.

**Base actual.** [docs/12-operations.md · 35-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L35-L37) · [supabase/migrations/0003_listings.sql · 141-143](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L141-L143)

**Documentación técnica.** [PostgreSQL · conmutación](https://www.postgresql.org/docs/current/warm-standby-failover.html) · [Patroni · modos de réplica](https://patroni.readthedocs.io/en/latest/replication_modes.html) · [Patroni · aislamiento](https://patroni.readthedocs.io/en/latest/watchdog.html) · [PostgreSQL · recuperación](https://www.postgresql.org/docs/current/continuous-archiving.html)

## 7. Qué debe ocurrir ante una falla

**Decisión no disponible.** En modo activo, responder 503 en el paso dependiente y mantener intacto el registro. Pausar las tareas de clasificación con reintentos acotados y conciliación. Mantener operativas las rutas independientes en las réplicas sanas. Verificar retiros, reservas, cierres, bajas y revocaciones durante una falla de ZEN. El catálogo público lee versiones aprobadas con controles actuales y no invoca al motor. Si falla el origen de disponibilidad, bloquear la oferta.

**Versión defectuosa.** Verificar cada paquete antes de promoverlo. No admitir tráfico nuevo si falla la comprobación de arranque. Detener la promoción si difieren las huellas de API y trabajador. Drenar el grupo nuevo y redirigir al último lote aprobado de forma coordinada. Conciliar los comandos en curso antes de reanudar trabajos. Nunca cambiar de política durante un reintento confirmado.

Ensayos propuestos en un entorno aislado. Esta matriz permite decidir si la versión está lista para un piloto. Las metas requieren medición y aceptación del titular del servicio.

**Se pierde un proxy, frontend o API.** Retirar una réplica durante consultas y una edición. El tráfico nuevo debe alcanzar otra instancia sana. Comprobar que se conserva la sesión verificable, no se confirma un guardado fallido y no se duplican los cambios.

**Se pierde un servidor completo.** Interrumpir un nodo de ensayo. Comprobar que sobreviven entrada, cómputo, mayoría de coordinación y acceso a datos. Medir errores y recuperación. Repetir bajo carga desigual. Una prueba de reinicio de proceso no comprueba este caso. En un ensayo separado, cortar la comunicación del primario con la mayoría y verificar el aislamiento del nodo previo antes de promover otro.

**Se pierde el primario de datos.** Provocar una conmutación controlada durante un cambio de estado. Reconectar al líder, comprobar que hay un solo escritor y contrastar la última operación reconocida. Si falta certeza sobre su resultado, consultar su identificador antes de reenviarla.

**Clerk no responde.** Comprobar que el catálogo público no necesita iniciar sesión. Las sesiones ya válidas sólo continúan mientras se puedan verificar. Un ingreso nuevo o renovación fallidos deben mostrarse sin habilitar funciones privadas.

**Falla un proveedor del mapa o de archivos.** Degradar el mapa a listado y permitir el marcado manual cuando sea viable. Si falla la foto, conservar los demás datos y señalar la carga pendiente. Nunca exponer el punto privado ni publicar una referencia a un objeto inexistente.

**Un trabajador se interrumpe.** Reiniciarlo después de reservar un trabajo y antes de registrar el resultado. Comprobar reanudación, reconciliación y ausencia de efectos repetidos. Un retiro debe cancelar cualquier difusión pendiente de una ficha vieja.

**Se borra o corrompe información.** Recuperar datos y archivos en un entorno separado. Comparar cantidades, importes, coordenadas, permisos y fotos con los controles previos. Registrar punto recuperado, tiempo total y validación funcional antes de habilitar el servicio.

**Base actual.** [components/Panel.tsx · 72-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L72-L82) · [docs/12-operations.md · 31-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L37)

**Documentación técnica.** [PostgreSQL · conmutación](https://www.postgresql.org/docs/current/warm-standby-failover.html) · [PostgreSQL · recuperación](https://www.postgresql.org/docs/current/continuous-archiving.html) · [Clerk · tokens de sesión](https://clerk.com/docs/guides/sessions/manual-jwt-verification) · [Docker · mayoría de gestores](https://docs.docker.com/engine/swarm/admin_guide/)

## 8. Ruta de migración desde el producto actual

La secuencia propuesta mantiene una sola autoridad de escritura por operación. La sustitución de identidad y el cambio físico de base se ensayan en momentos distintos.

**1. Contratos y datos de referencia.** Documentar las llamadas de lib/session.ts y lib/tenants.ts, fijar las respuestas públicas y privadas, inventariar usuarios y rutas de fotos. Repetir los ocho casos críticos. Corregir los errores comerciales antes de abrir el nuevo flujo a clientes.

**2. Extraer la API.** Crear frontend y API desplegables por separado. Encapsular primero las lecturas y después los comandos existentes. Mientras se use Supabase Auth, mantener el contexto del usuario. Comparar resultados con la vía anterior y retirar gradualmente las llamadas directas del navegador.

**3. Introducir Clerk por agencia.** Preparar la correspondencia de identidades, revisar permisos y adaptar las políticas. Probar con dos agencias de ensayo y referencias iguales. Cambiar una cohorte, controlar denegaciones y sesiones. Retirar accesos antiguos cuando ya no sean necesarios. No aceptar identidades alternativas sin verificación explícita.

**4. Migrar la geografía y los archivos.** Instalar PostGIS en el entorno elegido, convertir por lotes y comparar cantidades, precisión pública, áreas y enlaces. Migrar objetos con inventario y verificación. Antes de cambiar el escritor, pausar todas las escrituras o conciliar un corte incremental ensayado.

**5. Pasar a infraestructura distribuida.** Ejecutar el ensayo de pérdida de un nodo, conmutación SQL, restauración y degradación de externos. Repetir los procesos P03 a P14 con la arquitectura nueva. Comparar resultados con el modelo de negocio acordado.

**6. Volver atrás si la verificación falla.** Detener el cambio de tráfico. Si ya hay escrituras nuevas, reconciliarlas antes de reactivar la versión anterior. Revertir aplicación de forma compatible, conservar historial y mantener bloqueadas las operaciones cuyo resultado esté en duda.

**Base actual.** [lib/session.ts · 60-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/session.ts#L60-L83) · [lib/tenants.ts · 20-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L20-L44) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [supabase/migrations/0004_place.sql · 89-114](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L89-L114)

**Documentación técnica.** [Clerk · validación en servidor](https://clerk.com/docs/reference/backend/authenticate-request) · [PostgreSQL · políticas por fila](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) · [PostGIS · ST_IsValid](https://postgis.net/docs/ST_IsValid.html)

## 9. Criterios para aceptar la infraestructura

Propuesta de objetivos para ensayo. Son valores de diseño a validar con el equipo y el presupuesto. Todavía no se han medido en esta infraestructura.

**Servicio sin estado.** Objetivo inicial al retirar una réplica o perder un host de aplicación con capacidad restante suficiente, recuperar la atención normal de nuevas solicitudes en menos de 60 segundos. Registrar las solicitudes afectadas y el tiempo hasta estabilidad.

**Base de datos.** Probar una conmutación de hasta cinco minutos ante pérdida de un nodo. Objetivo de cero pérdidas de transacciones confirmadas en ese escenario con sincronía estricta y aislamiento del primario anterior. Registrar por separado transacciones inciertas y casos en que la protección obligue a suspender escrituras.

**Desastre y recuperación.** Objetivos para discutir ante corrupción o pérdida del clúster, RPO de hasta 15 minutos para la base y RTO de hasta cuatro horas para el servicio. RPO mide cuánto dato se acepta perder y RTO cuánto se acepta tardar en recuperar. Fijar aparte los objetivos de objetos y verificar la consistencia conjunta.

**Seguimiento técnico y funcional.** Medir latencia por ruta, tasa de errores, disponibilidad por réplica, saturación de conexiones, demora de replicación, antigüedad del último WAL archivado, fallos de archivos y trabajo pendiente más antiguo. Correlacionar por operación y agencia, sin copiar mensajes, teléfonos, tokens ni coordenadas privadas en los registros.

**Decisiones antes de contratar.** Acordar presupuesto, región, proveedor, equipo de guardia, carga pico por agencia, retención y tolerancia a pausas. La estimación previa para Vercel y Supabase no cubre esta topología distribuida. Las páginas siguientes separan el trabajo de migración de los gastos de servicio.

**Alcance de esta entrega.** Los diagramas y el plan no modifican autenticación, permisos, datos o servidores. El desarrollo de identidad y seguridad requiere revisión humana expresa. Para la migración, preparar por separado contratos, pruebas y estrategia de reversión.

**Base actual.** [docs/11-agency-system.md · 22-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L22-L24) · [docs/12-operations.md · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L69)

**Documentación técnica.** [PostgreSQL · réplica síncrona](https://www.postgresql.org/docs/current/warm-standby.html) · [Patroni · modos de réplica](https://patroni.readthedocs.io/en/latest/replication_modes.html) · [PostgreSQL · recuperación](https://www.postgresql.org/docs/current/continuous-archiving.html) · [Docker · mayoría de gestores](https://docs.docker.com/engine/swarm/admin_guide/)

## 10. Prioridades, plazos e inversión de R2

La referencia para ejecución es el [backlog R2](../Backlog-MVP/Backlog-MVP-Coevo.md). Sustituye el calendario histórico por fases para este alcance. B01 a B09 permanecen al inicio. En S07 se prepara el motor con RN08 y en S13 se prueban RN31 y RN33. S19 es el piloto. La producción distribuida depende de otra aprobación. El cobro automatizado queda fuera.

| Tramo | Ventana | Trabajos | Desarrollo h | Calidad h | Producto h | Horas | USD equipo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MVP | S01–S18 | 68 | 954 | 318 | 229 | 1501 | 45.475 |
| Piloto | S19 | 2 | 20 | 11 | 12 | 43 | 1.220 |
| Base | S01–S19 sin video | 70 | 974 | 329 | 241 | 1544 | 46.695 |
| Video | S17–S19 opcional | 3 | 28 | 9 | 8 | 45 | 1.360 |
| Producción | S20–S24 condicional | 9 | 220 | 67 | 35 | 322 | 9.915 |
| Todo | Incluye opciones | 82 | 1222 | 405 | 284 | 1911 | 57.970 |

Estimación de mano de obra en USD. Desarrollo y operaciones a 35 por hora, calidad a 20 y producto a 25 según las hipótesis del anexo anterior. Sin impuestos, hosting, soporte recurrente, costos del cliente, esperas ni un nuevo recargo de contingencia. Cada sprint agregado supone 54, 18 y 12 horas respectivamente, 84 horas y USD 2.550. Se estiman ambos en USD 5.100. La base anterior de 1.376 horas equivale a USD 41.595 con esas tarifas. La base R2 asciende a 1.544 horas y USD 46.695. Las filas Base y Todo son subtotales que no deben sumarse entre sí. El video y la producción no forman parte de la base.

## 11. Costo de operación

Se conserva el modelo de servicios propios. Esta estimación no agrega un servidor para ZEN ni contempla una suscripción BRMS o un editor de reglas. No hay una medición que permita afirmar costo marginal cero. Antes de dimensionar producción comparar CPU, memoria, latencia, volumen de candidatos y tiempo de cola con y sin evaluación. Presupuestar recursos y disponibilidad con las cotizaciones vigentes y las pruebas de B66 a B72.

