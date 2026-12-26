# Historias de usuario y reglas de negocio | Coevo Inmobiliarias

Revisión del 24 de diciembre de 2026. Rama main, versión 21a9866. Se volvieron a ejecutar las 67 pruebas del proyecto en local, todas satisfactorias. Se añadieron contrastes en memoria de precio, estado y resumen, sin escribir en la base real ni enviar mensajes.

La etiqueta de una historia indica la evidencia que motivó su redacción. En Código y Prueba, el escenario describe el resultado observado o deducido. En Relato, Brecha, Manual, Decisión o Propuesta sirve para validar con el equipo. No se atribuyen historias textuales a Romero ni se asume que un comportamiento defectuoso sea una política deseada.

| Evidencia | Interpretación |
| --- | --- |
| Relato | Síntesis de lo declarado en la encuesta. No es la respuesta original ni una frecuencia medida por el sistema. |
| Decisión | Criterio escrito por el equipo del proyecto. Puede diferir de la implementación o seguir pendiente de aceptación por Romero. |
| Manual | Acción fuera de la aplicación o procedimiento operativo documentado. Su cumplimiento real no se verificó. |
| Código | Comportamiento leído en pantalla, lógica o migración vigente. No certifica que alguien lo use en producción. |
| Prueba | Comportamiento respaldado por un caso ejecutado. El alcance se limita a la condición indicada. |
| Brecha | Desacuerdo entre capas, evidencia contradictoria o necesidad no cubierta. La solución sigue abierta. |
| Propuesta | Intención de los documentos o hipótesis de organización indicada expresamente. No equivale a una función entregada. |

## P01   /   El trabajo comercial de Romero

Reconstruir cómo se presentan las propiedades y por qué se repite el trabajo. Para esta secuencia se usa la síntesis de la encuesta del 18/12/2026.

