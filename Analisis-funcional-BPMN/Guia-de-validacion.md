# Guía de validación funcional con la inmobiliaria

Sugerencia de trabajo. Recorrer un caso rural y uno urbano con la agencia. Para cada caso, identificar qué ocurrió, quién intervino, qué dato cambió y qué evidencia quedó. Registrar diferencias con este manual antes de elegir una solución técnica.

Material para completar en una reunión. Las preguntas no presuponen que la agencia ya haya tomado las decisiones. Usar ejemplos anonimizados.

## Punto de partida

El pedido más concreto de Romero es poder responder una consulta sin volver a reunir fotos y datos. El sistema ya prepara el mensaje y el enlace. Para saber si el trabajo se resolvió falta distinguir una ficha vigente, una respuesta preparada, un envío y un interesado que requiere seguimiento.

[docs/06-discovery-form.md · 45-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56)

## Preguntas y evidencia a pedir

### P01   /   El trabajo comercial de Romero

¿Cómo pasaron del primer mensaje a la última oferta real? Pedir un caso rural y uno urbano anonimizados. Identificar qué datos se vuelven a escribir y en qué paso se pierde tiempo.

Referencia · [docs/06-discovery-form.md · 45-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56) · [docs/01-product.md · 12-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/01-product.md#L12-L21) · [docs/07-open-decisions.md · 7-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L7-L9) · [docs/11-agency-system.md · 9-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L22)

### P02   /   Agencia, invitación y entrada al panel

¿Qué puede hacer cada persona de la inmobiliaria y cada miembro de Coevo? Pedir una matriz nominal de lectura, carga, publicación, cierre y baja, sin solicitar credenciales.

Referencia · [docs/12-operations.md · 61-79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L79) · [lib/tenants.ts · 20-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L20-L36) · [app/\[tenant\]/panel/page.tsx · 16-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/panel/page.tsx#L16-L27) · [components/Access.tsx · 63-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Access.tsx#L63-L82) · [test/access.test.ts · 21-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L46)

### P03   /   Alta a partir de texto o carga manual

¿Qué campos necesita validar la agencia para un campo, un lote, una casa, un departamento y un local? Pedir textos reales anonimizados y marcar los datos que nunca se deben deducir.

Referencia · [components/EditListing.tsx · 27-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L27-L45) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93) · [lib/draft.ts · 39-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L69) · [supabase/migrations/0003_listings.sql · 17-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L37) · [ESTADO.md · 18](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L18)

### P04   /   Ubicación, contorno y precisión pública

¿Quién confirma el acceso real, la superficie y el nivel de exposición por canal? Pedir un campo con acceso distinto del centro del predio y un loteo con varias parcelas.

Referencia · [docs/12-operations.md · 31-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L37) · [components/PlaceEditor.tsx · 145-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L145-L174) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [lib/public.ts · 29-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L29-L37) · [lib/camera.ts · 35-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/camera.ts#L35-L36)

### P05   /   Guardar, publicar y retirar una ficha

¿Quién autoriza primera publicación, cambio de precio y retiro? Presentar el caso de un operador que carga y otro que aprueba. Pedir evidencia del último retiro y de qué pasó con las fotos.

Referencia · [components/EditListing.tsx · 67-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L67-L93) · [components/EditListing.tsx · 142-148](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L142-L148) · [supabase/migrations/0004_place.sql · 48-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L48-L85) · [docs/11-agency-system.md · 11-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L19) · [docs/12-operations.md · 37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L37) · [components/Panel.tsx · 72-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L72-L82)

### P06   /   Encontrar inmuebles en el catálogo

¿Se deben listar reservas y cierres como antecedentes? Comparar resultados esperados para «hasta USD 5.000», «más de 30 ha» y un lote sin precio, distinguiendo buscador y asesor.

Referencia · [lib/tenants.ts · 30-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L44) · [components/Explorer.tsx · 13-32](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Explorer.tsx#L13-L32) · [lib/insights.ts · 82-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L82-L87) · [lib/insights.ts · 99-123](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L123) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44)

### P07   /   Leer, consultar e imprimir la ficha

¿Qué debe poder hacer un visitante sobre una reserva o una venta histórica? Pedir un ejemplo de consulta y de ficha impresa. Acordar qué representa «con consultas» y para qué entidad.

Referencia · [app/\[tenant\]/\[ref\]/page.tsx · 25-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L25-L35) · [components/Ficha.tsx · 20-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L20-L51) · [components/Ficha.tsx · 67-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L67-L83) · [lib/public.ts · 83-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L83-L87) · [components/Actions.tsx · 8-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L8-L20)

### P08   /   Responder enviando una ficha

¿Qué reglas aplican para mandar una disponible, reservada, vendida, alquilada u oculta? Pedir textos de ejemplo y discutir la diferencia entre oferta y antecedente.

Referencia · [docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) · [components/SendList.tsx · 9-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L9-L31) · [lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87) · [components/Panel.tsx · 272-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L272-L291) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

### P09   /   Reservar, cerrar y volver a ofrecer

¿Cómo se prueba una reserva, se cancela o se reabre una venta? Pedir ejemplos con fechas e importes y decidir qué se mantiene cuando la misma propiedad vuelve al mercado.

Referencia · [components/Panel.tsx · 100-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L100-L117) · [components/Panel.tsx · 276-287](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L287) · [supabase/migrations/0002_summary.sql · 6-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83) · [docs/11-agency-system.md · 124-126](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L124-L126)

### P10   /   Registrar y eliminar interesados

¿Una persona puede tener varias búsquedas, zonas o monedas? Pedir encabezados anonimizados de la planilla, ejemplos de cambios, tratamiento de duplicados y cómo registran la autorización de contacto.

Referencia · [components/Panel.tsx · 31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L31) · [components/Panel.tsx · 141-169](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L169) · [components/Panel.tsx · 295-319](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L295-L319) · [supabase/migrations/0001_panel.sql · 39-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L60) · [supabase/migrations/0001_panel.sql · 143-158](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L143-L158)

### P11   /   Cruzar oferta y demanda y marcar avisos

¿Una rebaja, un reingreso o una modificación de búsqueda justifican avisar otra vez? Pedir al equipo que clasifique pares reales como avisar, consultar primero o descartar.

Referencia · [lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [components/Panel.tsx · 56-62](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L62) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166)

### P12   /   Preparar publicaciones y videos

¿Debe una rebaja o venta comprobarse con un evento previo? Solicitar una pieza real, la versión de la ficha de la que salió y cómo se dio el visto bueno.

Referencia · [components/Panel.tsx · 212-221](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L212-L221) · [components/ContentStudio.tsx · 90-121](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L90-L121) · [components/ContentStudio.tsx · 198-237](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L237) · [docs/11-agency-system.md · 70-74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L70-L74) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73)

### P13   /   Loteos y pieza «Desde arriba»

¿Se vende el conjunto o cada lote? Pedir plano, correspondencia entre número y parcela, medida ofrecida, disponibilidad y acceso. Identificar quién habilita imagen y contorno por canal.

Referencia · [components/Lots.tsx · 4-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Lots.tsx#L4-L24) · [lib/public.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L6-L15) · [components/PlaceEditor.tsx · 162-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L162-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323) · [ESTADO.md · 8-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L8-L10)

### P14   /   Interpretar el resumen de actividad

¿Una reapertura revierte una venta histórica o inicia otra oferta? Pedir un informe mensual real y definir, con ejemplos, el período, el numerador y los filtros de cada indicador.

Referencia · [components/Panel.tsx · 211-213](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L211-L213) · [lib/summary.ts · 9-26](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L26) · [supabase/migrations/0004_place.sql · 99-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L99-L112) · [supabase/migrations/0002_summary.sql · 10-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L10-L16)

### P15   /   Portales y seguimiento fuera del sistema

¿En qué portales se carga, quién reconcilia cambios y quién confirma la baja externa? Pedir el último anuncio actualizado y decidir si se requiere registrar cada resultado o mantenerlo fuera del producto.

Referencia · [docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [docs/11-agency-system.md · 36-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L36-L45) · [docs/11-agency-system.md · 117-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L117-L131) · [components/Arrive.tsx · 19-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Arrive.tsx#L19-L44) · [docs/07-open-decisions.md · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L14-L21)

## Clasificación por el equipo

Contrastar los comportamientos actuales de las dos tablas. Marcar en la minuta qué combinaciones se aceptan, se rechazan o requieren revisión humana.

| Condición | Web | Consultar | Mandar | Avisos | Similares |
| --- | --- | --- | --- | --- | --- |
| Visible y disponible | Sí | Sí | Sí | Según par | Posible |
| Visible y reservada | Sí | No | Sí | No | Posible |
| Visible y vendida | Sí | No | Sí | No | No |
| Visible y alquilada | Sí | No | Sí | No | No |
| Oculta y disponible | No | Fuera | No | No | No |
| Oculta y cerrada | No | Fuera | No | No | No |

Prueba local aislada. Se usó un campo disponible de 50 ha en venta y un interesado compatible con presupuesto de USD 5.000. Se varió sólo el precio y se compararon la búsqueda «hasta USD 5.000» y el cruce interno. Los importes son sintéticos.

| Precio de la ficha | Buscar | Cruzar | Qué demuestra |
| --- | --- | --- | --- |
| Sin precio | Fuera | Admite | La duda se trata distinto. |
| $ 500.000 | Fuera | Admite | El cruce no convierte a USD. |
| USD 2.000 por ha | Admite | Admite | Ambos toman 2.000. |
| USD 100.000 | Fuera | Fuera | Supera el tope. |
| USD 5.000 | Admite | Admite | Incluyen la igualdad. |

**H01 · Venta privada.** Ingresar 12.500,00. El caso local guardó 1.250.000. Comparar entrada, persistencia y Resumen. Acordar formato y tratamiento de históricos.

[components/Panel.tsx · 111-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L111-L117) · [supabase/migrations/0002_summary.sql · 19-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L19-L25) · [lib/summary.ts · 9-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L21)

**H02 · Precio por hectárea.** Aplicar el tope USD 5.000 al campo del ensayo. Confrontar buscador, sugerencia al interesado y cálculo del total.

[lib/draft.ts · 23-29](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L23-L29) · [lib/match.ts · 12-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L12-L22) · [lib/insights.ts · 100-111](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L100-L111)

**H05 · Retiro.** Ocultar el lote de 560 m². Revisar ruta pública, Para avisar, detalle del inmueble y del interesado. El retiro no se respeta por igual.

[components/Panel.tsx · 56-62](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L62) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 287-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L287-L291) · [supabase/migrations/0004_place.sql · 39-43](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L39-L43)

**H06 · Venta cerrada.** Abrir Mandar con el lote vendido. Cotejar el estado de la ficha y el texto del mensaje, que omite ese estado.

[components/SendList.tsx · 11-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L11-L25) · [lib/public.ts · 68-84](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L68-L84) · [test/navegador.mjs · 60-68](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/navegador.mjs#L60-L68) · [components/Ficha.tsx · 41-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L41-L51)

**H07 · Cambio de operación.** Cambiar una venta cerrada a alquiler. La ficha puede quedar alquilable en su texto y vendida en su estado. Acordar la reapertura.

[components/EditListing.tsx · 87-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L87-L93) · [components/Panel.tsx · 276-285](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L285) · [supabase/migrations/0004_place.sql · 74-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L74-L85) · [supabase/migrations/0002_summary.sql · 6-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L16)

**H25 · Destino del video.** Comparar indicaciones antes y después de confirmar un contorno en la prueba simulada. El desplazamiento observado no es constante.

[components/PlaceEditor.tsx · 21-28](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L21-L28) · [components/PlaceEditor.tsx · 57-61](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L57-L61) · [components/PlaceEditor.tsx · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L168-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323)

**H29 · Entorno de muestra.** En la compilación local de producción las rutas de muestra y lote respondieron 200. La ausencia de enlace desde la ficha no prueba su retiro.

[app/\[tenant\]/muestra/page.tsx · 11-18](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/muestra/page.tsx#L11-L18) · [app/\[tenant\]/lote/page.tsx · 9-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/lote/page.tsx#L9-L17) · [app/\[tenant\]/\[ref\]/page.tsx · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L31-L35) · [components/LandShow.tsx · 287-308](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/LandShow.tsx#L287-L308)

**H33 · Vigencia de inventario.** Cotejar las once referencias con la inmobiliaria. El estado del juego de muestra fue inventado. No se establece aquí cuál sigue vigente.

[README.md · 33-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L33-L37) · [data/properties.json · 1-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L1-L10) · [supabase/seed.mjs · 11-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/seed.mjs#L11-L15) · [ESTADO.md · 15-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L15-L21) · [docs/05-romero-research.md · 49-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/05-romero-research.md#L49-L55)

## Vacíos documentales

**Captación.** Sólo se describe que propietarios de campos se acercan directamente. Quedan sin detalle la tasación, toma de autorización, vigencia del encargo y comprobación de documentos.

**Operación inmobiliaria.** No se puede reconstruir con estas fuentes una secuencia completa de visitas, ofertas formales, negociación, señas, contratos, comisiones, cobro o escrituración. La marca de cierre del panel cubre sólo una parte.

**Interesados.** Faltan las columnas reales de la planilla, criterio de duplicado, historial de conversación y un ejemplo de cómo se registra autorización para volver a escribir. No se concluye cumplimiento normativo.

**Sitio y contenido.** El material de prueba no acredita derechos, precisión de parcelas, permiso del titular ni vigencia de textos. Revisar por separado web, impresión, redes y video.

**Escala.** Faltan cuentas activas, picos de visitas, volumen de fotos, concurrencia de edición, tiempos de respuesta exigidos y tolerancia a pérdidas. Este análisis no fija servidores, proveedores nuevos ni disponibilidad.

**SaaS y otros productos.** Autoservicio, pagos, planes, cuotas y soporte contractual se estudian aparte. Las desarrolladoras se separaron en la decisión del proyecto. Los costos y fases anteriores son escenarios de planificación.

## Indicadores para acordar

**Tiempo de preparación.** Desde la selección de un pedido hasta tener el mensaje revisado. Observar por canal y tipo de inmueble. La encuesta prioriza la tarea, sin dar una línea base.

**Consultas pendientes.** Contar pedidos sin respuesta al inicio y al final de cada jornada observada. Antes definir qué es responder y qué canales se incluyen. El contador de avisos no responde esa pregunta.

**Calidad de la respuesta.** Tomar las fichas enviadas que se puedan cotejar y clasificar errores de vigencia, importe, unidad, operación o ubicación. Acordar la muestra y el responsable.

**Carga y cambios.** Registrar por separado tiempo humano de Coevo y de la agencia en alta, corrección, retiro y actualización de portales. Distinguir espera del cliente de procesamiento técnico.

**Capacidad técnica.** Medir por agencia tamaño de catálogo y panel, latencia, pares evaluados, peso de fotos, exportaciones y ediciones en simultáneo. Usar datos de ensayo, sin mezclar personas reales con muestras.

## Minuta editable

| Proceso o regla | Caso y canal | Decisión textual | Quién la valida | Fecha | Evidencia | Impacto en datos y pruebas |
| --- | --- | --- | --- | --- | --- | --- |
| P01 |  |  |  |  |  |  |
| P02 |  |  |  |  |  |  |
| P03 |  |  |  |  |  |  |
| P04 |  |  |  |  |  |  |
| P05 |  |  |  |  |  |  |
| P06 |  |  |  |  |  |  |
| P07 |  |  |  |  |  |  |
| P08 |  |  |  |  |  |  |
| P09 |  |  |  |  |  |  |
| P10 |  |  |  |  |  |  |
| P11 |  |  |  |  |  |  |
| P12 |  |  |  |  |  |  |
| P13 |  |  |  |  |  |  |
| P14 |  |  |  |  |  |  |
| P15 |  |  |  |  |  |  |

## De la necesidad declarada al módulo candidato

| Necesidad | Origen | Procesos | Cobertura y límites | Módulos propuestos |
| --- | --- | --- | --- | --- |
| Enviar una ficha con menos trabajo | [docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) | P07, P08, P11 | La aplicación arma el mensaje. No se puede demostrar aquí cuánto tiempo ahorra o si el comprador lo recibió. | M04, M06 |
| Inventario regional en un mapa y una web | [docs/06-discovery-form.md · 55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L55) · [docs/01-product.md · 12-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/01-product.md#L12-L15) | P03 a P07 | Hay catálogo y ubicación. Falta validar el inventario autorizado, los puntos y la vigencia. | M02, M03, M04 |
| Preparar videos de inmuebles | [docs/06-discovery-form.md · 55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L55) | P12, P13 | Hay composición y descarga. La revisión, licencia de imágenes y difusión deben validarse. | M07, M03 |
| Dar seguimiento a interesados | [docs/06-discovery-form.md · 50-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L50-L51) | P10, P11 | El alta es manual. Se sugiere a quién contactar. Falta reconciliarlo con la planilla y las consultas reales. | M06 |
| Actualizar portales | [docs/06-discovery-form.md · 50](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L50) · [docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) | P15 | Es una tarea prevista para Coevo. No se acredita sincronización ni confirmación de baja. | M09 |
| Responder sobre precio, ubicación, medidas, financiación y fotos | [docs/06-discovery-form.md · 52](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L52) | P03 a P08 | La ficha admite estos datos, pero su presencia, precisión y consistencia dependen de la carga y del canal. | M02, M03, M04, M07 |
