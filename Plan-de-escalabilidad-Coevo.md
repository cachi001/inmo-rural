# Coevo Inmobiliarias · Plan de escalabilidad

**Propuesta para decidir el siguiente ciclo** · 24 de diciembre de 2026 · [Versión revisada, main 21a9866](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730)

[Auditoría previa](Auditoria-Coevo-Inmobiliarias.md) · [Matriz de hallazgos](Hallazgos-Coevo.csv)

## Decisión recomendada

Mantener Next.js, TypeScript, PostgreSQL administrado en Supabase y MapLibre. Desplegar una aplicación compartida y organizar su código por funcionalidades. Separar los trabajos lentos cuando haya que ejecutarlos aunque el usuario cierre el navegador. Conservar una base principal con aislamiento por inmobiliaria. La primera inversión es acotar cuánto trabajo genera cada consulta y cada cambio de datos.

Propongo como primer objetivo **incorporar una segunda agencia sin desplegar código y operar diez agencias de prueba con carga desigual**. Es una referencia de ingeniería. Aún faltan los volúmenes reales, la concurrencia, el presupuesto y el nivel de disponibilidad contratado. El diseño está pensado para inmobiliarias. No presupone integrar el producto de desarrolladoras ni lanzar un portal con búsquedas entre agencias.

## 1. Qué medí

Para abrir una ficha, [la ruta busca una referencia en una lista](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L11-L17). [getTenant](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L46) obtiene todas las publicaciones mediante una solicitud POST sin caché persistente. React puede reutilizar el resultado dentro de una petición. El conjunto sigue creciendo con la cartera.

[my_panel](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L89-L113) agrega fichas, contornos, ventas, contactos, avisos y contenido. Sólo acota la actividad reciente. El navegador [cruza las fichas y las personas](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L70), vuelve a consultar [al recuperar el foco](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L88-L99) y [al cambiar de sección](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L176-L187). También vuelve a contar coincidencias por fila.

| Fichas de una agencia | Interesados | Catálogo actual | Panel actual, aprox. | Pares a evaluar en una pasada | Ficha propuesta, mediana |
|---:|---:|---:|---:|---:|---:|
| 11 | 0 | 8.004 B | 8,9 KB | 0 | 1.419 B |
| 100 | 500 | 72.734 B | 188 KB | 50.000 | 1.396 B |
| 500 | 2.500 | 364.159 B | 939 KB | 1.250.000 | 1.398 B |
| 1.000 | 5.000 | 728.341 B | 1,88 MB | 5.000.000 | 1.398 B |

**Cómo leer la tabla.** Con 1.000 fichas, el JSON estimado para el detalle ocupa alrededor de 1/521 del actual. Una página de 24 tarjetas de ejemplo ocupó 5.063 bytes. El cambio de contrato reduce los datos solicitados entre la base y Next.js. No promete esa mejora en tiempo de respuesta, costo o peso total de la página. Tampoco significa que Next.js entregue todo el catálogo al navegador de un comprador que abre una ficha.