[docs/06-discovery-form.md · 45-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56) · [docs/01-product.md · 12-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/01-product.md#L12-L21) · [docs/07-open-decisions.md · 7-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L7-L9) · [docs/11-agency-system.md · 9-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L22)

**RN01 · Relato.** La automatización prioritaria en la respuesta abierta es enviar la ficha. Mapa, videos y web corresponden a la selección de tres deseos para 2027.

[docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56)

**RN02 · Relato.** WhatsApp, Instagram, carteles, recomendaciones y oficina son entradas declaradas. Una consulta puede existir fuera de la aplicación.

[docs/06-discovery-form.md · 50-52](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L50-L52)

**RN03 · Decisión.** Coevo planteó un servicio con carga y soporte, y operación compartida. El alcance comercial, el precio y las personas del piloto aún requieren confirmación.

[docs/07-open-decisions.md · 7-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L7-L9) · [docs/07-open-decisions.md · 30-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L30-L31) · [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144) · [docs/11-agency-system.md · 9-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L19)

### HU01 · P01 · Relato

**Como integrante de Romero quiero reutilizar la ficha para responder sin volver a reunir fotos y datos.**

- **Dado** una consulta sobre un inmueble.
- **Cuando** se prepara la respuesta.
- **Entonces** contrastar los datos pedidos con la ficha y registrar qué hubo que completar a mano.

RN01 · [docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56)

### HU02 · P01 · Relato

**Como integrante de la inmobiliaria quiero ubicar y clasificar mi inventario para poder mostrarlo en conjunto.**

- **Dado** las propiedades que la agencia reconoce como vigentes.
- **Cuando** se consulta el mapa.
- **Entonces** cotejar el universo visible y la clasificación con el inventario confirmado por la agencia.

RN01, RN03 · [docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) · [docs/07-open-decisions.md · 7-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L7-L9) · [docs/07-open-decisions.md · 30-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L30-L31) · [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144) · [docs/11-agency-system.md · 9-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L19)

## P02   /   Agencia, invitación y entrada al panel

Distinguir la configuración de la agencia, la identidad de una persona y el acceso a sus datos.

[docs/12-operations.md · 61-79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L79) · [lib/tenants.ts · 20-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L20-L36) · [app/\[tenant\]/panel/page.tsx · 16-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/panel/page.tsx#L16-L27) · [components/Access.tsx · 63-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Access.tsx#L63-L82) · [test/access.test.ts · 21-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L46)

**RN04 · Código.** Cada agencia tiene un identificador y un slug único. Una persona puede relacionarse con distintas agencias mediante pares usuario y agencia.

[supabase/migrations/0001_panel.sql · 7-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L7-L19)

**RN05 · Código.** Se guardan los roles agency y coevo. Las operaciones revisadas verifican pertenencia. La etiqueta por sí sola no demuestra separación de atribuciones entre ambos roles.

[supabase/migrations/0001_panel.sql · 76-78](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L76-L78) · [supabase/migrations/0001_panel.sql · 116-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L116-L122) · [supabase/migrations/0004_place.sql · 50-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L50-L55) · [test/access.test.ts · 21-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L45)

**RN06 · Manual.** Invitar y asignar una membresía son pasos separados. En desarrollo sin base se habilita un panel de muestra. En producción sin base la ruta de panel responde 404.

[docs/12-operations.md · 61-66](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L66) · [app/\[tenant\]/panel/page.tsx · 16-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/panel/page.tsx#L16-L27)

### HU03 · P02 · Código

**Como miembro invitado quiero abrir el panel de mi agencia para operar su inventario.**

- **Dado** una sesión vinculada con la agencia.
- **Cuando** se consulta el panel conectado.
- **Entonces** se recuperan su identidad y los datos de esa agencia.

RN04, RN05 · [supabase/migrations/0001_panel.sql · 7-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L7-L19) · [supabase/migrations/0001_panel.sql · 76-78](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L76-L78) · [supabase/migrations/0001_panel.sql · 116-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L116-L122) · [supabase/migrations/0004_place.sql · 50-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L50-L55) · [test/access.test.ts · 21-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L45)

### HU04 · P02 · Prueba

**Como integrante de una agencia quiero que cada equipo trabaje con su propia cartera.**

- **Dado** una cuenta sin membresía para la agencia solicitada.
- **Cuando** la prueba consulta el panel de esa agencia.
- **Entonces** no se obtiene la cartera de la agencia ajena.

RN05 · [supabase/migrations/0001_panel.sql · 76-78](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L76-L78) · [supabase/migrations/0001_panel.sql · 116-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L116-L122) · [supabase/migrations/0004_place.sql · 50-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L50-L55) · [test/access.test.ts · 21-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L45)

### HU05 · P02 · Manual

**Como operador de Coevo quiero incorporar una inmobiliaria para preparar su sitio.**

- **Dado** una segunda marca.
- **Cuando** se contrastan los pasos de incorporación.
- **Entonces** se identifican cambios de configuración, archivos, registros e invitaciones. El alta autónoma queda pendiente.

RN06 · [docs/12-operations.md · 61-66](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L66) · [app/\[tenant\]/panel/page.tsx · 16-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/panel/page.tsx#L16-L27)

## P03   /   Alta a partir de texto o carga manual

Transformar el texto disponible en una ficha revisable. La lectura automática se basa en expresiones del código.

[components/EditListing.tsx · 27-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L27-L45) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93) · [lib/draft.ts · 39-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L69) · [supabase/migrations/0003_listings.sql · 17-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L37) · [ESTADO.md · 18](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L18)

**RN07 · Código.** El borrador interpreta como alquiler una coincidencia del patrón de alquiler y en otro caso elige venta. Si no identifica el tipo, el alta puede partir de casa.

[lib/draft.ts · 39-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L55) · [components/EditListing.tsx · 30-38](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L38)

**RN08 · Código.** La lista de faltantes varía por tipo y puede advertir falta de precio, fotos o superficie. Advertencia y obligatoriedad al guardar son controles diferentes.

[lib/draft.ts · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L61-L69) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93)

**RN09 · Código.** La base admite campo, lote, loteo, casa, departamento y local. Título y zona tienen entre 1 y 80 caracteres tras recortar. Se admite venta o alquiler.

[supabase/migrations/0003_listings.sql · 17-28](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L28)

### HU06 · P03 · Código

**Como operador quiero pegar el aviso existente para aprovechar su información.**

- **Dado** un texto sobre un campo.
- **Cuando** se pulsa Seguir.
- **Entonces** aparece una propuesta editable con los datos reconocidos y advertencias según el texto.

RN07, RN08 · [lib/draft.ts · 39-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L55) · [components/EditListing.tsx · 30-38](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L38) · [lib/draft.ts · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L61-L69) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93)

### HU07 · P03 · Código

**Como operador quiero iniciar la carga aunque todavía no tenga una descripción preparada.**

- **Dado** un inicio sin texto.
- **Cuando** se continúa manualmente.
- **Entonces** se abre el formulario y puede completarse el inmueble. Al guardar sin punto se solicita ubicación.

RN08, RN09 · [lib/draft.ts · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L61-L69) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93) · [supabase/migrations/0003_listings.sql · 17-28](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L28)

### HU08 · P03 · Brecha

**Como operador quiero distinguir lo confirmado de lo supuesto para evitar publicar datos falsos.**

- **Dado** un aviso que niega el alquiler o menciona gastronomía.
- **Cuando** se interpreta el texto.
- **Entonces** contrastar operación y servicios contra el original. El caso auditado invalida la aceptación automática.

RN07 · [lib/draft.ts · 39-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L55) · [components/EditListing.tsx · 30-38](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L38)

## P04   /   Ubicación, contorno y precisión pública

Determinar qué lugar conserva el panel y qué referencia geográfica recibe una persona que visita la web.

