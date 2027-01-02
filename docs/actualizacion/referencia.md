# Inventario técnico

**2 de enero de 2027.** Fuente integrada en [947162c](https://github.com/cachi001/inmo-rural/tree/947162c524a6f2394bc5421489e43ada70b51a20). Las rutas de operaciones se leen respecto de la base de la API. «Cambio directo» compara el objeto de cada operación. Una operación sin cambio directo también puede utilizar un esquema compartido modificado. Los permisos de cada acción se comprueban en la [matriz del servidor](../../apps/api/inmorural_api/auth/matriz.py).

[58 operaciones CSV](operaciones-api.csv) · [25 migraciones CSV](migraciones.csv) · [31 pantallas CSV](pantallas.csv)

El [PR 71](https://github.com/cachi001/inmo-rural/pull/71) conserva las rutas y las operaciones de la base. Los cambios de comportamiento se concentran en la búsqueda, la ficha, la galería, el mapa y la consulta pública. Para comparar los resultados del contrato y de la aplicación usá [las ejecuciones por versión](versiones.md).

## Operaciones de la API

| ID | Método | Ruta sin prefijo /api/v1 | Operación | Acceso | Cambio directo en PR 70 |
| --- | --- | --- | --- | --- | --- |
| E01_01 | GET | /me | Consultar mi perfil y las agencias activas | Con sesión | — |
| E01_02 | POST | /agencias | Alta asistida de inmobiliaria | Con sesión | — |
| E01_03 | PUT | /agencias/{agenciaId}/estado | Suspender o reactivar la agencia | Con sesión | — |
| E01_04 | GET | /agencias/{agenciaId} | Consultar configuración de marca | Con sesión | — |
| E01_05 | PUT | /agencias/{agenciaId} | Editar identidad de la agencia | Con sesión | — |
| E01_11 | GET | /agencias/{agenciaId}/miembros | Listar integrantes de la agencia | Con sesión | — |
| E01_12 | GET | /agencias/{agenciaId}/miembros/{miembroId} | Revisar un vínculo | Con sesión | — |
| E01_13 | POST | /agencias/{agenciaId}/miembros/{miembroId}/cambios | Cambiar perfil o vigencia | Con sesión | — |
| E01_14 | POST | /solicitudes | Pedir el alta de una inmobiliaria | Sin sesión | — |
| E01_15 | GET | /solicitudes | Listar las solicitudes de alta | Con sesión | — |
| E01_16 | POST | /solicitudes/{solicitudId}/resolucion | Aprobar o rechazar una solicitud | Con sesión | — |
| E01_17 | GET | /agencias | Listar las inmobiliarias | Con sesión | — |
| E01_18 | POST | /agencias/{agenciaId}/miembros | Sumar una persona al equipo | Con sesión | — |
| E01_19 | POST | /agencias/{agenciaId}/miembros/{miembroId}/clave | Reemplazar la contraseña temporal de un integrante | Con sesión | — |
| E01_20 | PUT | /me/clave | Elegir la contraseña propia | Con sesión | — |
| E01_21 | POST | /agencias/{agenciaId}/clave-inicial | Reemplazar la contraseña temporal del encargado inicial | Con sesión | — |
| E02_01 | GET | /agencias/{agenciaId}/inmuebles | Consultar inmuebles | Con sesión | — |
| E02_02 | POST | /agencias/{agenciaId}/inmuebles | Cargar un activo físico | Con sesión | — |
| E02_03 | GET | /agencias/{agenciaId}/inmuebles/{inmuebleId} | Leer datos del activo | Con sesión | — |
| E02_04 | POST | /agencias/{agenciaId}/ofertas | Abrir primera oferta | Con sesión | — |
| E02_05 | GET | /agencias/{agenciaId}/ofertas | Buscar ofertas internas | Con sesión | — |
| E02_06 | GET | /agencias/{agenciaId}/ofertas/{ofertaId} | Leer oferta y versión | Con sesión | — |
| E02_08 | PUT | /agencias/{agenciaId}/ofertas/{ofertaId}/borrador | Guardar una revisión manual | Con sesión | — |
| E02_09 | GET | /agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId} | Consultar una versión | Con sesión | — |
| E02_10 | PUT | /agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/difusion | Confirmar vigencia y permiso | Con sesión | — |
| E02_11 | GET | /agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/previa | Revisar contenido y faltantes | Con sesión | — |
| E02_12 | POST | /agencias/{agenciaId}/ofertas/{ofertaId}/revision | Enviar o resolver una revisión | Con sesión | Sí |
| E02_13 | POST | /agencias/{agenciaId}/ofertas/{ofertaId}/visibilidad | Ocultar, mostrar, proteger o retirar una oferta | Con sesión | — |
| E02_14 | GET | /agencias/{agenciaId}/ofertas/{ofertaId}/publicaciones | Ver decisiones editoriales | Con sesión | — |
| E03_01 | GET | /agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/ubicacion | Consultar geografía privada | Con sesión | — |
| E03_02 | PUT | /agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/lugar | Editar ubicación y acceso | Con sesión | — |
| E03_03 | PUT | /agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/parcela | Delimitar la fracción ofrecida | Con sesión | — |
| E04_01 | GET | /publico/{slug}/ofertas | Buscar en mapa o lista | Sin sesión | — |
| E04_02 | GET | /publico/{slug}/ofertas/{referencia} | Consultar un enlace o QR | Sin sesión | — |
| E04_03 | GET | /publico/{slug}/ofertas/{referencia}/imagenes/{archivoId} | Descargar imagen depurada | Sin sesión | — |
| E04_04 | POST | /agencias/{agenciaId}/preparaciones | Preparar una respuesta | Con sesión | — |
| E04_05 | GET | /agencias/{agenciaId}/preparaciones/{preparacionId} | Recuperar una preparación propia | Con sesión | — |
| E04_06 | POST | /agencias/{agenciaId}/preparaciones/{preparacionId}/salida | Revalidar para copiar o cancelar | Con sesión | — |
| E04_07 | GET | /publico/ofertas | Buscar en todas las inmobiliarias | Sin sesión | — |
| E04_08 | GET | /publico/{slug}/ofertas/{referencia}/recorrido | Consultar el recorrido 3D y sus lotes | Sin sesión | — |
| E05_01 | GET | /agencias/{agenciaId}/ofertas/{ofertaId}/operaciones | Consultar reservas y cierre | Con sesión | — |
| E05_02 | POST | /agencias/{agenciaId}/ofertas/{ofertaId}/reservas | Reservar una oferta disponible | Con sesión | — |
| E05_03 | POST | /agencias/{agenciaId}/ofertas/{ofertaId}/reservas/{reservaId}/liberacion | Liberar una reserva | Con sesión | — |
| E05_04 | POST | /agencias/{agenciaId}/ofertas/{ofertaId}/cierres | Cerrar la operación | Con sesión | — |
| E05_05 | GET | /agencias/{agenciaId}/cierres/{cierreId} | Consultar el hecho histórico | Con sesión | — |
| E05_06 | GET | /agencias/{agenciaId}/cierres/{cierreId}/importes | Leer importes privados | Con sesión | — |
| E05_07 | POST | /agencias/{agenciaId}/cierres/{cierreId}/importes | Completar o corregir una venta | Con sesión | — |
| E05_08 | POST | /agencias/{agenciaId}/ofertas/{ofertaId}/reofertas | Abrir otro negocio | Con sesión | — |
| E07_01 | POST | /agencias/{agenciaId}/archivos | Cargar foto al espacio privado | Con sesión | Sí |
| E07_02 | GET | /agencias/{agenciaId}/archivos | Listar archivos | Con sesión | Sí |
| E07_03 | GET | /agencias/{agenciaId}/archivos/{archivoId} | Ver estado de imagen | Con sesión | — |
| E07_04 | GET | /agencias/{agenciaId}/archivos/{archivoId}/contenido | Ver fotografía privada | Con sesión | — |
| E07_05 | POST | /agencias/{agenciaId}/archivos/{archivoId}/permiso | Autorizar o revocar | Con sesión | — |
| E09_02 | GET | /agencias/{agenciaId}/canales | Ver los canales y las bajas pendientes | Con sesión | — |
| E09_04 | PUT | /agencias/{agenciaId}/canales/{numero} | Guardar un canal y sus responsables | Con sesión | — |
| E09_05 | POST | /agencias/{agenciaId}/ofertas/{ofertaId}/bajas | Confirmar la baja en un canal | Con sesión | — |
| E09_06 | GET | /agencias/{agenciaId}/ofertas/{ofertaId}/bajas | Ver las bajas por canal de una oferta | Con sesión | — |
| ET_01 | GET | /agencias/{agenciaId}/comandos/{clave} | Conciliar un resultado incierto | Con sesión | — |

## Esquemas que difieren en el contrato

Los esquemas que varían entre 947162c y a50c6bd son `Archivo`, `DecidirRevision`, `PaginaArchivo`, `ResumenOferta`. [Diferencia completa](https://github.com/cachi001/inmo-rural/pull/70/files).

## Secuencia de migraciones

La tabla usa los encabezados de los archivos de Alembic. Las revisiones 0024 y 0025 se encuentran únicamente en la candidata. Nunca deducir la migración aplicada en el servidor a partir del orden de los archivos.

| Revisión | Anterior | Migración | Alcance |
| --- | --- | --- | --- |
| 0001 | — | Nueve tablas base, separadas por agencia. | Integrada |
| 0002 | 0001 | Accesos que cruzan el límite de una agencia: lecturas previas, plataforma y personas. | Integrada |
| 0003 | 0002 | Cola de tareas en segundo plano, separada por agencia. | Integrada |
| 0004 | 0003 | Perfiles de dueño, vendedor y colaborador; y administración de la plataforma. | Integrada |
| 0005 | 0004 | El perfil que administra la inmobiliaria se llama encargado, no dueño (M16). | Integrada |
| 0006 | 0005 | Uso actual, acceso, agua y mejoras de una revisión (M19). | Integrada |
| 0007 | 0006 | Solicitudes de alta, contraseña temporal y datos de contacto de cada inmobiliaria (C-14). | Integrada |
| 0008 | 0007 | Permiso de difusión de cada revisión e historial editorial de cada oferta (C-08). | Integrada |
| 0009 | 0008 | Reservas, cierres e importes privados de venta (C-12). | Integrada |
| 0010 | 0009 | Preparaciones de respuesta y lectura pública de una ficha (C-09). | Integrada |
| 0011 | 0010 | Ubicación de cada revisión y permiso del propietario para mostrarla exacta (C-10). | Integrada |
| 0012 | 0011 | Fotos privadas: el original, su copia depurada y el permiso para usarla (C-11a). | Integrada |
| 0013 | 0012 | La ficha pública con el contacto de la inmobiliaria y los datos del campo (C-16, M21). | Integrada |
| 0014 | 0013 | Contorno y fracción de lo que se ofrece (C-15). | Integrada |
| 0015 | 0014 | Catálogo público de una inmobiliaria (C-17). Solo agrega una función de lectura. | Integrada |
| 0016 | 0015 | Qué ve el público de cada oferta, en una sola regla, y la ubicación exacta autorizada (C-13). | Integrada |
| 0017 | 0016 | El catálogo responde según el tamaño de la página, no de la cartera (C-18b). | Integrada |
| 0018 | 0017 | Fotos de cada revisión, en orden, y su lectura pública (C-11b). | Integrada |
| 0019 | 0018 | Límite de intentos por tarea y lectura del acceso de quien la pidió (C-20). | Integrada |
| 0020 | 0019 | Lo publicado y disponible de todas las inmobiliarias, para `/propiedades` (C-19b). | Integrada |
| 0021 | 0020 | El recorrido 3D de una oferta y los lotes de su loteo: E04_08 (C-19b). | Integrada |
| 0022 | 0021 | Canales externos, sus bajas con constancia y desde cuándo no se ofrece cada oferta (C-24a, M27). | Integrada |
| 0023 | 0022 | Turnos entre agencias en la cola: lo que una acumula no demora a otra (C-22c). | Integrada |
| 0024 | 0023 | El pedido interno vale para una sola versión de la oferta y su borrador. | PR 69 |
| 0025 | 0024 | Nombre privado de la imagen, asociado a la membresía que la subió. | PR 69 |

## Archivos de pantalla

Los parámetros entre corchetes se sustituyen por identificadores de prueba válidos. Las carpetas entre paréntesis agrupan páginas de Next.js. Este inventario omite los manejadores de ruta y conserva solo los archivos de página. Un permiso se determina en la API, no por la presencia de una ruta.

| Pantalla en el repositorio | Ruta de navegación de referencia |
| --- | --- |
| apps/web/app/(privado)/administracion/inmobiliarias/[id]/page.tsx | /administracion/inmobiliarias/[id] |
| apps/web/app/(privado)/administracion/inmobiliarias/[id]/suspender/page.tsx | /administracion/inmobiliarias/[id]/suspender |
| apps/web/app/(privado)/administracion/page.tsx | /administracion |
| apps/web/app/(privado)/administracion/registrar/page.tsx | /administracion/registrar |
| apps/web/app/(privado)/administracion/solicitudes/[id]/page.tsx | /administracion/solicitudes/[id] |
| apps/web/app/(privado)/administracion/solicitudes/[id]/rechazar/page.tsx | /administracion/solicitudes/[id]/rechazar |
| apps/web/app/(privado)/ingresar/[[...paso]]/page.tsx | /ingresar/[[...paso]] |
| apps/web/app/(privado)/panel/[slug]/canales/[numero]/page.tsx | /panel/[slug]/canales/[numero] |
| apps/web/app/(privado)/panel/[slug]/canales/page.tsx | /panel/[slug]/canales |
| apps/web/app/(privado)/panel/[slug]/inmobiliaria/page.tsx | /panel/[slug]/inmobiliaria |
| apps/web/app/(privado)/panel/[slug]/nueva/page.tsx | /panel/[slug]/nueva |
| apps/web/app/(privado)/panel/[slug]/page.tsx | /panel/[slug] |
| apps/web/app/(privado)/panel/[slug]/por-aprobar/page.tsx | /panel/[slug]/por-aprobar |
| apps/web/app/(privado)/panel/[slug]/propiedad/[ref]/editar/page.tsx | /panel/[slug]/propiedad/[ref]/editar |
| apps/web/app/(privado)/panel/[slug]/propiedad/[ref]/fotos/page.tsx | /panel/[slug]/propiedad/[ref]/fotos |
| apps/web/app/(privado)/panel/[slug]/propiedad/[ref]/page.tsx | /panel/[slug]/propiedad/[ref] |
| apps/web/app/(privado)/panel/[slug]/propiedad/[ref]/revision/page.tsx | /panel/[slug]/propiedad/[ref]/revision |
| apps/web/app/(privado)/panel/[slug]/propiedad/[ref]/ubicacion/page.tsx | /panel/[slug]/propiedad/[ref]/ubicacion |
| apps/web/app/(privado)/panel/[slug]/respuesta/page.tsx | /panel/[slug]/respuesta |
| apps/web/app/(privado)/panel/[slug]/usuarios/[miembroId]/page.tsx | /panel/[slug]/usuarios/[miembroId] |
| apps/web/app/(privado)/panel/[slug]/usuarios/page.tsx | /panel/[slug]/usuarios |
| apps/web/app/(privado)/panel/page.tsx | /panel |
| apps/web/app/(sitio)/[slug]/(catalogo)/page.tsx | /[slug] |
| apps/web/app/(sitio)/[slug]/[ref]/page.tsx | /[slug]/[ref] |
| apps/web/app/(sitio)/[slug]/[ref]/qr/page.tsx | /[slug]/[ref]/qr |
| apps/web/app/(sitio)/nosotros/page.tsx | /nosotros |
| apps/web/app/(sitio)/page.tsx | / |
| apps/web/app/(sitio)/propiedades/page.tsx | /propiedades |
| apps/web/app/(sitio)/sumar/page.tsx | /sumar |
| apps/web/app/(visor)/[slug]/[ref]/recorrido/page.tsx | /[slug]/[ref]/recorrido |
| apps/web/app/registrar/page.tsx | /registrar |

[Volver al índice](../README.md)