**Método reproducible.** Se usó Node 24.12 y la [base de datos local](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/local/db.mjs#L10-L29) en memoria, con las cuatro migraciones. Se replicaron cíclicamente las once fichas publicadas con referencias únicas y se generaron contactos ficticios distribuidos entre cinco categorías. Se midió el JSON compacto UTF-8 de public_listings y my_panel tras deserializar. Se recorrió una vez cada par con matches. Las respuestas de panel varían levemente por las fechas generadas. Se excluyen los archivos binarios. Las cifras no miden compresión de transporte, latencia ni concurrencia. Los datos de partida tienen pocas fotos y no representan grandes contornos ni historiales.

Para la proyección se usó, en memoria, cada registro público con tres sugerencias del algoritmo actual. Cada tarjeta conserva referencia, título, zona, tipo, operación, estado, precio y primera foto. La columna representa la mediana superior del tamaño serializado. Esta consulta selectiva todavía no está implementada. No se conectó la base real.

**Por qué importa la distribución.** Una agencia con 1.000 fichas y 5.000 interesados genera 5.000.000 de pares. Diez agencias con 100 fichas y 500 personas cada una generan 500.000 pares en total si se abre cada panel una vez. Tienen la misma cantidad de registros. Para el panel, medir la agencia más grande importa tanto como medir la cantidad de clientes.

## 2. Arquitectura objetivo

El diagrama describe la propuesta. Las líneas punteadas representan incorporaciones que pueden esperar a que exista demanda.

```mermaid
flowchart TB
    B["Compradores"] --> N["Next.js · dominio verificado y agencia"]
    N --> P["Consultas públicas acotadas"]
    P --> DB[("PostgreSQL principal en Supabase")]
    A["Personal de la agencia"] --> D["Panel Next.js"]
    D --> U["Supabase Auth"]
    D --> R["Consultas privadas y operaciones con sesión"]
    R --> DB
    D --> S["Storage privado para originales"]
    S --> C["Derivados autorizados y CDN"]
    B --> C
    DB -.-> Q["Cola duradera por trabajo"]
    Q -.-> W["Procesador de trabajos"]
    W -.-> S
    W -.-> DB
    M["WhatsApp Cloud API, etapa posterior"] -.-> H["Recepción de eventos en Next.js"]
    H -.-> DB
```

Separar en el código los módulos de agencias, inventario, interesados, publicaciones, recursos gráficos y medición. Mantener las reglas transaccionales en PostgreSQL. Reservar rutas de servidor para integraciones, operaciones con secretos y coordinación entre sistemas. El panel puede seguir usando las funciones de Supabase con sesión para las operaciones permitidas.

### Qué consulta cada pantalla

| Uso | Contrato sugerido | Cómo verificar el cambio |
|---|---|---|
| Ficha pública | Una agencia y una referencia, más tres tarjetas como máximo. La selección y el límite se ejecutan en SQL. | El tamaño depende de la ficha, no del catálogo. Sin publicación devuelve 404. |
| Catálogo y Mandar | 24 tarjetas por página, orden estable por posición y referencia, cursor y filtros procesados en la base. | Navegar varias páginas sin duplicados con igual posición. Verificar vendidos y retirados. |
| Mapa | Límites de la zona visible, nivel de zoom y filtros. Agrupar a escala regional. | Nunca descargar polígonos privados. No transportar precios, textos o galería que el marcador no necesita. |
| Resumen | Totales y movimientos recientes ya agregados. | Abrir sin descargar fichas completas ni datos personales de todo el equipo comercial. |
| Propiedades e interesados | Páginas independientes de 25–50 filas. Detalle y contorno al seleccionar. | Cambiar de sección conserva el cursor y actualiza sólo las consultas afectadas. |
| Para avisar | Coincidencias ordenadas y paginadas. Actualizaciones por evento. | Una rebaja válida puede reabrir un aviso. Un reintento del mismo evento no lo duplica. |

**Modelo previo al escalado.** Resolver H01, H02, H05, H06, H07, H25, H29 y H33, o retirar las funciones afectadas del piloto. Separar importe numérico, moneda y unidad del precio, terreno y superficie cubierta, ubicación de acceso y contorno de video, estado y publicación. Conservar cada cierre fechado y su rectificación. Exigir relaciones por agencia y propiedad para estados y piezas. Estandarizar la regla «puede ofrecerse» en los mensajes, las fichas y los avisos.

**Índices que vale la pena probar.** La clave primaria existente de listings cubre agencia y referencia. Reutilizarla. Evaluar un índice parcial de publicadas por agencia, posición y referencia, y otro por agencia, fecha e identificador para cada historial consultado. Ya existe un índice en leads por agencia y fecha. Probar planes con EXPLAIN ANALYZE y datos desiguales en ensayo, revisar lecturas y costo de escrituras antes de conservar nuevos índices. [Índices y políticas en Supabase](https://supabase.com/docs/guides/database/postgres/row-level-security).

**Mapa.** Comenzar con marcadores acotados por ventana. Cuando las consultas espaciales lo justifiquen, usar [PostGIS e índices espaciales](https://supabase.com/docs/guides/database/extensions/postgis). Hacer la selección, agrupación y conteo públicos sobre la ubicación ya generalizada. El dato exacto queda reservado al flujo autorizado. Decidir límites de marcadores y reajustar con teléfonos reales.

**Caché.** Priorizar imágenes con nombres versionados, marca y textos estables. Toda clave de contenido debe incluir agencia, recurso y, cuando corresponda, versión y filtros. Mantener lecturas frescas para disponibilidad, retiro y autorización de envío. Una caída de la base debe dar una respuesta controlada. Nunca acudir al catálogo de prueba. [revalidateTag](https://nextjs.org/docs/app/api-reference/functions/revalidateTag) puede servir contenido anterior y [updateTag](https://nextjs.org/docs/app/api-reference/functions/updateTag) requiere una Server Action. Hoy las escrituras salen del panel hacia Supabase. Si se incorpora caché compartida para listados, definir quién invalida cada ruta de escritura y cómo se reintenta un fallo.

## 3. Independizar la incorporación de cada agencia

1. Pasar de [la lista fija de marcas](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L6-L29) a registros con identificador estable, dominio verificado, nombre, marca, centro, textos y capacidades habilitadas. Mantener la ruta actual y una redirección permanente para QR históricos sólo cuando se haya validado el dominio final. Admitir un subdominio por agencia y dominios propios opcionales. [Arquitectura multiempresa en Vercel](https://vercel.com/docs/platforms).
2. Automatizar el alta asistida mediante creación, invitación, configuración, importación de prueba, validación, aprobación y activación. Repetir el proceso no debe duplicar ni sobrescribir datos. Una agencia sin publicaciones o sin fotos debe tener una pantalla útil.
3. Conservar la separación lógica por agencia y probarla también en archivos, trabajos, caché y exportaciones. El dominio identifica el sitio solicitado. La sesión y la pertenencia deciden la autorización privada. Evitar credenciales privilegiadas en la aplicación cliente.
4. Atribuir a cada agencia consumo de almacenamiento, transferencia, teselas, mensajes, minutos de video, trabajos y horas humanas. Aplicar límites de concurrencia por cuenta para que una importación grande no demore al resto.
5. Definir cómo exportar la cartera y sus fotos al terminar el servicio. Conservar un destino acordado para los QR y controlar los plazos de retiro de archivos.

## 4. Evitar trabajo repetido

**Avisos.** Primero normalizar los filtros por tipo, operación, zona, superficie, moneda y presupuesto. Cuando cambia una ficha, consultar sólo las búsquedas compatibles de su agencia. Cuando cambia la búsqueda, recalcular las ofertas de esa persona. Paginarlas y guardar la evidencia de los avisos, evitando materializar indiscriminadamente todos los pares. Validar de nuevo disponibilidad antes de preparar el envío.

**Trabajos de fondo.** Registrar la novedad en la misma transacción que el cambio de negocio. Usar [Supabase Queues](https://supabase.com/docs/guides/queues) para comenzar si se necesitan tareas durables. Un consumidor procesa un lote acotado y confirma el resultado. Usar una clave única por agencia, recurso, versión y operación. Para un aviso, incluir interesado y tipo de novedad. Limitar reintentos, guardar el error final y mostrar los trabajos pendientes. Un fallo después de contactar un proveedor requiere conciliación antes de volver a enviar.

**Medios.** Mantener las vistas previas en el navegador. Probar generación en segundo plano sólo si hay trabajos en lote, fallos repetidos en celulares o necesidad de continuar al cerrar una pestaña. El VPS de Hostinger mencionado en el proyecto podría ejecutar ese consumidor si supera una prueba de CPU, memoria, espacio y transferencia. Guardar en la cola referencias a archivos y versiones, nunca el video completo. Separar originales privados, derivados aprobados y archivos temporales. Confirmar uso y atribución del proveedor satelital para web, PDF y video.

**WhatsApp.** Mantener el enlace actual mientras el equipo envía manualmente. Si se necesita la API oficial, recibir los eventos en el servidor, validar su origen, persistir identificadores únicos, confirmar recepción y procesar en segundo plano. Distinguir clic, contacto efectivo y respuesta. El proveedor puede repetir un evento. Una reserva, un contacto o un cobro no deben repetirse por ese motivo.

## 5. Operación y presupuesto

- **Región.** El [registro de operaciones](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L49-L53) ubica la base de ensayo en Oregón. Para una operación principalmente argentina, medir la configuración actual frente a [Supabase São Paulo, sa-east-1](https://supabase.com/docs/guides/platform/regions) y [Vercel gru1](https://vercel.com/docs/regions) juntos. Comparar desde Buenos Aires y la zona de uso real. Hacer la prueba completa porque la web llega por Next.js y el panel también consulta directamente a Supabase. [Recomendación de proximidad de Vercel](https://vercel.com/docs/functions/configuring-functions/region).
- **Ambientes.** Desarrollo local descartable, ensayo aislado con datos ficticios y producción separada. Una vista previa nunca debe escribir en los datos de clientes. Versionar migraciones nuevas, sumar columnas antes de retirar las antiguas, verificar recuentos y mantener una versión anterior compatible durante el despliegue. Conservar la decisión humana de publicar.
- **Recuperación.** Definir con el negocio pérdida máxima admisible de datos y tiempo máximo de recuperación. Hacer una prueba cronometrada de restauración de base, una agencia y sus fotos. Los [respaldos de base de Supabase](https://supabase.com/docs/guides/platform/backups) incluyen metadatos y dejan fuera los objetos de Storage. Respaldar éstos por separado. Si perder un día de trabajo es inaceptable, presupuestar una frecuencia mayor o recuperación a un punto en el tiempo.
- **Observación.** Medir por agencia y ruta el tamaño del JSON, p50/p95 de tiempo, fallos, consultas más costosas, conexiones, consumo y costo. Registrar identificadores de operación, sin cuerpos de chat, direcciones privadas ni teléfonos en los registros de rendimiento. Alertar por errores, antigüedad del trabajo más viejo y consumo anómalo. [Herramientas de diagnóstico de Supabase](https://supabase.com/docs/guides/observability/inspect).

### Costos base orientativos

| Concepto | USD por mes | Supuesto |
|---|---:|---|
| [Supabase Pro](https://supabase.com/pricing) | 25 | Una organización con un proyecto Micro cubierto por el crédito de cómputo. |
| [Vercel Pro](https://vercel.com/docs/plans/pro-plan) | 20 | Un puesto incluido y uso dentro de los recursos y créditos del plan. |
| Segundo proyecto Micro permanente | ≈ 10 adicionales | Entorno de ensayo en la misma organización, con el crédito ya empleado. |
| Base de referencia | ≈ 45 o 55 | Una o dos instancias Micro. No equivale al costo total del servicio. |

Son precios de lista consultados para este anexo, sujetos a cambios. Si Coevo ya comparte planes con otros productos, calcular el gasto incremental en la cuenta existente. Sumar puestos adicionales, dominios, correo, imágenes satelitales, transferencia, archivos, copias, monitorización, trabajos de fondo, WhatsApp, impuestos y horas de operación. No ofrecer videos o gestión de portales ilimitados sin datos de uso.

**Margen mensual de una agencia** = ingreso mensual − cuota de infraestructura común − consumos propios − horas de atención y contenido × costo por hora. Medir por separado el alta inicial. Duplicar clientes y duplicar las horas de operación del equipo también constituye un límite de escala.

## 6. Plan de ejecución y criterios para invertir

| Orden | Entrega | Prueba para avanzar |
|---|---|---|
| 1 | Integridad de publicación, métricas, recuperación y entornos | Sin los ocho P0 en funciones habilitadas. Ensayo de recuperación y publicación con aprobación. |
| 2 | Ficha individual, tarjetas paginadas y resumen separado | Con 1.000 fichas, la apertura individual ya no llama a public_listings ni arrastra el resto del inventario. |
| 3 | Alta por configuración, importación y dominio | Dos agencias con referencias iguales, marcas distintas, QR correctos y sin un cambio de código por cliente. |
| 4 | Cruce incremental y cola para operaciones lentas | Repetir una novedad no duplica el aviso. Otra agencia sigue operando durante una importación. |
| 5 | Ensayo de carga y decisión de capacidad | Repetir el ensayo con la misma distribución, registrar costo y comparar con los objetivos acordados. |

### Prueba propuesta, aún sin ejecutar

Empezar con diez agencias de 100 fichas y 500 interesados cada una. Repetir con una agencia de 1.000 fichas y 5.000 interesados más nueve pequeñas. Desde un entorno de ensayo, alternar navegación, cambios de estado y avisos. Simular una campaña que concentra la demanda en una sola propiedad.

- Subir progresivamente de 5 a 20 y 50 solicitudes públicas por segundo durante diez minutos por nivel, con cinco operadores editando en paralelo. Simular proveedores externos y evitar mensajes reales. Medir caché fría y caliente. Ajustar la mezcla según el tráfico del piloto.
- Como metas iniciales para ese ensayo propongo un percentil 95 de la respuesta de datos de ficha por debajo de 500 ms, primer resumen por debajo de 1 s y menos de 0,5 % de errores inesperados. Medir por separado el tiempo hasta que el contenido principal se ve en el teléfono. El percentil 95 es el tiempo que cumple el 95 % de las solicitudes.
- Probar una retirada mientras hay visitas, una edición concurrente, un trabajo repetido y dos agencias usando la misma referencia. Exigir cero cruces entre agencias, cero confirmaciones duplicadas y que la siguiente lectura autorizada tras una retirada ya no ofrezca la ficha.
- Si el plan de consulta es alto en lecturas evitables, corregirlo primero. Si persiste saturación medida de CPU, memoria o disco, ampliar cómputo y repetir. Si la demora se concentra en videos, ampliar trabajadores, sin cambiar la base.
- Considerar una [réplica de lectura](https://supabase.com/docs/guides/database/replication/read-replicas) sólo ante presión sostenida de lecturas tolerantes a demora. La API REST actual de Supabase dirige POST al primario. La consulta pública del proyecto usa POST. Revisar el método y la consistencia necesaria antes de presupuestar una réplica.
- Evaluar caché distribuida sólo cuando se mida repetición de consultas costosas y exista un mecanismo de invalidación probado. Separar bases o servicios cuando haya exigencias contractuales, aislamiento de carga o necesidades de escalado y operación independientes.

La propuesta cambia contratos de lectura y más adelante requerirá migraciones. Para implementarla conviene acordar una primera entrega pequeña con pruebas, manteniendo el resto como decisiones reversibles. Este anexo no modifica la infraestructura ni aplica migraciones.