[docs/12-operations.md · 31-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L37) · [components/PlaceEditor.tsx · 145-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L145-L174) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [lib/public.ts · 29-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L29-L37) · [lib/camera.ts · 35-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/camera.ts#L35-L36)

**RN10 · Código.** Se conservan cinco niveles. Exacto usa radio 0, cercanía 500 m, paraje y zona 2.000 m y partido 8.000 m. El radio es una representación gráfica.

[lib/public.ts · 29-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L29-L45)

**RN11 · Código.** El contorno admite fuentes arba o mano y entre 1 y 60 anillos. La consulta pública enumera los datos que devuelve y omite outline.

[supabase/migrations/0004_place.sql · 7-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L7-L24) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [docs/12-operations.md · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L35)

**RN12 · Prueba.** Las indicaciones dependen de que la ubicación sea exacta. Un nivel de precisión designa lo que se muestra, sin verificar por sí mismo la calidad del punto.

[lib/camera.ts · 35-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/camera.ts#L35-L36) · [test/camera.test.ts · 9-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/camera.test.ts#L9-L17)

### HU09 · P04 · Código

**Como operador quiero indicar un paraje para mostrar la zona sin entregar el punto privado.**

- **Dado** un campo con nivel paraje.
- **Cuando** se solicita la ficha pública.
- **Entonces** se muestra la referencia de paraje, con círculo de 2 km y sin contorno privado en la respuesta.

RN10, RN11 · [lib/public.ts · 29-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L29-L45) · [supabase/migrations/0004_place.sql · 7-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L7-L24) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [docs/12-operations.md · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L35)

### HU10 · P04 · Prueba

**Como visitante quiero reconocer si puedo usar la ubicación para llegar.**

- **Dado** una propiedad aproximada y otra exacta.
- **Cuando** se comparan sus fichas.
- **Entonces** la acción Cómo llegar corresponde sólo a la exacta.

RN12 · [lib/camera.ts · 35-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/camera.ts#L35-L36) · [test/camera.test.ts · 9-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/camera.test.ts#L9-L17)

### HU11 · P04 · Manual

**Como operador quiero continuar la localización si falla la fuente externa.**

- **Dado** una búsqueda sin resultado utilizable.
- **Cuando** se opta por la vía manual.
- **Entonces** se puede marcar el punto y dibujar el contorno. Sigue pendiente confirmar su exactitud.

RN11 · [supabase/migrations/0004_place.sql · 7-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L7-L24) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [docs/12-operations.md · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L35)

## P05   /   Guardar, publicar y retirar una ficha

Pasar del formulario al inventario y comprobar su efecto en la web.

[components/EditListing.tsx · 67-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L67-L93) · [components/EditListing.tsx · 142-148](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L142-L148) · [supabase/migrations/0004_place.sql · 48-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L48-L85) · [docs/11-agency-system.md · 11-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L19) · [docs/12-operations.md · 37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L37) · [components/Panel.tsx · 72-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L72-L82)

**RN13 · Código.** La referencia es única por agencia. Las altas evitan nombres de rutas y agregan sufijo ante colisión. En edición se contrasta la marca temporal de la ficha.

[supabase/migrations/0003_listings.sql · 17-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L22) · [supabase/migrations/0004_place.sql · 55-76](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L55-L76) · [test/listings.test.ts · 46-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L46-L51)

**RN14 · Código.** Se admiten hasta 30 fotos y 12 datos destacados. El panel prepara las fotos para su carga. Eliminar el vínculo con la ficha no elimina el objeto.

[supabase/migrations/0003_listings.sql · 2-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L2-L15) · [supabase/migrations/0003_listings.sql · 141-143](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L141-L143) · [docs/12-operations.md · 37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L37) · [components/EditListing.tsx · 70-79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L70-L79)

**RN15 · Brecha.** La guía asigna la aprobación a la agencia. El alta inicia con publicación activa y la función recibe un indicador de visibilidad. No hay una etapa de aprobación registrada en ese flujo.

[docs/11-agency-system.md · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L14) · [components/EditListing.tsx · 30-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L37) · [supabase/migrations/0004_place.sql · 67-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L67-L85) · [test/listings.test.ts · 33-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L33-L45)

### HU12 · P05 · Prueba

**Como operador quiero retirar una ficha para que deje de verse en el catálogo.**

- **Dado** una ficha publicada.
- **Cuando** se desmarca la visibilidad y se guarda.
- **Entonces** la consulta pública nueva la omite y la referencia se conserva en el panel.

RN15 · [docs/11-agency-system.md · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L14) · [components/EditListing.tsx · 30-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L37) · [supabase/migrations/0004_place.sql · 67-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L67-L85) · [test/listings.test.ts · 33-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L33-L45)

### HU13 · P05 · Prueba

**Como operador quiero detectar una edición simultánea de la misma ficha.**

- **Dado** dos personas que abren la misma versión.
- **Cuando** la segunda guarda después de la primera.
- **Entonces** la segunda escritura de la ficha recibe conflicto de versión.

RN13 · [supabase/migrations/0003_listings.sql · 17-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L22) · [supabase/migrations/0004_place.sql · 55-76](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L55-L76) · [test/listings.test.ts · 46-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L46-L51)

### HU14 · P05 · Brecha

**Como agencia quiero identificar quién autorizó publicar el inmueble.**

- **Dado** una ficha visible.
- **Cuando** se revisa la evidencia de publicación.
- **Entonces** la visibilidad y el registro de edición resultan insuficientes para reconstruir una aprobación separada.

RN15 · [docs/11-agency-system.md · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L14) · [components/EditListing.tsx · 30-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L37) · [supabase/migrations/0004_place.sql · 67-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L67-L85) · [test/listings.test.ts · 33-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L33-L45)

## P06   /   Encontrar inmuebles en el catálogo

Entender qué conjunto se consulta y por qué una búsqueda puede diferir de la lista interna de interesados.

[lib/tenants.ts · 30-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L44) · [components/Explorer.tsx · 13-32](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Explorer.tsx#L13-L32) · [lib/insights.ts · 82-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L82-L87) · [lib/insights.ts · 99-123](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L123) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44)

**RN16 · Código.** La consulta conectada incluye inmuebles publicados y no exige estado disponible. Si falta la fila de estado muestra disponible. Con base configurada, un fallo de consulta se diferencia del modo sin base.

[supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [lib/tenants.ts · 30-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L44)

**RN17 · Código.** Lote y loteo se agrupan como Lotes. La búsqueda interpreta límites con unidad. La comparación numérica incluye la igualdad aun para expresiones como «más de».

[lib/insights.ts · 5-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L5-L21) · [lib/insights.ts · 99-116](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L116)

**RN18 · Código.** Las sugerencias excluyen la misma referencia, vendidas y alquiladas. Priorizan grupo y superficie y pueden incluir reservadas u otra operación.

[lib/insights.ts · 82-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L82-L87) · [components/Ficha.tsx · 86-94](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L86-L94)

### HU15 · P06 · Código

**Como comprador quiero encontrar propiedades de un grupo en el mapa.**

- **Dado** un catálogo mixto.
- **Cuando** selecciono Lotes.
- **Entonces** se consideran tanto lote como loteo dentro del grupo.

RN17 · [lib/insights.ts · 5-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L5-L21) · [lib/insights.ts · 99-116](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L116)

### HU16 · P06 · Código

**Como visitante quiero consultar alternativas desde el detalle.**

- **Dado** una referencia con otras opciones.
- **Cuando** se calculan sugerencias.
- **Entonces** se muestran hasta tres, sin la propia ficha ni las vendidas o alquiladas.

RN18 · [lib/insights.ts · 82-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L82-L87) · [components/Ficha.tsx · 86-94](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L86-L94)

### HU17 · P06 · Brecha

**Como comprador quiero saber qué significa superar una superficie.**

- **Dado** una propiedad de exactamente 30 ha.
- **Cuando** se aplica «más de 30 ha».
- **Entonces** el límite actual admite la igualdad. La interpretación que se ofrecerá requiere validación.

RN17 · [lib/insights.ts · 5-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L5-L21) · [lib/insights.ts · 99-116](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L116)

## P07   /   Leer, consultar e imprimir la ficha

Comprender el inmueble y comenzar una consulta identificable.

[app/\[tenant\]/\[ref\]/page.tsx · 25-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L25-L35) · [components/Ficha.tsx · 20-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L20-L51) · [components/Ficha.tsx · 67-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L67-L83) · [lib/public.ts · 83-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L83-L87) · [components/Actions.tsx · 8-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L8-L20)

**RN19 · Código.** Cuando falta precio se muestra «Precio a consultar». Sin fotos hay un reemplazo textual. La financiación sólo se presenta si existe.

[lib/public.ts · 68](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L68) · [components/Ficha.tsx · 37-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L37-L45)

**RN20 · Código.** La ficha habilita consultar para disponible o consultada. Compartir e imprimir se sitúan fuera de esa condición. El estado «consultada» no está en el tipo SQL de estados del inmueble.

[components/Ficha.tsx · 20-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L20-L22) · [components/Ficha.tsx · 46-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L46-L51) · [supabase/migrations/0001_panel.sql · 5](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L5) · [lib/public.ts · 83-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L83-L87)

**RN21 · Código.** El QR de ficha se genera con sitio, agencia y referencia. El QR de Mandar apunta a la agencia. La acción de impresión utiliza el navegador.

[app/\[tenant\]/\[ref\]/page.tsx · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L31-L35) · [app/\[tenant\]/mandar/page.tsx · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/mandar/page.tsx#L11-L14) · [components/Actions.tsx · 20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L20)

### HU18 · P07 · Código

**Como visitante quiero iniciar una consulta sin tener que describir el inmueble.**

- **Dado** una ficha disponible.
- **Cuando** pulso Consultar.
- **Entonces** se prepara el mensaje hacia la agencia con la referencia en mayúsculas. El envío depende de mí.

RN20 · [components/Ficha.tsx · 20-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L20-L22) · [components/Ficha.tsx · 46-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L46-L51) · [supabase/migrations/0001_panel.sql · 5](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L5) · [lib/public.ts · 83-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L83-L87)

### HU19 · P07 · Código

**Como comprador quiero llevar una copia de la propiedad.**

- **Dado** una ficha pública.
- **Cuando** elijo Imprimir o PDF.
- **Entonces** se abre la impresión del navegador. El QR de esa ficha utiliza la dirección configurada.

RN21 · [app/\[tenant\]/\[ref\]/page.tsx · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L31-L35) · [app/\[tenant\]/mandar/page.tsx · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/mandar/page.tsx#L11-L14) · [components/Actions.tsx · 20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L20)

### HU20 · P07 · Código

**Como interesado quiero saber cuándo debo preguntar el valor.**

- **Dado** una propiedad sin precio publicado.
- **Cuando** abro su detalle.
- **Entonces** se informa que el precio es a consultar.

RN19 · [lib/public.ts · 68](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L68) · [components/Ficha.tsx · 37-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L37-L45)

## P08   /   Responder enviando una ficha

Reducir la repetición de fotos y datos en cada respuesta. Es la necesidad priorizada en la encuesta.

[docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) · [components/SendList.tsx · 9-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L9-L31) · [lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87) · [components/Panel.tsx · 272-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L272-L291) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

**RN22 · Código.** El mensaje saliente incorpora la operación, pero omite el estado comercial. En el sentido inverso, la consulta del visitante sí incorpora la referencia explícita.

[lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87)

**RN23 · Código.** El envío directo de Propiedades comprueba que no esté oculta. Mandar toma los resultados de búsqueda pública. El detalle de interesados usa el comparador sin ese filtro de visibilidad.

[components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 287-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L287-L291) · [components/SendList.tsx · 9-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L9-L25)

**RN24 · Código.** Con teléfono argentino reconocible se prepara el destinatario. Si no se reconoce se deja vacío. Abrir WhatsApp y marcar un aviso son acciones independientes.

[lib/phone.ts · 1-8](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/phone.ts#L1-L8) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

### HU21 · P08 · Código

**Como vendedor quiero responder con los datos y el enlace ya reunidos.**

- **Dado** una ficha vigente con financiación.
- **Cuando** pulso Copiar desde Mandar.
- **Entonces** el texto preparado incluye datos, financiación y enlace. Copiar no acredita envío.

RN22 · [lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87)

### HU22 · P08 · Brecha

**Como vendedor quiero evitar mandar como oferta una propiedad ya cerrada.**

- **Dado** un lote vendido que sigue publicado.
- **Cuando** se prepara desde Mandar.
- **Entonces** el mensaje carece de estado. Debe decidirse si se bloquea o se permite como antecedente identificado.

RN22, RN23 · [lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 287-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L287-L291) · [components/SendList.tsx · 9-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L9-L25)

### HU23 · P08 · Código

**Como operador quiero revisar el destinatario antes del envío.**

- **Dado** un interesado sin teléfono reconocible.
- **Cuando** se abre WhatsApp desde el aviso.
- **Entonces** el enlace no selecciona un teléfono y queda a cargo del operador elegirlo.

RN24 · [lib/phone.ts · 1-8](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/phone.ts#L1-L8) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

## P09   /   Reservar, cerrar y volver a ofrecer

Actualizar la disponibilidad comercial, separándola de la visibilidad web y del importe privado de cierre.

[components/Panel.tsx · 100-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L100-L117) · [components/Panel.tsx · 276-287](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L287) · [supabase/migrations/0002_summary.sql · 6-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83) · [docs/11-agency-system.md · 124-126](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L124-L126)

**RN25 · Código.** En venta, el panel ofrece vendida. En alquiler, alquilada. La función de cambio controla el estado anterior sin validar la combinación con la operación guardada por separado.

[components/Panel.tsx · 276-285](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L285) · [supabase/migrations/0002_summary.sql · 6-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L17) · [supabase/migrations/0004_place.sql · 74-81](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L74-L81) · [test/access.test.ts · 52-58](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L52-L58)

**RN26 · Código.** El valor privado es opcional y sólo se actualiza para una propiedad vendida. Si se informa debe ser positivo y menor a mil millones de USD. Cambiar de estado limpia el importe.

[supabase/migrations/0002_summary.sql · 2-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L2-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83)

**RN27 · Brecha.** La captura privada elimina los caracteres no numéricos. Se reprodujo el caso 12.500,00 guardado como 1.250.000. Es un defecto observado, sin constancia de impacto real.

[components/Panel.tsx · 111-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L111-L117) · [supabase/migrations/0002_summary.sql · 19-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L19-L25)

### HU24 · P09 · Prueba

**Como vendedor quiero registrar una reserva para informar al equipo.**

- **Dado** una ficha disponible.
- **Cuando** dos personas intentan cambiarla partiendo del mismo estado.
- **Entonces** el cambio posterior basado en el estado anterior se rechaza si éste ya cambió.

RN25 · [components/Panel.tsx · 276-285](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L285) · [supabase/migrations/0002_summary.sql · 6-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L17) · [supabase/migrations/0004_place.sql · 74-81](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L74-L81) · [test/access.test.ts · 52-58](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L52-L58)

### HU25 · P09 · Brecha

**Como integrante de la agencia quiero registrar correctamente la venta para consultar el total.**

- **Dado** un cierre de USD 12.500,00.
- **Cuando** ingreso el importe con separadores argentinos.
- **Entonces** el ensayo lo multiplicó por cien. Validar formato y precisión antes de fijar el criterio de aceptación.

RN26, RN27 · [supabase/migrations/0002_summary.sql · 2-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L2-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83) · [components/Panel.tsx · 111-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L111-L117) · [supabase/migrations/0002_summary.sql · 19-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L19-L25)

### HU26 · P09 · Prueba

**Como operador quiero conocer el efecto de volver a ofrecer una propiedad.**

- **Dado** una venta con importe registrado.
- **Cuando** se vuelve a disponible.
- **Entonces** el precio y la fecha del cierre actual se limpian. La secuencia de estados se conserva.

RN26 · [supabase/migrations/0002_summary.sql · 2-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L2-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83)

## P10   /   Registrar y eliminar interesados

Representar una búsqueda y recuperar a quién podría interesar una propiedad.

[components/Panel.tsx · 31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L31) · [components/Panel.tsx · 141-169](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L169) · [components/Panel.tsx · 295-319](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L295-L319) · [supabase/migrations/0001_panel.sql · 39-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L60) · [supabase/migrations/0001_panel.sql · 143-158](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L143-L158)

**RN28 · Código.** Nombre obligatorio de hasta 80 caracteres, teléfono opcional de hasta 30. Los límites y el presupuesto son opcionales y la base exige valores positivos si se informan.

[supabase/migrations/0001_panel.sql · 39-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L51) · [components/Panel.tsx · 295-307](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L295-L307)

**RN29 · Brecha.** El panel ofrece Campos, Lotes, Casas y Locales. Asigna alquiler para Locales y venta para el resto. La base también admite Departamentos y ambas operaciones.

[components/Panel.tsx · 31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L31) · [components/Panel.tsx · 150-156](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L150-L156) · [supabase/migrations/0001_panel.sql · 45-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L45-L46)

**RN30 · Código.** El panel multiplica las hectáreas por 10.000 y guarda metros cuadrados. Al interpretar el número elimina puntos y trata la coma como decimal. La eliminación de la persona arrastra sus avisos.

[components/Panel.tsx · 141-155](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L155) · [supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 152-158](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L152-L158) · [test/access.test.ts · 59-65](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L59-L65)

### HU27 · P10 · Código

**Como operador quiero anotar una llamada para encontrar opciones más tarde.**

- **Dado** un nombre sin teléfono.
- **Cuando** guardo una búsqueda válida.
- **Entonces** se crea la fila con origen vinculado a quien la anotó.

RN28 · [supabase/migrations/0001_panel.sql · 39-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L51) · [components/Panel.tsx · 295-307](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L295-L307)

### HU28 · P10 · Brecha

**Como operador quiero registrar qué tipo de operación pide el interesado.**

- **Dado** una solicitud de casa en alquiler.
- **Cuando** intento cargarla desde Interesados.
- **Entonces** el panel asigna venta a Casas. La intención no queda representada fielmente.

RN29 · [components/Panel.tsx · 31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L31) · [components/Panel.tsx · 150-156](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L150-L156) · [supabase/migrations/0001_panel.sql · 45-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L45-L46)

### HU29 · P10 · Prueba

**Como miembro del equipo quiero retirar un interesado que pide dejar de figurar.**

- **Dado** una persona con marcas de aviso.
- **Cuando** confirmo su eliminación en el panel conectado.
- **Entonces** se quitan su registro y las marcas dependientes en la base. La planilla externa queda fuera del alcance.

RN30 · [components/Panel.tsx · 141-155](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L155) · [supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 152-158](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L152-L158) · [test/access.test.ts · 59-65](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L59-L65)

## P11   /   Cruzar oferta y demanda y marcar avisos

Saber a quién escribirle y evitar repetir una marca de aviso por la misma referencia.

[lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [components/Panel.tsx · 56-62](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L62) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166)

**RN31 · Código.** El grupo, la operación y las cotas de superficie son filtros. La primera medida reconocida se toma en este orden, Superficie, Terreno, Desde y Cubiertos. La zona no forma parte del comparador.

[lib/match.ts · 5-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L5-L23) · [lib/insights.ts · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L14-L21)

**RN32 · Brecha.** El filtro interno compara precios que comienzan con USD extrayendo dígitos. Si no se obtiene precio, el presupuesto no lo excluye. El filtro público con tope exige valor comparable.

[lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [lib/insights.ts · 103-111](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L103-L111) · [test/match.test.ts · 19-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/match.test.ts#L19-L24)

**RN33 · Código.** Una marca se identifica por interesado y referencia. La repetición no crea otra fila. No hay versión de precio en la clave ni verificación de entrega.

[supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166) · [components/Panel.tsx · 325-332](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L332) · [components/Panel.tsx · 56-59](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L59)

### HU30 · P11 · Código

**Como asesor quiero ver los avisos pendientes para organizar mi trabajo.**

- **Dado** una oferta visible y disponible que cumple los criterios de dos interesados aún sin marcar.
- **Cuando** consulto Para avisar.
- **Entonces** esa propiedad aporta dos pares al contador.

RN31, RN33 · [lib/match.ts · 5-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L5-L23) · [lib/insights.ts · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L14-L21) · [supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166) · [components/Panel.tsx · 325-332](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L332) · [components/Panel.tsx · 56-59](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L59)

### HU31 · P11 · Brecha

**Como asesor quiero interpretar bien el presupuesto al ofrecer campos.**

- **Dado** 50 ha a USD 2.000 por ha y un máximo total de USD 5.000.
- **Cuando** se ejecuta el cruce.
- **Entonces** el ensayo lo admite pese a un valor calculado de USD 100.000. Determinar cómo se expresan ambos importes.

RN32 · [lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [lib/insights.ts · 103-111](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L103-L111) · [test/match.test.ts · 19-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/match.test.ts#L19-L24)

### HU32 · P11 · Código

**Como vendedor quiero marcar a quién ya avisé para quitar un pendiente.**

- **Dado** una pareja de referencia e interesado.
- **Cuando** se registra dos veces la misma marca.
- **Entonces** hay un único registro. Una rebaja por sí sola no genera otra pareja.

RN33 · [supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166) · [components/Panel.tsx · 325-332](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L332) · [components/Panel.tsx · 56-59](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L59)

## P12   /   Preparar publicaciones y videos

Reutilizar la ficha para armar material y distinguir editar, descargar, aprobar y publicar.

[components/Panel.tsx · 212-221](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L212-L221) · [components/ContentStudio.tsx · 90-121](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L90-L121) · [components/ContentStudio.tsx · 198-237](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L237) · [docs/11-agency-system.md · 70-74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L70-L74) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73)

**RN34 · Código.** El panel filtra por presencia de fotos. El editor distingue los momentos new, price y closed. La elección del momento no valida por sí sola una transición comercial.

[components/Panel.tsx · 215-219](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L219) · [lib/content.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/content.ts#L6-L15) · [components/ContentStudio.tsx · 198-206](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L206)

**RN35 · Código.** Se conservan estilo y referencias de fotos de la ficha. La escritura observada envía título y texto como nulos. La clave es agencia, referencia y momento.

[components/ContentStudio.tsx · 103-120](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L120) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73) · [supabase/migrations/0001_panel.sql · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L168-L174) · [components/Panel.tsx · 215-220](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220)

**RN36 · Brecha.** La selección de contenido guardada reemplaza la anterior para la misma clave. El editor intenta recuperar un guardado fallido en el próximo cambio. No usa el control de versión de la ficha.

[components/ContentStudio.tsx · 103-121](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L121) · [supabase/migrations/0001_panel.sql · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L168-L174) · [test/access.test.ts · 66-72](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L66-L72)

### HU33 · P12 · Código

**Como operador quiero reutilizar la propiedad para armar un post.**

- **Dado** una ficha con fotografías.
- **Cuando** cambio estilo y orden y el guardado se confirma.
- **Entonces** al volver a ese momento se recuperan las preferencias de fotos y estilo guardadas.

RN34, RN35 · [components/Panel.tsx · 215-219](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L219) · [lib/content.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/content.ts#L6-L15) · [components/ContentStudio.tsx · 198-206](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L206) · [components/ContentStudio.tsx · 103-120](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L120) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73) · [supabase/migrations/0001_panel.sql · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L168-L174) · [components/Panel.tsx · 215-220](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220)

### HU34 · P12 · Brecha

**Como responsable de la agencia quiero evitar anuncios comerciales incorrectos.**

- **Dado** una ficha sin cierre real.
- **Cuando** selecciono la pieza de cierre.
- **Entonces** el selector permite ese motivo. Queda por validar si se necesita un evento o autorización.

RN34 · [components/Panel.tsx · 215-219](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L219) · [lib/content.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/content.ts#L6-L15) · [components/ContentStudio.tsx · 198-206](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L206)

### HU35 · P12 · Brecha

**Como editor quiero saber si mis cambios quedaron guardados.**

- **Dado** una interrupción al guardar.
- **Cuando** vuelvo a abrir la misma pieza.
- **Entonces** contrastar la pantalla con una nueva carga desde la base. La memoria local no basta para comprobar persistencia.

RN35, RN36 · [components/ContentStudio.tsx · 103-120](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L120) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73) · [supabase/migrations/0001_panel.sql · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L168-L174) · [components/Panel.tsx · 215-220](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220) · [components/ContentStudio.tsx · 103-121](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L121) · [test/access.test.ts · 66-72](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L66-L72)

## P13   /   Loteos y pieza «Desde arriba»

Separar la oferta de un lote, el plano ilustrativo sobre una foto y el contorno que se utiliza al generar material aéreo.

[components/Lots.tsx · 4-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Lots.tsx#L4-L24) · [lib/public.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L6-L15) · [components/PlaceEditor.tsx · 162-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L162-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323) · [ESTADO.md · 8-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L8-L10)

**RN37 · Código.** La vista de lotes necesita una foto y una colección no vacía. Cuenta como libres los elementos con estado disponible. Los puntos de la forma se expresan en píxeles de la foto.

[components/Lots.tsx · 4-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Lots.tsx#L4-L24) · [lib/public.ts · 5-7](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L5-L7)

**RN38 · Brecha.** El editor de terreno para video puede devolver un punto nuevo y el panel lo incorpora en la escritura. El destino público puede cambiar si la precisión lo hace visible.

[components/PlaceEditor.tsx · 57-61](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L57-L61) · [components/PlaceEditor.tsx · 169-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L169-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323)

**RN39 · Decisión.** La guía considera tentativa la parcela sugerida. Si la agencia no la reconoce, la pieza queda sin hacer. La autorización de la imagen para exportar está pendiente.

[docs/11-agency-system.md · 72-74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L72-L74) · [ESTADO.md · 8-8](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L8-L8)

### HU36 · P13 · Código

**Como visitante quiero ver cuántos lotes figuran disponibles.**

- **Dado** una foto y unidades con estados.
- **Cuando** abro el detalle del loteo.
- **Entonces** la vista cuenta sólo los elementos disponibles y muestra su número y medida, si se informó.

RN37 · [components/Lots.tsx · 4-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Lots.tsx#L4-L24) · [lib/public.ts · 5-7](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L5-L7)

### HU37 · P13 · Brecha

**Como operador quiero preparar material sin modificar por accidente las indicaciones de llegada.**

- **Dado** un lote con destino conocido.
- **Cuando** se confirma un contorno distinto en la pieza aérea.
- **Entonces** comparar los destinos. El caso auditado cambió el enlace y exige definir si esos datos se guardan por separado.

RN38 · [components/PlaceEditor.tsx · 57-61](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L57-L61) · [components/PlaceEditor.tsx · 169-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L169-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323)

### HU38 · P13 · Decisión

**Como integrante de la agencia quiero confirmar el terreno antes de difundirlo.**

- **Dado** una parcela sugerida que no puedo reconocer.
- **Cuando** se analiza la pieza.
- **Entonces** según la guía se deja pendiente. No se ha probado una verificación automática de titularidad o lindes.

RN39 · [docs/11-agency-system.md · 72-74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L72-L74) · [ESTADO.md · 8-8](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L8-L8)

## P14   /   Interpretar el resumen de actividad

Determinar qué mide cada cifra y qué no puede deducirse de ella.

[components/Panel.tsx · 211-213](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L211-L213) · [lib/summary.ts · 9-26](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L26) · [supabase/migrations/0004_place.sql · 99-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L99-L112) · [supabase/migrations/0002_summary.sql · 10-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L10-L16)

**RN40 · Código.** El indicador de cierres del año cuenta ventas y alquileres que siguen cerrados, con fecha en el año de consulta. La suma USD usa sólo ventas. Ventas sin importe se distinguen por separado.

[lib/summary.ts · 9-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L21)

**RN41 · Código.** La comparación de demanda cuenta interesados por grupo frente a disponibles del mismo grupo. No filtra aquí por operación, zona, presupuesto o publicación.

[lib/summary.ts · 14-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L14-L25) · [components/Panel.tsx · 211-213](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L211-L213)

**RN42 · Código.** La actividad combina cuatro orígenes, ordena por fecha descendente y limita a doce. Si en una edición cambia el precio, el registro de esa escritura se clasifica como precio.

[supabase/migrations/0004_place.sql · 81-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L81-L85) · [supabase/migrations/0004_place.sql · 107-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L107-L112)

### HU39 · P14 · Código

**Como integrante de la inmobiliaria quiero saber qué ventas carecen de importe.**

- **Dado** una vendida del año sin importe.
- **Cuando** consulto Resumen.
- **Entonces** se cuenta en los cierres y se identifica sin precio. No añade un importe estimado a la suma.

RN40 · [lib/summary.ts · 9-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L21)

### HU40 · P14 · Brecha

**Como responsable quiero interpretar la demanda por tipo.**

- **Dado** una búsqueda de alquiler y una propiedad en venta del mismo grupo.
- **Cuando** veo la comparación.
- **Entonces** los dos registros pueden compartir renglón sin formar coincidencia comercial.

RN41 · [lib/summary.ts · 14-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L14-L25) · [components/Panel.tsx · 211-213](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L211-L213)

### HU41 · P14 · Código

**Como integrante del equipo quiero revisar lo último que se cambió.**

- **Dado** más de doce movimientos registrados.
- **Cuando** el panel recupera actividad.
- **Entonces** la respuesta contiene los doce más recientes entre las categorías contempladas.

RN42 · [supabase/migrations/0004_place.sql · 81-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L81-L85) · [supabase/migrations/0004_place.sql · 107-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L107-L112)

## P15   /   Portales y seguimiento fuera del sistema

Delimitar el trabajo ofrecido como servicio que todavía no cuenta con un flujo operativo completo comprobable en la aplicación.

[docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [docs/11-agency-system.md · 36-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L36-L45) · [docs/11-agency-system.md · 117-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L117-L131) · [components/Arrive.tsx · 19-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Arrive.tsx#L19-L44) · [docs/07-open-decisions.md · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L14-L21)

**RN43 · Decisión.** El reparto documentado atribuye carga y actualización manual de portales a Coevo. El tiempo por carga es una variable que el documento propone medir.

[docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [docs/07-open-decisions.md · 19-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L19-L20)

**RN44 · Propuesta.** El registro web de interesados figura en etapas distintas. El componente de demostración declara que simula el recorrido sin enviar ni guardar.

[docs/07-open-decisions.md · 19-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L19-L20) · [docs/11-agency-system.md · 125-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L125-L131) · [components/Arrive.tsx · 19-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Arrive.tsx#L19-L44)

**RN45 · Propuesta.** La importación de planilla, la integración con un CRM y las métricas para propietarios son intenciones sujetas a definición. Faltan columnas de la planilla y autorización de contacto.

[docs/11-agency-system.md · 117-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L117-L131) · [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144)

### HU42 · P15 · Manual

**Como operador de Coevo quiero mantener alineados los avisos de portales con las fichas de la inmobiliaria.**

- **Dado** un cambio de estado.
- **Cuando** se revisa el acuerdo de trabajo.
- **Entonces** la guía atribuye la tarea a Coevo. Quedan pendientes el mecanismo de notificación y la evidencia de cumplimiento.

RN43 · [docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [docs/07-open-decisions.md · 19-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L19-L20)

### HU43 · P15 · Propuesta

**Como visitante quiero dejar mis preferencias para que me contacten si aparece algo adecuado.**

- **Dado** la demostración de Avisame.
- **Cuando** se completa el recorrido simulado.
- **Entonces** se ve una simulación. Para aceptarlo como función real faltaría comprobar persistencia, permiso de contacto y gestión de la baja.

RN44 · [docs/07-open-decisions.md · 19-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L19-L20) · [docs/11-agency-system.md · 125-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L125-L131) · [components/Arrive.tsx · 19-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Arrive.tsx#L19-L44)

### HU44 · P15 · Propuesta

**Como inmobiliaria quiero conservar las búsquedas de mi planilla al cambiar de herramienta.**

- **Dado** una planilla cuyos campos aún no se confirmaron.
- **Cuando** se evalúa la importación.
- **Entonces** quedan por acordar equivalencias, duplicados y evidencia de autorización. No hay criterio cerrado de migración.

RN45 · [docs/11-agency-system.md · 117-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L117-L131) · [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144)
