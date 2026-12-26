# Coevo Inmobiliarias | Diagramas editables

El dibujo representa la relación indicada en el texto de cada sección. Se distingue un circuito declarado por la agencia de un flujo detectado en el código o una tarea prevista. Referencia de repositorio [21a9866](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730).

## Oferta rural declarada

```mermaid
flowchart LR
    A["Propietario"] --> B["Agencia"] --> C["Difusión por WhatsApp"] --> D["Trato individual"]
```

Sólo queda documentado el contacto hasta una posible oferta. P01.

## Respuesta a demanda

```mermaid
flowchart LR
    A["Consulta recibida"] --> B["Buscar propiedad"] --> C["Preparar ficha"] --> D["Operador envía"]
```

El envío ocurre en WhatsApp. La consulta también puede llegar fuera de la web. P06 a P08.

## Captura manual en el panel

```mermaid
flowchart LR
    A["Operador anota"] --> B["Interesado y pedido"] --> C["Comparar inventario"] --> D["Pares pendientes"]
```

La aplicación necesita la carga del operador en el recorrido conectado. P10 y P11.

## Seguimiento de un par

```mermaid
flowchart LR
    A["Pendiente"] --> B["Escribirle"] --> C["Marcar aviso"] --> D["Par registrado"]
```

La marca corresponde a la acción del operador. No acredita entrega. P11.

## Difusión según el servicio

```mermaid
flowchart LR
    A["Ficha aprobada"] --> B["Coevo"] --> C["Carga manual"] --> D["Portal externo"]
```

Responsabilidad documentada. Falta evidencia de conciliación o retiro. P15.

[docs/06-discovery-form.md · 45-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56) · [docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [components/Panel.tsx · 141-169](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L169) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166)

## P01   /   El trabajo comercial de Romero

Relato y decisiones. Reconstruir cómo se presentan las propiedades y por qué se repite el trabajo. Para esta secuencia se usa la síntesis de la encuesta del 18/12/2026.

```mermaid
flowchart LR
    A["Oferta directa"] --> B["Difusión del campo"] --> C["Contacto individual"] --> D["Posible oferta"]
```

**BPMN 2.0 · Circuito comercial informado**

![Proceso P01](BPMN/SVG/P01.svg)

[Abrir el modelo P01](BPMN/P01.bpmn) · [Ampliar el gráfico](BPMN/SVG/P01.svg)

Se muestran dos recorridos mencionados en la encuesta. Una oferta por el campo es un resultado posible. La fuente no precisa cómo continúa la negociación.

**Alcance y cautelas.** El ejemplo de una casa vendida en dos semanas no permite inferir el proceso de todas las ventas urbanas.

Las tres semanas corresponden a una oferta. La venta de una casa en dos semanas es un caso narrado. Ninguna cifra constituye una promesa de plazo.

[docs/06-discovery-form.md · 45-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56) · [docs/01-product.md · 12-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/01-product.md#L12-L21) · [docs/07-open-decisions.md · 7-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L7-L9) · [docs/11-agency-system.md · 9-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L22)

## P02   /   Agencia, invitación y entrada al panel

Manual y conectado. Distinguir la configuración de la agencia, la identidad de una persona y el acceso a sus datos.

```mermaid
flowchart LR
    A["Configurar marca"] --> B["Vincular cuenta"] --> C["Iniciar sesión"] --> D["Cargar panel"]
```

**BPMN 2.0 · Alta de acceso y primera entrada**

![Proceso P02](BPMN/SVG/P02.svg)

[Abrir el modelo P02](BPMN/P02.bpmn) · [Ampliar el gráfico](BPMN/SVG/P02.svg)

La identificación de la agencia en la ruta y la comprobación de pertenencia son dos controles distintos. El diagrama se centra en el alta inicial con base conectada.

**Alcance y cautelas.** Se omiten las variantes de correo, código y Google. La disponibilidad concreta depende del entorno. El flujo no asigna facultades por rol que el código no compruebe.

En desarrollo sin base se abre una muestra. La compilación de producción sin base devuelve 404 para el panel. La configuración real de correo no se comprobó en este relevamiento.

[docs/12-operations.md · 61-79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L79) · [lib/tenants.ts · 20-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L20-L36) · [app/\[tenant\]/panel/page.tsx · 16-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/panel/page.tsx#L16-L27) · [components/Access.tsx · 63-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Access.tsx#L63-L82) · [test/access.test.ts · 21-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L46)

## P03   /   Alta a partir de texto o carga manual

Panel conectado. Transformar el texto disponible en una ficha revisable. La lectura automática se basa en expresiones del código.

```mermaid
flowchart LR
    A["Agregar"] --> B["Pegar o continuar"] --> C["Revisar datos"] --> D["Completar ubicación"]
```

**BPMN 2.0 · Preparar la ficha de un inmueble**

![Proceso P03](BPMN/SVG/P03.svg)

[Abrir el modelo P03](BPMN/P03.bpmn) · [Ampliar el gráfico](BPMN/SVG/P03.svg)

Continuar sin texto también permite llegar al formulario. La lectura del texto propone valores que el operador puede corregir antes de guardar.

**Alcance y cautelas.** El final representa un formulario abierto. Completar la ubicación corresponde a P04 y la confirmación de la ficha, a P05.

El tipo inicial puede resultar casa y la operación, venta. La negación y coincidencias parciales pueden cambiar la interpretación. «Gastronomía» llegó a sugerir gas en la auditoría. El campo de 28,5 ha figura con aptitudes distintas en los materiales.

[components/EditListing.tsx · 27-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L27-L45) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93) · [lib/draft.ts · 39-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L69) · [supabase/migrations/0003_listings.sql · 17-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L37) · [ESTADO.md · 18](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L18)

## P04   /   Ubicación, contorno y precisión pública

Panel y mapa. Determinar qué lugar conserva el panel y qué referencia geográfica recibe una persona que visita la web.

```mermaid
flowchart LR
    A["Buscar o marcar"] --> B["Elegir punto"] --> C["Definir precisión"] --> D["Ver mapa público"]
```

**BPMN 2.0 · Definir la ubicación de la ficha**

![Proceso P04](BPMN/SVG/P04.svg)

[Abrir el modelo P04](BPMN/P04.bpmn) · [Ampliar el gráfico](BPMN/SVG/P04.svg)

El circuito presenta la búsqueda asistida y su alternativa manual. El contorno es opcional. Las fuentes externas ayudan a ubicar el terreno, sin certificar qué parte está a la venta.

**Alcance y cautelas.** También se puede marcar directamente o utilizar la ubicación del dispositivo. La exposición del punto en la web depende del nivel elegido y del guardado posterior.

Un cruce de calles o centro de localidad puede haberse marcado exacto. Un contorno catastral sugerido o dibujado no acredita por sí mismo la superficie que se comercializa.

[docs/12-operations.md · 31-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L37) · [components/PlaceEditor.tsx · 145-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L145-L174) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [lib/public.ts · 29-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L29-L37) · [lib/camera.ts · 35-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/camera.ts#L35-L36)

## P05   /   Guardar, publicar y retirar una ficha

Panel conectado. Pasar del formulario al inventario y comprobar su efecto en la web.

```mermaid
flowchart LR
    A["Revisar detalles"] --> B["Elegir visibilidad"] --> C["Guardar versión"] --> D["Verificar web"]
```

**BPMN 2.0 · Control de versión y visibilidad**

![Proceso P05](BPMN/SVG/P05.svg)

[Abrir el modelo P05](BPMN/P05.bpmn) · [Ampliar el gráfico](BPMN/SVG/P05.svg)

En edición se compara la versión abierta con la guardada. La rama de alta obtiene una referencia sin colisión. Se representa el camino de datos válidos.

**Alcance y cautelas.** La visibilidad sólo describe la lectura pública ordinaria. El formulario no deja constancia de una aprobación independiente. El retiro de fotos se gestiona aparte.

Una ficha oculta continúa en el panel. Una imagen quitada puede seguir accesible. El modelo revisado no identifica un aprobador separado. El inventario inicial requiere confirmación comercial. Si hay conflicto de versión, el panel intenta refrescar el dato guardado.

[components/EditListing.tsx · 67-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L67-L93) · [components/EditListing.tsx · 142-148](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L142-L148) · [supabase/migrations/0004_place.sql · 48-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L48-L85) · [docs/11-agency-system.md · 11-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L19) · [docs/12-operations.md · 37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L37) · [components/Panel.tsx · 72-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L72-L82)

## P06   /   Encontrar inmuebles en el catálogo

Web pública. Entender qué conjunto se consulta y por qué una búsqueda puede diferir de la lista interna de interesados.

```mermaid
flowchart LR
    A["Abrir catálogo"] --> B["Buscar y filtrar"] --> C["Revisar opciones"] --> D["Abrir referencia"]
```

**BPMN 2.0 · Explorar el catálogo público**

![Proceso P06](BPMN/SVG/P06.svg)

[Abrir el modelo P06](BPMN/P06.bpmn) · [Ampliar el gráfico](BPMN/SVG/P06.svg)

Para una marca conocida, la fuente depende de la configuración. Un error al leer una base configurada no activa la carga desde el archivo.

**Alcance y cautelas.** El visitante puede abrir una referencia desde los resultados. El diagrama muestra una búsqueda. Un nuevo filtro vuelve a calcular la lista.

El buscador y las coincidencias manejan distinto un precio faltante. En la web pública sin base puede aparecer el archivo de muestra. Las vistas de ensayo del loteo tienen rutas propias.

[lib/tenants.ts · 30-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L44) · [components/Explorer.tsx · 13-32](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Explorer.tsx#L13-L32) · [lib/insights.ts · 82-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L82-L87) · [lib/insights.ts · 99-123](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L123) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44)

## P07   /   Leer, consultar e imprimir la ficha

Web pública. Comprender el inmueble y comenzar una consulta identificable.

```mermaid
flowchart LR
    A["Abrir referencia"] --> B["Revisar datos"] --> C["Elegir consulta"] --> D["Pasar a WhatsApp"]
```

**BPMN 2.0 · Consultar, compartir o imprimir**

![Proceso P07](BPMN/SVG/P07.svg)

[Abrir el modelo P07](BPMN/P07.bpmn) · [Ampliar el gráfico](BPMN/SVG/P07.svg)

Se representa una acción por visita a la ficha. La acción de consulta aparece para disponible o consultada. Esta última etiqueta no forma parte del tipo SQL de estado del inmueble.

**Alcance y cautelas.** Compartir e imprimir están fuera del control de estado del botón Consultar. La impresión y el envío se completan fuera del sitio.

Una ficha reservada o cerrada puede conservar Compartir. La vista pública admite la etiqueta «consultada», ausente del catálogo de cuatro estados de la tabla de inmuebles.

[app/\[tenant\]/\[ref\]/page.tsx · 25-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L25-L35) · [components/Ficha.tsx · 20-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L20-L51) · [components/Ficha.tsx · 67-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L67-L83) · [lib/public.ts · 83-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L83-L87) · [components/Actions.tsx · 8-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L8-L20)

## P08   /   Responder enviando una ficha

Web, panel y canal externo. Reducir la repetición de fotos y datos en cada respuesta. Es la necesidad priorizada en la encuesta.

```mermaid
flowchart LR
    A["Identificar pedido"] --> B["Seleccionar ficha"] --> C["Preparar texto"] --> D["Enviar por fuera"]
```

**BPMN 2.0 · Preparar y enviar una ficha**

![Proceso P08](BPMN/SVG/P08.svg)

[Abrir el modelo P08](BPMN/P08.bpmn) · [Ampliar el gráfico](BPMN/SVG/P08.svg)

Se toma la pantalla Mandar como punto de partida. Copiar es una salida distinta de abrir el canal. La vista previa en el panel es otra vía de preparación.

**Alcance y cautelas.** El envío depende del operador. La aplicación no acredita entrega ni lectura. Marcar un aviso en P11 es una acción independiente.

Se reprodujo una venta cerrada compartible con texto de venta y sin estado. También hay ofertas de propiedades ocultas desde otros accesos. Revisar la ficha antes de usar el mensaje.

[docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) · [components/SendList.tsx · 9-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L9-L31) · [lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87) · [components/Panel.tsx · 272-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L272-L291) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

## P09   /   Reservar, cerrar y volver a ofrecer

Panel conectado. Actualizar la disponibilidad comercial, separándola de la visibilidad web y del importe privado de cierre.

```mermaid
flowchart LR
    A["Revisar operación"] --> B["Elegir estado"] --> C["Registrar cambio"] --> D["Revisar cierre"]
```

**BPMN 2.0 · Cambiar disponibilidad y registrar el cierre**

![Proceso P09](BPMN/SVG/P09.svg)

[Abrir el modelo P09](BPMN/P09.bpmn) · [Ampliar el gráfico](BPMN/SVG/P09.svg)

El panel permite reservar, volver a disponible o cerrar según la operación. Cambiar de estado limpia el monto vigente y sólo los cierres reciben fecha de cierre.

**Alcance y cautelas.** El importe de una venta es opcional y se actualiza aparte. Se muestra el guardado aceptado. La captura de importes con decimales presenta el defecto H01.

La interfaz no exige una reserva previa. No se encontró un contrato de reserva con titular, vencimiento o seña. Cambiar la operación en Editar puede dejar un estado incompatible. Guardar el importe privado tampoco compara la versión anterior del importe.

[components/Panel.tsx · 100-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L100-L117) · [components/Panel.tsx · 276-287](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L287) · [supabase/migrations/0002_summary.sql · 6-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83) · [docs/11-agency-system.md · 124-126](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L124-L126)

## P10   /   Registrar y eliminar interesados

Panel conectado. Representar una búsqueda y recuperar a quién podría interesar una propiedad.

```mermaid
flowchart LR
    A["Abrir Interesados"] --> B["Cargar necesidad"] --> C["Guardar registro"] --> D["Consultar o borrar"]
```

**BPMN 2.0 · Alta y eliminación de interesados**

![Proceso P10](BPMN/SVG/P10.svg)

[Abrir el modelo P10](BPMN/P10.bpmn) · [Ampliar el gráfico](BPMN/SVG/P10.svg)

El alta conserva persona y búsqueda en la misma fila. La captura asocia Locales con alquiler y el resto de los grupos visibles con venta. El teléfono es opcional.

**Alcance y cautelas.** El borrado necesita confirmación. El diagrama describe la baja en la aplicación y no presupone cambios en las planillas o las conversaciones externas.

Faltan zona y edición de la búsqueda en el recorrido inspeccionado. No se acredita la importación de la planilla ni el registro automático desde WhatsApp. Los puntos decimales se eliminan.

[components/Panel.tsx · 31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L31) · [components/Panel.tsx · 141-169](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L169) · [components/Panel.tsx · 295-319](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L295-L319) · [supabase/migrations/0001_panel.sql · 39-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L60) · [supabase/migrations/0001_panel.sql · 143-158](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L143-L158)

## P11   /   Cruzar oferta y demanda y marcar avisos

Panel conectado. Saber a quién escribirle y evitar repetir una marca de aviso por la misma referencia.

```mermaid
flowchart LR
    A["Comparar criterios"] --> B["Listar pendientes"] --> C["Abrir el mensaje"] --> D["Marcar aviso"]
```

**BPMN 2.0 · Evaluar una coincidencia y registrar el aviso**

![Proceso P11](BPMN/SVG/P11.svg)

[Abrir el modelo P11](BPMN/P11.bpmn) · [Ampliar el gráfico](BPMN/SVG/P11.svg)

Se evalúa una pareja de inmueble e interesado. Las reglas de compatibilidad se detallan en el árbol de decisión. Para avisar omite ocultas y parejas ya registradas.

**Alcance y cautelas.** Se puede marcar el aviso sin abrir WhatsApp. La marca no distingue una versión nueva de la oferta. Una escritura fallida puede revertir la marca en pantalla.

Una rebaja o un reingreso no distingue versiones en la clave del aviso. Un precio por hectárea puede compararse como total. Hay accesos que no aplican el control de ocultas.

[lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [components/Panel.tsx · 56-62](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L62) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166)

## P12   /   Preparar publicaciones y videos

Panel conectado. Reutilizar la ficha para armar material y distinguir editar, descargar, aprobar y publicar.

```mermaid
flowchart LR
    A["Elegir propiedad"] --> B["Elegir momento"] --> C["Ordenar fotos"] --> D["Descargar pieza"]
```

**BPMN 2.0 · Componer y exportar contenido**

![Proceso P12](BPMN/SVG/P12.svg)

[Abrir el modelo P12](BPMN/P12.bpmn) · [Ampliar el gráfico](BPMN/SVG/P12.svg)

Se ilustra una edición con guardado y descarga. El guardado automático de preferencias y la exportación son acciones distintas. La rama de fallo termina en el intento observado.

**Alcance y cautelas.** Sin imágenes se detectó un fallo de apertura. Elegir una pieza de rebaja o cierre no prueba el hecho comercial. La publicación en redes queda fuera del editor.

Con cero fotos se observó un fallo de apertura. La pieza abierta puede conservar un precio anterior. Un guardado fallido puede dejar información visible sólo en memoria.

[components/Panel.tsx · 212-221](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L212-L221) · [components/ContentStudio.tsx · 90-121](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L90-L121) · [components/ContentStudio.tsx · 198-237](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L237) · [docs/11-agency-system.md · 70-74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L70-L74) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73)

## P13   /   Loteos y pieza «Desde arriba»

Función y demostración. Separar la oferta de un lote, el plano ilustrativo sobre una foto y el contorno que se utiliza al generar material aéreo.

```mermaid
flowchart LR
    A["Identificar predio"] --> B["Revisar contorno"] --> C["Confirmar terreno"] --> D["Preparar pieza"]
```

**BPMN 2.0 · Lotes de la ficha y pieza aérea**

![Proceso P13](BPMN/SVG/P13.svg)

[Abrir el modelo P13](BPMN/P13.bpmn) · [Ampliar el gráfico](BPMN/SVG/P13.svg)

Son dos recorridos independientes. La vista pública representa lotes sobre una foto. La otra ruta corresponde a marcar un terreno en el editor para crear la pieza aérea.

**Alcance y cautelas.** Dejar pendiente una parcela dudosa es el criterio documental. Al confirmar, la aplicación puede modificar también el destino de la ficha. La incidencia H25 sigue abierta.

En la prueba local con parcela simulada, el destino del lote de 560 m² se movió unos 100 m. El repo pide confirmar qué parcelas se venden. La demo 3D no demuestra inventario real.

[components/Lots.tsx · 4-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Lots.tsx#L4-L24) · [lib/public.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L6-L15) · [components/PlaceEditor.tsx · 162-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L162-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323) · [ESTADO.md · 8-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L8-L10)

## P14   /   Interpretar el resumen de actividad

Panel conectado. Determinar qué mide cada cifra y qué no puede deducirse de ella.

```mermaid
flowchart LR
    A["Leer inventario"] --> B["Contar cierres"] --> C["Comparar demanda"] --> D["Revisar actividad"]
```

**BPMN 2.0 · Calcular e interpretar el resumen**

![Proceso P14](BPMN/SVG/P14.svg)

[Abrir el modelo P14](BPMN/P14.bpmn) · [Ampliar el gráfico](BPMN/SVG/P14.svg)

La secuencia ilustra las operaciones del cálculo, sin exigir una consulta independiente por indicador. El resumen compara totales por grupo y cuenta estados actuales.

**Alcance y cautelas.** Las ventas reabiertas pueden cambiar el resultado anual. El monto de ventas no representa comisiones ni ingresos de Coevo. Se muestran hasta doce movimientos recientes.

La reapertura modifica la cifra anual. El resumen por grupo no representa coincidencias exactas. El historial de actividad no detalla cada campo modificado. Los clics o mensajes entregados no forman parte de esa suma.

[components/Panel.tsx · 211-213](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L211-L213) · [lib/summary.ts · 9-26](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L26) · [supabase/migrations/0004_place.sql · 99-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L99-L112) · [supabase/migrations/0002_summary.sql · 10-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L10-L16)

## P15   /   Portales y seguimiento fuera del sistema

Documentado o propuesto. Delimitar el trabajo ofrecido como servicio que todavía no cuenta con un flujo operativo completo comprobable en la aplicación.

```mermaid
flowchart LR
    A["Ficha de agencia"] --> B["Intervención de Coevo"] --> C["Carga manual"] --> D["Portal externo"]
```

**BPMN 2.0 · Actualización de portales y simulación de Avisame**

![Proceso P15](BPMN/SVG/P15.svg)

[Abrir el modelo P15](BPMN/P15.bpmn) · [Ampliar el gráfico](BPMN/SVG/P15.svg)

El recorrido superior representa el reparto de trabajo previsto para Coevo, no una publicación externa verificada. El segundo es una demostración independiente del producto.

**Alcance y cautelas.** El repositorio no acredita sincronización automática con portales ni creación de interesados desde el formulario simulado. El alta conectada se documenta en P10.

Los documentos difieren en la etapa de Avisame. La página de resultados para el propietario, el bot, la integración de CRM y el alta autónoma aparecen como planes. No hay prueba aquí de su uso en producción.

[docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [docs/11-agency-system.md · 36-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L36-L45) · [docs/11-agency-system.md · 117-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L117-L131) · [components/Arrive.tsx · 19-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Arrive.tsx#L19-L44) · [docs/07-open-decisions.md · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L14-L21)

### Relaciones entre los registros

Esquema parcial de las migraciones operativas. Una línea continua sigue una clave foránea. La línea discontinua muestra una asociación lógica utilizada al leer la información.

```mermaid
flowchart LR
    N0["auth.users"]
    N1["memberships"]
    N2["tenants"]
    N3["leads"]
    N4["told"]
    N5["listings"]
    N6["statuses"]
    N7["content"]
    N8["listing_changes"]
    N9["status_changes"]
    N0 --> N1
    N2 --> N1
    N2 --> N3
    N3 --> N4
    N2 --> N5
    N2 --> N6
    N2 --> N7
    N2 --> N8
    N2 --> N9
    N5 -.-> N6
```

**Una identidad por agencia y referencia.** La consulta asocia listings con statuses por agencia y referencia. Una ficha puede carecer de fila de estado. El valor disponible se completa al leerla. La tabla statuses referencia la agencia y no tiene una clave foránea compuesta hacia listings.

**Interesado y constancia de aviso.** Cada interesado se asocia a una agencia. Puede tener varias marcas told, una por referencia. El vínculo con el interesado es físico y en cascada. La referencia de la oferta en told es texto.

**Geometría y material.** Fotos, unidades del loteo y contorno se almacenan dentro de la ficha. Los archivos viven aparte. La composición se vincula lógicamente por agencia y referencia. El dibujo simplifica columnas y omite asociaciones lógicas adicionales.

[supabase/migrations/0001_panel.sql · 7-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L7-L73) · [supabase/migrations/0003_listings.sql · 17-50](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L50) · [supabase/migrations/0004_place.sql · 23-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L23-L24) · [supabase/migrations/0004_place.sql · 89-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L89-L112)

### Qué viaja entre la web y el panel

Dependencias actuales de lectura y escritura. El sentido de las flechas indica qué componente utiliza el siguiente. No se representan procesos de fondo, integraciones ni servicios futuros.

```mermaid
flowchart LR
    N0["Web pública"]
    N1["public_listings"]
    N2["PostgreSQL"]
    N3["Panel conectado"]
    N4["my_panel"]
    N5["Funciones de escritura"]
    N6["Subida de fotos"]
    N7["Storage"]
    N8["Editor de mapa"]
    N9["Georef y ARBA"]
    N10["Enlace de mensaje"]
    N11["WhatsApp externo"]
    N0 --> N1
    N1 --> N2
    N3 --> N4
    N4 --> N2
    N3 --> N5
    N5 --> N2
    N3 --> N6
    N6 --> N7
    N8 --> N9
    N10 --> N11
```

**Qué conviene medir primero.** La ficha busca su referencia en la colección pública y el panel pide un conjunto amplio. El cruce se calcula en el cliente. Medir carga por agencia antes de decidir si se separan consultas, procesos o servidores.

**Evidencia de la prueba anterior.** Con 1.000 fichas y 5.000 interesados simulados, el catálogo para resolver una ficha devolvió 728.341 bytes y el panel unos 1,88 MB. El cruce completo representa hasta 5 millones de pares. Es una prueba local, sin latencia de producción.

**Qué depende de una definición comercial.** La publicación y el retiro condicionan la caché. Los permisos condicionan la separación de información. La historia de cierres condiciona los informes. Un clic en WhatsApp no alimenta por sí solo una bandeja de conversaciones.

[lib/tenants.ts · 30-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L44) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [supabase/migrations/0004_place.sql · 89-114](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L89-L114) · [components/Panel.tsx · 56-59](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L59) · [lib/land.ts · 16-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/land.ts#L16-L17) · [lib/public.ts · 83-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L83-L87)

## Cómo se elige una pareja pendiente

Esta lógica corresponde al panel conectado. Es una lectura del código actual. No constituye una política de ventas aprobada. El recorrido parte de una ficha y una búsqueda ya cargadas en el panel.

```mermaid
flowchart TD
    Q1{"¿Está publicada?"} -->|No| X1["Se omite de Para avisar."]
    Q1 -->|Sí| Q2
    Q2{"¿Su estado permite ofrecerla?"} -->|No| X2["Se excluye la reserva, venta o alquiler cerrado."]
    Q2 -->|Sí| Q3
    Q3{"¿Coinciden el grupo y la operación?"} -->|No| X3["No coincide con el pedido anotado."]
    Q3 -->|Sí| Q4
    Q4{"¿Cumple el rango de superficie solicitado?"} -->|No| X4["Se descarta si falta la medida requerida o está fuera de rango."]
    Q4 -->|Sí| Q5
    Q5{"¿Pasa el filtro de presupuesto aplicado?"} -->|No| X5["Un valor USD reconocido superior al tope excluye el par."]
    Q5 -->|Sí| Q6
    Q6{"¿El par sigue sin la marca de aviso?"} -->|No| X6["La marca excluye ese mismo par."]
    Q6 -->|Sí| R["La pareja aparece en Para avisar"]
```

Si no hay límites de superficie, el dato faltante no excluye el par. Si hay presupuesto pero el precio no se reconoce como USD, el comparador lo deja pasar. La unidad por hectárea tampoco se multiplica automáticamente por la superficie.

[components/Panel.tsx · 56-58](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L58) · [lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [lib/insights.ts · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L14-L21) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187)

## Qué se registra al enviar por WhatsApp

La secuencia muestra una combinación posible de acciones. Abrir WhatsApp y marcar el aviso son independientes. El panel no requiere una respuesta del canal externo para guardar la marca. El envío se incluye como acción humana opcional.

```mermaid
sequenceDiagram
    participant A as Operador
    participant B as Panel
    participant C as WhatsApp
    participant D as Base de datos
    A->>B: Abre el interesado y elige Escribirle
    B-->>A: Muestra texto, datos y enlace
    opt Abrir el canal externo
    A->>B: Elige Abrir WhatsApp
    B->>C: Abre wa.me con el texto preparado
    A->>C: Decide si envía en la aplicación externa
    end
    opt Marcar el aviso de forma independiente
    A->>B: Puede pulsar Ya le avisé
    B->>D: Solicita registrar el par mediante mark_told
    D-->>B: Devuelve resultado de la escritura
    end
```

[components/Panel.tsx · 137-139](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L137-L139) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 325-332](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L332) · [lib/session.ts · 60-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/session.ts#L60-L83) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166)

## Arquitectura propuesta · Arquitectura objetivo de Coevo

Diseño propuesto para la próxima versión. Los procesos BPMN se basan en 21a9866 y en la documentación de la agencia. Este anexo explica qué habría que cambiar y cómo comprobar el resultado.

```mermaid
flowchart LR
    N0["Navegador"]
    N1["Clerk"]
    N2["Entrada redundante"]
    N3["NGINX × 2 o más"]
    N4["Next.js × 2 o más"]
    N5["API × 2 o más"]
    N6["Archivos privados"]
    N7["Acceso SQL al líder"]
    N8["PostgreSQL + PostGIS"]
    N9["Procesos de fondo"]
    N0 --> N1
    N0 --> N2
    N2 --> N3
    N3 --> N4
    N3 --> N5
    N4 --> N5
    N5 --> N6
    N5 --> N7
    N7 --> N8
    N9 --> N7
```

**Decisiones solicitadas.** Proxy reverso, autenticación con Clerk, frontend y backend separados, PostgreSQL con PostGIS, servicios propios en contenedores Docker y tolerancia a fallas. El objetivo inicial propuesto es soportar la pérdida de un nodo sin entregar datos ajenos ni confirmar dos veces una operación.

**Decisiones de diseño propuestas.** Conservar Next.js y MapLibre. Crear una API TypeScript independiente y modular. Usar NGINX, una entrada redundante y Docker Swarm como opción concreta para producción. Mantener PostgreSQL fuera del ciclo de reemplazo de los servicios sin estado. Clerk es un proveedor externo.

**Cómo leer el flujo.** Las flechas indican quién invoca a quién. El navegador inicia sesión con Clerk. NGINX distribuye web y API bajo un mismo origen. Next.js también puede pedir datos al backend en el servidor. La API valida la identidad y decide qué datos devuelve. Las tareas diferidas pueden empezar con una tabla de trabajos.

**Alcance y límites.** Dos instancias en un mismo servidor no cubren una pérdida de máquina. El diseño requiere distribución en dominios de falla, capacidad de reserva y ensayos. Una caída regional completa necesita un plan adicional. No se han instalado servicios ni cambiado datos.

**Base actual.** [lib/tenants.ts · 30-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L44) · [components/Live.tsx · 8-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Live.tsx#L8-L16) · [lib/session.ts · 60-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/session.ts#L60-L83)

**Documentación técnica.** [Docker · servicios replicados](https://docs.docker.com/engine/swarm/services/) · [NGINX · proxy HTTP](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) · [Clerk · validación en servidor](https://clerk.com/docs/reference/backend/authenticate-request)

## Arquitectura propuesta · Conmutación y recuperación de datos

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
