# Coevo Inmobiliarias · Auditoría de coherencia

24 de diciembre de 2026 · [main, versión 21a98662b221df6af09b8ad8e6c09e063a42d730](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730) · [Pruebas en GitHub](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/actions/runs/51678705670)

## Dictamen

Recomiendo seguir con una demostración controlada y aplazar la publicación con datos reales. La web y el panel comparten inventario, pero una ficha retirada todavía se puede ofrecer, una venta puede registrarse por cien veces su valor y un comprador puede recibir un campo fuera de presupuesto.

La prioridad de Romero es agilizar el envío de fichas. El primer criterio de éxito debería ser que un vendedor pueda compartir la oferta correcta desde el teléfono, con precio, disponibilidad y destino vigentes. La cantidad de pantallas terminadas no mide ese resultado.

Los ocho P0 son mi recomendación para decidir la salida. Cada función afectada puede quedar fuera del piloto hasta superar su prueba. La prioridad mide impacto comercial y operativo, sin afirmar que haya ocurrido un incidente real.

**48 hallazgos** · 8 P0 · 29 P1 · 11 P2. La clasificación por evidencia incluye 25 reproducciones, 9 hallazgos por inspección del código y 14 contrastes entre fuentes.

- H01  ·  Cierre de USD 12.500 registrado como USD 1.250.000.
- H02  ·  Un campo de USD 100.000 entra en un presupuesto de USD 5.000.
- H05  ·  Interesados prepara un enlace retirado que devuelve 404.
- H06  ·  Mandar conserva ventas cerradas sin advertir su estado.
- H07  ·  Un anuncio puede quedar simultáneamente en alquiler y vendido.
- H25  ·  Preparar un video puede cambiar el punto de la ficha.
- H29  ·  Dos rutas de ensayo responden en la compilación pública.
- H33  ·  Los once estados de muestra se tratan como ofertas vigentes.

La guía del piloto reconoce tres pendientes adicionales para publicar. Faltan resolver el dominio, las imágenes satelitales y el correo de invitaciones. Hay que sumar una decisión explícita sobre la indexación. Las once páginas locales conservan noindex.

## Alcance y verificación

### Versión y alcance

Repositorio privado coevoagency-dotcom/coevo-inmobiliarias. Corte del 24 de diciembre de 2026, main 21a9866. Se inventariaron 241 archivos, 10 entradas de página, 14 documentos Markdown bajo docs, 4 migraciones, 16 archivos de pruebas de Node y el recorrido de Chrome. Se revisaron flujos completos y sus dependencias, sin atribuir cobertura línea por línea.

### Método

Copia temporal aislada. Git y GitHub CLI para estado e historial. Node 24.12.0 y npm 11.21.1 sobre Windows. Instalación con npm ci --ignore-scripts --no-audit --no-fund. Compilaciones con y sin conexión local. Datos sintéticos en PGlite. Chrome con solicitudes externas bloqueadas durante las pruebas funcionales. En H25 se simuló la respuesta del catastro.

### Resultado positivo

67 de 67 pruebas de Node, TypeScript sin errores y dos compilaciones de producción correctas. En GitHub pasaron los trabajos de permisos y navegador en Ubuntu. Funcionaron acceso local, rechazo de un código incorrecto, reserva visible al recargar, conflicto de estado, salida, carga de una foto y controles básicos de ancho en 390 × 844 y 1280 × 800.

### Límite del recorrido

En Windows el comando npm run navegador falló antes de compilar. Se compiló por separado con las mismas variables locales y se ejecutaron las aserciones originales en memoria adaptando la ruta de importación. Se agregaron ensayos de negocio independientes. Se examinó el enlace de WhatsApp sin enviarlo.

### Alcance de la evidencia

No se usaron cuentas de clientes, la instancia remota de Supabase, el correo real ni un sitio publicado. No se ensayaron cobertura de señal rural, carga masiva, consumo de teselas, exportación en distintos teléfonos, restauración ni conciliación con portales. Las licencias, precios de terceros y condiciones legales requieren revisión separada.

### Qué conserva valor

Los ensayos existentes comprueban separación entre agencias, la proyección pública y conflictos de edición. Las 11 fichas locales dieron HTTP 200, las 11 incluyeron metadatos de imagen y sólo las 3 exactas ofrecieron indicaciones. La existencia del enlace no garantiza que el destino esté confirmado. Ninguno de estos resultados certifica la instalación real.

De las siete ramas remotas, cinco auxiliares son antecesoras de main. fix/private-locations tiene un commit exclusivo y quedó 39 commits por detrás. Esto matiza la nota «todas las ramas juntas». El cambio afecta un esquema anterior y no demuestra por sí mismo un fallo del esquema activo.

Todos los ensayos que cambiaron datos se hicieron en bases locales descartables. El repositorio original y la instancia remota permanecieron intactos. No se enviaron mensajes ni se publicó el sistema.

- P0 · Resolver o dejar la función fuera antes del uso real.
- P1 · Corregir antes de depender del flujo en el piloto.
- P2 · Aclarar o resolver para mantener y ampliar el servicio.
- R · Reproducido en pruebas locales o con funciones del repositorio.
- C · Comprobado en el código. El efecto operativo depende del caso.
- D · Contraste entre fuentes, documentación, datos o alcance.

## Flujo observado al retirar una ficha

La siguiente divergencia se reprodujo al ocultar el lote de 560 m². Ver H05 y las referencias al pie de ese hallazgo.

```mermaid
flowchart TD
    A["Panel con sesión"] --> B["my_panel incluye fichas visibles y ocultas"]
    B --> C["Para avisar"]
    C --> D["Filtra visibilidad, coincidencia y aviso previo"]
    B --> E["Interesados y detalle"]
    E --> F["Filtran por coincidencia sin revisar publicación"]
    F --> G["Mensaje preparado con enlace a la ficha"]
    H["Web conectada"] --> I["public_listings excluye fichas ocultas"]
    I --> J["Ficha oculta devuelve 404"]
    G -. "Si se retiró la ficha" .-> J
```

## 1. Precios y presupuestos

Un mismo importe se interpreta de formas distintas según dónde se cargue y dónde se consulte.

### H01 · El precio de cierre se multiplicó por cien

**P0** · Reproducido

En Propiedades marqué vendido el lote de 625 m², escribí 12.500,00 en el importe privado y guardé. PGlite devolvió 1.250.000 USD. El formulario elimina todos los caracteres que no son dígitos y el resumen suma ese resultado.

**Cómo corregir y verificar**

Aceptar el formato argentino o rechazar los decimales con un mensaje. Comprobar que 12.500,00 se guarde como 12.500 o se rechace antes de escribir.

[components/Panel.tsx · 111-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L111-L117) · [supabase/migrations/0002_summary.sql · 19-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L19-L25) · [lib/summary.ts · 9-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L21)

### H02 · Un precio por hectárea se compara como total

**P0** · Reproducido

Usé un campo de 50 ha a USD 2.000 por ha. Tanto la búsqueda «hasta USD 5.000» como el cruce con un comprador de ese presupuesto lo aceptaron. La operación completa asciende a USD 100.000. El lector de texto sí conserva «por ha».

**Cómo corregir y verificar**

Guardar moneda, importe y unidad por separado. Usar el mismo cálculo en ambas rutas. Si falta la superficie, indicar que el total queda por verificar.

[lib/draft.ts · 23-29](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L23-L29) · [lib/match.ts · 12-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L12-L22) · [lib/insights.ts · 100-111](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L100-L111)

### H03 · La moneda puede quedar decidida por omisión

**P1** · Reproducido

cleanPrice convierte 500000 en USD 500.000 aunque el operador no haya elegido moneda. El formulario también admite texto libre. En el cruce, un monto en pesos se evalúa como precio desconocido y puede pasar un límite en USD.

**Cómo corregir y verificar**

Pedir moneda explícita al cargar importes ambiguos. Clasificar los precios no comparables por separado y mantener visible la distinción «a consultar». Probar venta y alquiler en ambas monedas.

[lib/listing.ts · 3-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/listing.ts#L3-L9) · [components/EditListing.tsx · 129](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L129) · [lib/match.ts · 12-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L12-L22) · [test/match.test.ts · 19-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/match.test.ts#L19-L23)

### H04 · El punto decimal cambia la superficie buscada

**P1** · Reproducido

Al guardar 28.5 como mínimo en Campos, el panel devolvió «desde 285 ha». También aceptó un interesado que pide de 50 a 20 ha. La base controla cada límite positivo por separado. Esto deja búsquedas sin resultados o con destinatarios incorrectos.

**Cómo corregir y verificar**

Mostrar el valor interpretado antes de confirmar. Admitir 28,5 y 28.5 sin ambigüedad, distinguir millares y validar mínimo ≤ máximo en panel y base.

[components/Panel.tsx · 146-162](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L146-L162) · [components/Panel.tsx · 304-307](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L304-L307) · [supabase/migrations/0001_panel.sql · 39-50](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L50)

## 2. Publicar, retirar y compartir

El estado comercial, la visibilidad en la web y el permiso para ofrecer una ficha siguen reglas separadas.

### H05 · Una ficha oculta todavía se puede ofrecer

**P0** · Reproducido

Anoté a una persona que buscaba exactamente 560 m². Desmarqué «Mostrar en la web» en ese lote. «Para avisar» quedó vacío y la URL respondió 404, pero Interesados y el detalle siguieron ofreciendo «Escribirle» con el enlace retirado.

**Cómo corregir y verificar**

Aplicar una regla común para ofrecer y compartir. Al ocultar la ficha, comprobar las tres pantallas y el texto preparado. Si se permite una oferta privada, identificarla y omitir el enlace público.

[components/Panel.tsx · 56-62](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L62) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 287-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L287-L291) · [supabase/migrations/0004_place.sql · 39-43](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L39-L43)

### H06 · El mensaje de una venta cerrada parece una oferta vigente

**P0** · Reproducido

Marqué vendido el lote de 560 m². La tarjeta y la ficha lo indicaron. En «Mandar» siguió con precio y botones, sin estado. El texto compartido dice «Venta» y omite el cierre. La prueba oficial incluso comparte un reservado.

**Cómo corregir y verificar**

Definir cuándo puede compartirse una referencia histórica. Mostrar el estado en lista, mapa, texto y vista previa. Excluir cerradas de los envíos comerciales por defecto y probar también reservas y alquileres.

[components/SendList.tsx · 11-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L11-L25) · [lib/public.ts · 68-84](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L68-L84) · [test/navegador.mjs · 60-68](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/navegador.mjs#L60-L68) · [components/Ficha.tsx · 41-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L41-L51)

### H07 · La misma ficha puede decir alquiler y vendida

**P0** · Reproducido

Cerré una venta y cambié la operación a alquiler desde Editar. La ficha pública conservó «Vendida» y pasó a anunciar alquiler. El estado se guarda en otra tabla. La edición no valida la combinación ni exige reabrir el anuncio.

**Cómo corregir y verificar**

Definir transiciones permitidas y validarlas en una sola operación de base de datos. Preservar el cierre anterior y exigir una nueva publicación si cambia el negocio.

[components/EditListing.tsx · 87-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L87-L93) · [components/Panel.tsx · 276-285](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L285) · [supabase/migrations/0004_place.sql · 74-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L74-L85) · [supabase/migrations/0002_summary.sql · 6-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L16)

### H08 · El filtro puede dejar activo un inmueble que ya no se ve

**P1** · Reproducido

Con el lote de 625 m² seleccionado, filtré por reservadas. La lista tenía cero filas y el detalle del lote seguía abierto con acciones activas. La selección usa todo el inventario, mientras la lista usa el subconjunto filtrado.

**Cómo corregir y verificar**

Recalcular la selección con la lista visible y limpiar el detalle si queda vacía. Verificar tanto un cambio de filtro como un cambio de estado que retire la fila.

[components/Panel.tsx · 171-178](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L171-L178) · [components/Panel.tsx · 223-240](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L223-L240) · [components/Panel.tsx · 262-280](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L262-L280)

## 3. Interesados y seguimiento

El panel sirve como lista manual. Hay diferencias entre lo que se puede publicar, buscar, recordar y volver a ofrecer.

### H09 · El alta impone la operación y excluye departamentos

**P1** · Reproducido

El alta mostró Campos, Lotes, Casas y Locales. Guarda alquiler sólo para Locales y venta para todo lo demás. La edición de propiedades permite seis tipos y ambas operaciones. Una casa en alquiler o un local en venta quedan sin su comprador o inquilino correcto.

**Cómo corregir y verificar**

Separar operación de tipo y compartir catálogo entre formularios. Probar un departamento, una casa en alquiler y un local en venta desde el alta hasta el aviso.

[components/Panel.tsx · 30-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L30-L31) · [components/Panel.tsx · 151-156](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L151-L156) · [components/EditListing.tsx · 11](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L11) · [supabase/migrations/0001_panel.sql · 43-49](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L43-L49)

### H10 · No se puede filtrar por zona ni corregir una búsqueda

**P1** · Código

El diseño contempla zona y búsquedas por interesado. El modelo activo reúne una sola búsqueda con la persona, sin zona. El panel permite agregar o borrar. Para corregir un dato hay que recrearlo y borrar también elimina los avisos vinculados.

**Cómo corregir y verificar**

Permitir editar sin perder el historial. Agregar zona y distinguir «sin preferencia» de «sin relevar». Dos búsquedas iguales en distintas localidades deberían producir listas diferentes.

[docs/11-agency-system.md · 93-101](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L93-L101) · [supabase/migrations/0001_panel.sql · 39-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L60) · [components/Panel.tsx · 295-318](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L295-L318) · [lib/match.ts · 14-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L14-L22)

### H11 · «Ya le avisé» no distingue una rebaja ni un reingreso

**P1** · Reproducido

El aviso se identifica por persona y referencia. Marqué un aviso en PGlite, reservé y volví a poner disponible. El aviso anterior seguía excluyendo el par. Una rebaja tampoco cambia esa clave, aunque el plan propone avisar en ese caso.

**Cómo corregir y verificar**

Registrar tipo de novedad y versión de la oferta. No repetir el mismo aviso. Mostrar una nueva coincidencia ante una baja o reapertura que el equipo haya definido como relevante.

[supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166) · [components/Panel.tsx · 56-58](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L58) · [docs/11-agency-system.md · 41-42](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L41-L42)

### H12 · El resumen mezcla demanda y oferta incompatibles

**P2** · Código

El resumen agrupa por tipo, sin distinguir operación, superficie ni publicación. Incluye disponibles fuera de la web. «Este mes» cuenta los interesados que aún existen. Además, el alta local omite la fecha hasta volver a leer la base.

**Cómo corregir y verificar**

Definir si el indicador mide cartera interna, oferta publicable o coincidencias reales. Separar compra de alquiler y probar el resultado con una ficha oculta y un contacto eliminado.

[lib/summary.ts · 9-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L27) · [components/Summary.tsx · 26-48](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Summary.tsx#L26-L48) · [components/Panel.tsx · 153-167](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L153-L167) · [components/Panel.tsx · 212](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L212)

## 4. Carga de texto y buscador

Las reglas funcionan con ejemplos preparados. En descripciones corrientes algunas palabras y medidas cambian de significado.

### H13 · «Gastronomía» agrega gas y una negación da vuelta la operación

**P1** · Reproducido

Probé «Local en alquiler ideal para gastronomía» y «Departamento en alquiler con gastos incluidos». Ambos recibieron Gas. «Casa en venta, no se alquila» se interpretó como alquiler. «Loteo de 3 lotes desde 2.800 m2» se volvió un lote individual.

**Cómo corregir y verificar**

Distinguir palabras completas, negaciones y singular de conjunto. Marcar el resultado dudoso para revisión, sin confirmarlo automáticamente. Conservar estos cuatro ejemplos como pruebas.

[lib/draft.ts · 9-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L9-L20) · [lib/draft.ts · 39-58](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L58) · [lib/draft.ts · 75-81](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L75-L81)

### H14 · El borrador completa faltantes sin advertir todos los supuestos

**P1** · Código

Si falta tipo, el alta arranca como casa. Si no detecta alquiler, parte de venta. Empieza disponible y visible. El cálculo de faltantes recibe una foto aunque el alta tenga cero. El operador puede revisar los datos, pero algunos supuestos parecen confirmados.

**Cómo corregir y verificar**

Usar «por definir» y visibilidad desactivada al iniciar, o pedir ratificación explícita. Recalcular avisos al agregar fotos y datos. Probar texto vacío y texto que sólo dice la zona.

[components/EditListing.tsx · 26-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L26-L45) · [components/EditListing.tsx · 103-108](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L103-L108) · [lib/draft.ts · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L61-L69) · [docs/12-operations.md · 25-32](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L25-L32)

### H15 · Una casa se mide por terreno y otra por superficie cubierta

**P1** · Reproducido

Para Ernestina el filtro usa 400 m², aunque la placa y la descripción dicen 1.200 m² de terreno. Para la casa a estrenar usa los 300 m² del terreno, con 65 m² cubiertos. «Casa desde 500 m²» no devolvió Ernestina. El algoritmo elige el primer rótulo que reconoce.

**Cómo corregir y verificar**

Guardar superficie cubierta y terreno en campos diferentes. Explicitar cuál busca la persona. Verificar que un mínimo de terreno de 500 m² incluya sólo Ernestina entre esas casas.

[lib/insights.ts · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L14-L21) · [data/properties.json · 302-336](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L302-L336) · [data/properties.json · 390-420](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L390-L420) · [public/romero/photos/ernestina.jpg](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/public/romero/photos/ernestina.jpg)

### H16 · El plural y los límites alteran los resultados

**P2** · Reproducido

«Lote» dio cuatro resultados y «lotes» añadió Casa Ernestina. «Loteo» devolvió también los tres lotes sueltos. «Lote de más de 560 m²» incluyó al de exactamente 560. La normalización corta «es» y los límites estrictos se tratan como inclusivos.

**Cómo corregir y verificar**

Usar un diccionario de singular y plural antes de recortar palabras. Diferenciar «más de» de «desde». Probar consultas equivalentes y umbrales exactos en ambas direcciones.

[lib/insights.ts · 90-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L90-L122) · [data/properties.json · 302-313](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L302-L313) · [components/Explorer.tsx · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Explorer.tsx#L14-L21)

## 5. Persistencia e historial

Las fichas tienen control de versión. El importe de cierre, las piezas y las referencias relacionadas siguen otros criterios.

### H17 · Dos guardados de precio o contenido se reemplazan sin aviso

**P1** · Reproducido

En PGlite guardé sucesivamente 25.000 y 21.000 para el mismo cierre y dos versiones de una pieza. Quedaron el último importe y la versión B. Las operaciones no reciben versión previa y en actividad sólo apareció el cambio de estado. La garantía general del README excede esta cobertura.

**Cómo corregir y verificar**

Extender la versión y el registro de autor a estos cambios o documentar la excepción. Simular dos editores con la misma versión y exigir aviso al segundo.

[README.md · 74-79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L74-L79) · [supabase/migrations/0002_summary.sql · 19-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L19-L25) · [supabase/migrations/0001_panel.sql · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L168-L174) · [supabase/migrations/0004_place.sql · 107-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L107-L112)

### H18 · La cifra anual depende del estado de hoy

**P1** · Reproducido

Al reabrir la propiedad desaparecieron fecha e importe del registro de ventas. La transición sigue en el historial, sin el monto. Además, una propiedad importada como vendida quedó sin fecha de cierre y fuera del agregado anual. Esto impide reconstruir los importes desde el resumen.

**Cómo corregir y verificar**

Distinguir anulación, reapertura y nueva operación. Conservar cierres fechados y su reversión. Para importaciones sin fecha, indicar «sin fecha» y pedir regularización.

[supabase/migrations/0002_summary.sql · 10-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L10-L16) · [supabase/seed.mjs · 11-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/seed.mjs#L11-L16) · [supabase/migrations/0004_place.sql · 99-100](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L99-L100) · [lib/summary.ts · 9-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L21)

### H19 · Una nueva ficha puede heredar una reserva previa

**P1** · Reproducido

En una base descartable quedó registrada una reserva para una referencia inexistente. Al importar luego una ficha disponible con esa referencia, apareció reservada. No hay vínculo obligatorio de estado con ficha. La prueba de aislamiento crea estados para una agencia sin inventario.

**Cómo corregir y verificar**

Asociar el estado a una ficha existente de la misma agencia y adecuar el orden de importación. Probar una referencia desconocida y dos agencias con el mismo código. Revisar también contenido y avisos.

[supabase/migrations/0001_panel.sql · 21-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L21-L27) · [supabase/migrations/0002_summary.sql · 6-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L16) · [supabase/seed.mjs · 11-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/seed.mjs#L11-L19) · [test/access.test.ts · 19-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L19-L31)

### H20 · El historial no explica todos los cambios que afectan al público

**P2** · Código

Una edición con nuevo precio y otros cambios genera una sola entrada de precio. Se conserva el valor anterior, pero no un detalle de qué más varió. Una despublicación puede quedar como edición genérica. La actividad del panel trae doce entradas y muestra seis.

**Cómo corregir y verificar**

Registrar publicación, retiro, precio y ubicación como eventos diferenciados. Mostrar un historial por ficha que permita responder quién publicó qué y cuándo sin depender de las últimas seis acciones.

[supabase/migrations/0004_place.sql · 77-86](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L77-L86) · [supabase/migrations/0004_place.sql · 107-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L107-L112) · [components/Summary.tsx · 51-61](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Summary.tsx#L51-L61) · [supabase/migrations/0003_listings.sql · 42-50](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L42-L50)

## 6. Contenido y materiales comerciales

Antes de descargar, la persona necesita saber si está usando la ficha correcta, su versión vigente y una afirmación comercial verificable.

### H21 · Contenido deja de abrir si no hay fotos

**P1** · Reproducido

En la base de prueba quité las fotos de todas las fichas y volví a abrir Contenido. El panel mostró «No pudimos abrir la página». El filtro entrega una lista vacía y el selector intenta reducirla sin un valor inicial. Afecta también al inicio de una agencia nueva.

**Cómo corregir y verificar**

Mostrar un estado vacío con acceso directo para crear una ficha o agregar una foto. Cubrir cero propiedades, fichas sin galería y una sola foto.

[components/Panel.tsx · 215-220](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220) · [components/ContentStudio.tsx · 34-39](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L34-L39) · [app/\[tenant\]/contenido/page.tsx · 18-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/contenido/page.tsx#L18-L25)

### H22 · La pieza abierta conserva un precio anterior

**P1** · Reproducido

Abrí Zona Quintas en Contenido. Cambié el precio en la base local de USD 22.000 a 19.000 y simulé el regreso a la pestaña. El texto para copiar siguió en 22.000. Propiedades mostró 19.000. El editor retiene un objeto seleccionado y considera igual otra versión con la misma referencia.

**Cómo corregir y verificar**

Seleccionar por identificador y versión. Actualizar la vista previa y el texto juntos. Antes de exportar, comprobar si hubo una edición externa y pedir revisión si cambió algún dato.

[components/ContentStudio.tsx · 37-39](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L37-L39) · [components/ContentStudio.tsx · 79-90](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L79-L90) · [components/ContentStudio.tsx · 125-126](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L125-L126) · [components/Panel.tsx · 65-70](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L65-L70)

### H23 · Se puede anunciar una venta o rebaja sin que haya sucedido

**P1** · Código

El estudio ofrece «Bajó de precio» y «Ya se vendió» con independencia del historial y del estado. También admite fichas no publicadas. Estas opciones pueden servir para preparar material, pero el archivo y el texto se pueden obtener sin distinguir borrador de hecho confirmado.

**Cómo corregir y verificar**

Diferenciar preparación de exportación. Antes de emitir la pieza, contrastar con el estado o con dos precios comparables y pedir confirmación si no coinciden. Probar una disponible sin precio.

[components/ContentStudio.tsx · 201-207](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L201-L207) · [lib/content.ts · 16-34](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/content.ts#L16-L34) · [components/Panel.tsx · 215-220](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220)

### H24 · Un guardado fallido puede parecer recuperado

**P2** · Código

El panel actualiza su copia antes de que termine el pedido. El estudio mantiene una única operación pendiente y la reemplaza con el próximo cambio. Si falla una pieza y se edita otra, la primera puede perderse aunque la interfaz haya anunciado un reintento.

**Cómo corregir y verificar**

Mantener pendientes por propiedad y tipo de pieza. Confirmar la copia local al recibir respuesta. Simular un corte al guardar A, editar B y recargar. Ambas deben quedar guardadas o mostrar el fallo individual.

[components/ContentStudio.tsx · 103-126](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L126) · [components/Panel.tsx · 217-220](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L217-L220)

## 7. Ubicación y medidas

La precisión del mapa, la certeza de los datos de origen y la autorización para mostrarlos son decisiones diferentes.

### H25 · Preparar un video puede mover el punto de la web

**P0** · Reproducido

En Chrome confirmé «Es éste, hacer el video» para el lote de 560 m² con una respuesta catastral simulada. Se guardó el centro de la parcela de prueba y el enlace de indicaciones cambió unos 100 m, sin solicitar editar la ficha. La distancia depende del ejemplo. La precisión siguió siendo exacta.

**Cómo corregir y verificar**

Separar «guardar contorno» de «cambiar ubicación». Al generar material con un contorno distinto, comprobar que el punto y el enlace de la ficha queden intactos salvo confirmación expresa.

[components/PlaceEditor.tsx · 21-28](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L21-L28) · [components/PlaceEditor.tsx · 57-61](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L57-L61) · [components/PlaceEditor.tsx · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L168-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323)

### H26 · Un multipolígono puede duplicar la superficie

**P1** · Reproducido

Con un ejemplo sintético de una entidad con dos polígonos y área informada de 1.200 m², el conversor generó dos parcelas de 1.200. Al sumar ambas daría 2.400. Además descarta anillos internos. No se verificó la frecuencia de estas geometrías en ARBA.

**Cómo corregir y verificar**

Conservar identidad, huecos y área de la entidad. Sumar una sola vez cuando sea un total. Probar una entidad partida y otra con un hueco usando respuestas de referencia autorizadas.

[lib/land.ts · 38-43](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/land.ts#L38-L43) · [lib/land.ts · 85-86](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/land.ts#L85-L86) · [components/PlaceEditor.tsx · 53-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L53-L60)

### H27 · El sistema puede llamar catastral a una estimación

**P1** · Código

Si falta el área del servicio, se calcula con el anillo. La procedencia sigue siendo ARBA y el video la rotula según catastro. En loteos la búsqueda admite hasta 5 % por debajo del mínimo y prioriza cercanía. «Desde 2.800» podría proponer 2.660. Hay confirmación humana.

**Cómo corregir y verificar**

Guardar procedencia por medida, señalar estimaciones y respetar el mínimo o explicar la tolerancia. Validar que una cifra calculada nunca salga como área oficial. Ensayar 2.660, 2.799 y 2.800.

[lib/land.ts · 38-43](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/land.ts#L38-L43) · [lib/land.ts · 55-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/land.ts#L55-L69) · [components/LandVideo.tsx · 23-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/LandVideo.tsx#L23-L24) · [components/PlaceEditor.tsx · 175-181](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L175-L181)

### H28 · El panel y SQL eligen centros distintos en empates

**P2** · Reproducido

Con coordenadas sintéticas −35,13 y −59,13 de nivel área, SQL devolvió −35,14 y −59,14. TypeScript produjo −35,12 y −59,12. Las reglas redondean de manera distinta los medios negativos. También puede coincidir un punto con la grilla, por lo que «siempre corrido» es excesivo.

**Cómo corregir y verificar**

Definir una única convención y pruebas de paridad en bordes, puntos sobre la grilla y ambos hemisferios. Explicar el radio público y su precisión sin prometer desplazamiento universal.

[lib/public.ts · 30-48](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L30-L48) · [supabase/migrations/0004_place.sql · 29-43](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L43) · [test/listings.test.ts · 16-28](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L16-L28) · [README.md · 79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L79)

## 8. Muestras, imágenes y publicación

Las verificaciones HTTP se hicieron contra servidores locales compilados en modo producción. El repositorio declara que el sitio aún no se publicó.

### H29 · Dos pantallas de prueba responden en producción

**P0** · Reproducido

Con y sin base, /romero/muestra y /romero/lote respondieron 200. /entrada y /carga dieron 404. La ficha oculta el enlace al 3D, pero la muestra se arma con geometría aparte y ofrece consultar lotes sin confirmar. La advertencia y noindex siguen presentes.

**Cómo corregir y verificar**

Reservar esas dos pantallas para entornos de muestra o activarlas sólo con datos aprobados por agencia. Exigir 404 en la compilación pública hasta entonces y comprobar que los datos de prueba queden fuera del paquete publicado.

[app/\[tenant\]/muestra/page.tsx · 11-18](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/muestra/page.tsx#L11-L18) · [app/\[tenant\]/lote/page.tsx · 9-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/lote/page.tsx#L9-L17) · [app/\[tenant\]/\[ref\]/page.tsx · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L31-L35) · [components/LandShow.tsx · 287-308](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/LandShow.tsx#L287-L308)

### H30 · Ocultar una ficha no retira sus imágenes

**P1** · Código

El editor sube el archivo antes de guardar la ficha. El contenedor de fotos es público y la guía reconoce que quitarlas no borra el original alojado. Cancelar un alta o retirar una publicación deja activos con un ciclo de vida distinto al de la ficha.

**Cómo corregir y verificar**

Acordar qué imágenes pueden ser públicas. Separar temporales, borradores y material aprobado. Verificar cancelación, reemplazo y retiro con fotos ficticias, incluida la caducidad de copias intermedias.

[components/EditListing.tsx · 64-80](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L64-L80) · [lib/session.ts · 76-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/session.ts#L76-L82) · [supabase/migrations/0003_listings.sql · 139-143](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L139-L143) · [docs/12-operations.md · 35-38](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L35-L38)

### H31 · El exportador conserva un crédito fijo y muestra el terreno

**P1** · Código

El mapa acepta proveedor y atribución configurables. La pieza aérea lee el proveedor configurado, pero imprime siempre Esri y Maxar. Avisa cuando la ubicación se oculta en la web y aun así permite exportar el contorno. El equipo declara pendiente la autorización para uso comercial y video.

**Cómo corregir y verificar**

Antes de difundir, confirmar proveedor, crédito y usos permitidos para cada formato. Exigir aprobación específica para un terreno oculto. Ensayar sustitución de proveedor y verificar la imagen y el crédito juntos.

[components/basemap.ts · 3-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/basemap.ts#L3-L10) · [components/land-draw.ts · 21-32](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/land-draw.ts#L21-L32) · [components/LandVideo.tsx · 23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/LandVideo.tsx#L23) · [components/LandVideo.tsx · 76-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/LandVideo.tsx#L76-L85) · [docs/11-agency-system.md · 74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L74)

### H32 · Sin base, la compilación pública vuelve al catálogo de muestra

**P1** · Reproducido

En la segunda compilación sin conexión a la base, la portada y la ficha de 560 m² sirvieron datos del archivo, Contenido respondió 200 y Panel 404. Con conexión, Contenido redirigió al panel. Si falta la configuración, una web puede parecer operativa y publicar material de prueba.

**Cómo corregir y verificar**

Declarar modo de muestra por separado. Hacer fallar la publicación comercial si faltan la base, la clave pública, el dominio o la configuración de mapas. Probar la matriz con y sin configuración.

[lib/tenants.ts · 30-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L46) · [app/\[tenant\]/panel/page.tsx · 18-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/panel/page.tsx#L18-L27) · [app/\[tenant\]/contenido/page.tsx · 12-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/contenido/page.tsx#L12-L24) · [README.md · 143](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L143)

## 9. Inventario y procedencia

Las placas son evidencia histórica de lo comunicado. La vigencia de una oferta, sus medidas y las autorizaciones requieren confirmación de la inmobiliaria.

### H33 · Las once ofertas aparecen disponibles sin validación vigente

**P0** · Contraste

El README dice que los estados son inventados. El archivo trae once disponibles y el importador considera visible una ficha si falta el indicador. El equipo aún pide confirmar qué sigue a la venta, en especial el campo de 188 ha. La evidencia corresponde a la carga local.

**Cómo corregir y verificar**

Mantener el inventario de ensayo separado del que se entrega a clientes. Registrar responsable, fecha y autorización por referencia. La primera publicación sólo debe incluir las aprobadas, con su estado confirmado.

[README.md · 33-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L33-L37) · [data/properties.json · 1-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L1-L10) · [supabase/seed.mjs · 11-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/seed.mjs#L11-L15) · [ESTADO.md · 15-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L15-L21) · [docs/05-romero-research.md · 49-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/05-romero-research.md#L49-L55)

### H34 · La aptitud del campo de 28,5 ha tiene dos versiones

**P1** · Contraste

La placa dice «agrícola y ganadera» y menciona 15 ha agrícolas. El registro destaca «Ganadera» y describe las hectáreas agrícolas. La discrepancia ya figura en las notas internas. Puede sesgar la búsqueda y lo que el vendedor reenvía.

**Cómo corregir y verificar**

Pedir la clasificación y el desglose al responsable de la oferta. Unificar título, atributos y descripción. Conservar la placa como fuente histórica sin decidir por inferencia la aptitud final.

[public/romero/photos/campo285.jpg](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/public/romero/photos/campo285.jpg) · [data/properties.json · 5-42](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L5-L42) · [ESTADO.md · 14-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L14-L19)

### H35 · La superficie del predio no es la de los tres lotes

**P1** · Contraste

La muestra calcula unos 24.716 m² de perímetro general. Las tres parcelas elegidas suman 9.630 m². El JSON las identifica como hipótesis y la investigación menciona una reserva. La ficha real carece de unidades y el editor no guarda el campo lots. Una reserva general no representa una reserva individual.

**Cómo corregir y verificar**

Separar predio de unidades ofrecidas. Confirmar identificación, frente, área y situación de cada lote. Hasta entonces ofrecer sólo el conjunto con datos ratificados, sin atribuir disponibilidad individual.

[data/sample-loteo.json · 1-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/sample-loteo.json#L1-L10) · [docs/05-romero-research.md · 27-34](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/05-romero-research.md#L27-L34) · [lib/session.ts · 66-75](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/session.ts#L66-L75) · [components/Lots.tsx · 6-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Lots.tsx#L6-L14)

### H36 · Un cruce de calles se presenta como destino exacto

**P1** · Contraste

La placa de Pedernales sitúa el lote de 625 m² en un tramo de Gorriti. La investigación asigna el cruce con Santiago del Estero. El archivo lo marca exacto y el navegador ofreció «Cómo llegar». El loteo también recibe indicaciones aunque falta confirmar las parcelas.

**Cómo corregir y verificar**

Distinguir referencia de calle, acceso confirmado y centro de parcela. Pedir validación del punto de llegada y habilitar indicaciones sólo tras el visto bueno. Revisar los tres destinos marcados exactos.

[public/romero/photos/lote625.jpg](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/public/romero/photos/lote625.jpg) · [docs/05-romero-research.md · 37-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/05-romero-research.md#L37-L46) · [data/properties.json · 260-271](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L260-L271) · [lib/camera.ts · 34-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/camera.ts#L34-L36)

## 10. Promesa comercial y piloto

La encuesta prioriza enviar fichas con menos trabajo. El mapa, los videos y la web son los tres objetivos declarados para 2027.

### H37 · «Avisame» cambia de etapa según el documento

**P1** · Contraste

Las decisiones del 22/12 lo ubican en la primera etapa. El plan de agencia lo agrupa con el bot en el paso 3. Ninguna de las once fichas entregó ese formulario. El único ejemplo es una simulación que no persiste y la búsqueda vacía abre WhatsApp.

**Cómo corregir y verificar**

Fijar por escrito si el piloto capta solicitudes o sólo facilita contacto. Si se incluye, probar que cada solicitud consentida llegue una vez al panel. Distinguirla de los contactos cargados a mano.

[docs/07-open-decisions.md · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L14-L21) · [docs/11-agency-system.md · 123-130](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L123-L130) · [components/Arrive.tsx · 19-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Arrive.tsx#L19-L44) · [components/Explorer.tsx · 56-65](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Explorer.tsx#L56-L65)

### H38 · El recorrido promete registro automático y métricas sin respaldo actual

**P1** · Contraste

El recorrido de demostración dice que cada consulta queda anotada. La guía describe vistas, clics y consultas. El código activo abre un enlace y permite marcar manualmente «Ya le avisé». Las migraciones no crean el registro de eventos web previsto. El bot se describe correctamente como futuro en el README.

**Cómo corregir y verificar**

Presentar el seguimiento manual como tal. Medir por separado clic, solicitud identificada y contacto confirmado por una persona. Acordar qué evidencia necesita el informe al propietario.

[app/recorrido/steps.ts · 8-12](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/recorrido/steps.ts#L8-L12) · [docs/11-agency-system.md · 39-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L39-L45) · [components/Actions.tsx · 5-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L5-L16) · [test/access.test.ts · 4-13](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L4-L13) · [docs/04-data-model.md · 12-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/04-data-model.md#L12-L16)

### H39 · Aprobar y publicar son acciones indistinguibles

**P1** · Contraste

El reparto de tareas asigna la aprobación a la agencia y contempla que Coevo cargue. El flujo real guarda una ficha visible u oculta. La función revisa pertenencia y versión. No conserva una aprobación diferenciada. La guía mezcla una descripción posterior de edición completa con otra limitada a estados.

**Cómo corregir y verificar**

Acordar si el clic del editor basta. Cuando prepara Coevo, registrar qué persona de la agencia aprueba qué versión. Probar creación, edición posterior y retiro en ambos escenarios.

[docs/11-agency-system.md · 8-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L8-L20) · [docs/11-agency-system.md · 87-101](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L87-L101) · [components/EditListing.tsx · 145-148](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L145-L148) · [supabase/migrations/0004_place.sql · 50-72](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L50-L72)

### H40 · El costo del servicio queda fuera de la estimación técnica

**P2** · Contraste

El modelo comercial incluye carga, edición, portales manuales y producción mensual. La estimación compartida cubre infraestructura y deja conceptos fuera. El equipo pide medir horas por carga, pero el resumen registra movimientos y cierres, sin duración ni trabajo en portales. No hay evidencia de ahorro observado.

**Cómo corregir y verificar**

Medir con el piloto tiempo por alta, actualización, portal y pieza, y cuántas fichas se envían. Presupuestar operación y plataforma por separado antes de proyectar margen. Evitar atribuir ventas o ahorro sin línea de base.

[docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) · [docs/07-open-decisions.md · 5-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L5-L9) · [docs/11-agency-system.md · 20-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L20-L24) · [docs/stack-para-compartir.md · 28-33](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/stack-para-compartir.md#L28-L33)

## 11. Arquitectura y operación

El código vigente y las cuatro migraciones resuelven varias decisiones que todavía aparecen abiertas, o descritas de otra manera, en las guías.

### H41 · El modelo de datos envía a una migración inexistente

**P1** · Contraste

El enlace de la guía 04 apunta a 0001_init.sql fuera de su ubicación actual. En docs/drafts sigue un esquema histórico con políticas y tablas distintas. La rama fix/private-locations tiene un commit no integrado sobre aquel diseño. El esquema operativo ya incluye financiación y una proyección pública propia.

**Cómo corregir y verificar**

Etiquetar el borrador como histórico y reparar el enlace. Publicar una guía del esquema vigente. Revisar la intención del commit pendiente antes de cerrar la rama. No trasladar el SQL antiguo al entorno actual.

[docs/04-data-model.md · 3-12](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/04-data-model.md#L3-L12) · [docs/drafts/0001_init.sql · 174-182](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/drafts/0001_init.sql#L174-L182) · [supabase/migrations/0003_listings.sql · 21-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L21-L35) · [supabase/migrations/0004_place.sql · 29-43](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L43)

### H42 · El diagrama técnico combina planes futuros con la solución actual

**P2** · Contraste

La guía 03 describe PostGIS, un mapa por decidir, lectura privilegiada, API de WhatsApp y generación en servidor. La aplicación usa contornos JSON, MapLibre, consulta pública, enlaces y canvas. El modelo 04 también enumera roles y estados distintos. «Consultada» existe en pantalla y falta en el enum SQL.

**Cómo corregir y verificar**

Mantener un diagrama actual y otro de evolución claramente fechados. Enlazar el código activo y decidir si «consultada» es un estado o un evento. El flujo comprobado se incluye en este informe.

[docs/03-architecture.md · 6-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/03-architecture.md#L6-L35) · [docs/04-data-model.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/04-data-model.md#L18-L24) · [supabase/migrations/0001_panel.sql · 5-18](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L5-L18) · [components/StatusTag.tsx · 1-4](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/StatusTag.tsx#L1-L4)

### H43 · La segunda inmobiliaria exige más que una fila

**P2** · Contraste

La guía 10 plantea alta sin despliegue. La 12 requiere código, activos, datos y retirar la redirección de raíz. Hay una sola marca registrada. La portada impone un mensaje rural y el ensayo de lote menciona Riestra. Además, la URL de QR y panel usa SITE y compartir usa el origen del navegador.

**Cómo corregir y verificar**

Probar dos marcas ficticias, incluidas referencias iguales, dominios y QR. Validar que textos, activos y destinos pertenezcan a la misma agencia. Documentar el alta asistida y qué requiere recompilar.

[docs/10-stack-and-saas.md · 27-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/10-stack-and-saas.md#L27-L36) · [docs/12-operations.md · 70-78](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L70-L78) · [lib/tenants.ts · 6-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L6-L23) · [components/Actions.tsx · 5-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L5-L10) · [components/Home.tsx · 8-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Home.tsx#L8-L19) · [components/LotTry.tsx · 90-94](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/LotTry.tsx#L90-L94)

### H44 · Las instrucciones de acceso y publicación se contradicen

**P2** · Contraste

La guía 11 aún pide crear la base y habla de pruebas sólo locales. La 12 la da por creada y probada. El acceso real usa enlace según configuración y guía, mientras que el tutorial local usa código. Operaciones describe despliegue desde main y el README exige una decisión explícita.

**Cómo corregir y verificar**

Separar estado comprobado, instrucciones locales y procedimiento futuro. Nombrar al responsable de publicar y probar una invitación desde un segundo dispositivo. Registrar cómo se recuperan base y fotos antes de operar con clientes.

[docs/11-agency-system.md · 78-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L78-L85) · [docs/12-operations.md · 52-68](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L52-L68) · [docs/12-operations.md · 81-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L81-L85) · [README.md · 141-149](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L141-L149)

## 12. Ejecución, pruebas y mantenimiento

Las verificaciones locales usaron Windows con Node 24.12.0. GitHub ejecutó en Ubuntu los dos trabajos del mismo commit y ambos pasaron.

### H45 · La ruta de arranque del README falla en Windows

**P1** · Reproducido

npm run dev:login terminó con «spawn npm ENOENT». npm run navegador informó que falló el build. Su lanzamiento de npm devolvió ENOENT antes de compilar. El build directo pasó y, al omitir únicamente ese lanzamiento en memoria, también pasaron las comprobaciones de Chrome.

**Cómo corregir y verificar**

Usar una forma portable de invocar scripts desde Node y manejar errores del proceso. Probar desde un clon limpio en Windows y Linux que login, reserva y cierre del servidor completen el recorrido.

[package.json · 8-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/package.json#L8-L20) · [supabase/local/server.mjs · 74-79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/local/server.mjs#L74-L79) · [test/navegador.mjs · 16-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/navegador.mjs#L16-L20) · [README.md · 37-50](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L37-L50)

### H46 · La demo falla en Windows y el arranque real sigue otro camino

**P2** · Reproducido

npm run demo terminó con ERR_UNSUPPORTED_ESM_URL_SCHEME al importar una ruta de unidad como módulo. El filtro de copia también presupone barras de Unix. Por inspección, dev:real usa sintaxis de shell POSIX y llama a Next directamente, sin el paso que copia el worker. No se ejecutó contra la base real.

**Cómo corregir y verificar**

Convertir rutas a URL de archivo, normalizar separadores y compartir la preparación del mapa entre comandos. Ensayar con configuración ficticia que la demo incluya fotos y cada arranque sirva el worker.

[demo/build.mjs · 8-18](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/demo/build.mjs#L8-L18) · [demo/build.mjs · 39-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/demo/build.mjs#L39-L45) · [package.json · 12-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/package.json#L12-L19) · [scripts/copy-map-worker.mjs · 1-4](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/scripts/copy-map-worker.mjs#L1-L4)

### H47 · La prueba de salida a producción deja fuera fallos del negocio

**P1** · Contraste

La prueba de Chrome cubre inicio, reserva, conflicto y salida. Lee HTML de un campo para comprobar coordenadas y prueba una URL inexistente. No verifica explícitamente el 200 de una ficha válida, edición de importes, retiro, interesados ni contenido vacío. La CI sólo usa Ubuntu.

**Cómo corregir y verificar**

Convertir primero H01, H02, H05, H07, H21 y H29 en regresiones. Exigir 200 y contenido en una ficha válida tras compilar. Mantener un trabajo separado para las herramientas de Windows.

[test/navegador.mjs · 36-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/navegador.mjs#L36-L51) · [test/navegador.mjs · 56-86](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/navegador.mjs#L56-L86) · [.github/workflows/pruebas.yml · 12-34](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/.github/workflows/pruebas.yml#L12-L34) · [test/listings.test.ts · 16-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L16-L35)

### H48 · La guía visual y el estado del proyecto describen revisiones distintas

**P2** · Contraste

El diseño propuesto dice que se quitó la portada con rango de hectáreas. Home la genera. Las notas dicen que se puede elegir título y texto en Contenido, mientras la guía actual y el componente los derivan de la ficha. El recorrido de carga muestra mejoras con IA preparadas sólo para la demostración.

**Cómo corregir y verificar**

Actualizar capturas y etiquetar «actual», «demostración» o «propuesto» junto a cada capacidad. Hacer una demostración desde la versión candidata y comprobar que cada acción ofrecida pueda completarse.

[docs/09-design-system.md · 16-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/09-design-system.md#L16-L20) · [components/Home.tsx · 8-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Home.tsx#L8-L19) · [ESTADO.md · 6-11](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L6-L11) · [docs/11-agency-system.md · 70-74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L70-L74) · [components/Load.tsx · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Load.tsx#L18-L24)

## Control individual de las 11 fichas

Los importes son los del archivo de demostración. «Consultar» indica ausencia de precio explícito. Todas las referencias aparecen disponibles en la carga inicial.

| Ficha | Precisión | Precio | Fotos | Verificación pendiente |
|---|---|---|---:|---|
| [Campo 28,5 ha](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L5) | Zona | Consultar | 1 | Confirmar aptitud agrícola y ganadera, y cuántas hectáreas son agrícolas. La ficha destaca ganadera. |
| [Campo 35,3 ha](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L49) | Paraje | Consultar | 1 | La placa coincide en superficie, 4 ha bajas y 0,5 ha de monte. Pedir acceso al predio, además del paraje. |
| [Campo 43 ha](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L91) | Partido | Consultar | 0 | Punto provisorio de la localidad. Sin foto de galería. La vista previa usa la placa. Confirmar La Rabia. |
| [Campo 188 ha](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L131) | Zona | Consultar | 1 | Oferta de más de un año según investigación. Confirmar vigencia, precio por ha y desglose de uso. |
| [Zona Quintas](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L175) | Zona | USD 22.000 | 3 | La placa dice medidas aproximadas y superficie estimada. El mensaje de envío pierde esa salvedad. |
| [Lote 560 m²](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L219) | Exacta | Consultar | 1 | 10 × 56 m coincide. Validar el punto de acceso y el estado real, independiente del ensayo de reserva. |
| [Lote 625 m²](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L260) | Exacta | Consultar | 1 | 12,5 × 50 m coincide. La placa da una cuadra y el punto técnico corresponde a una esquina. |
| [Casa Ernestina](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L302) | Zona | Consultar | 1 | 1.200 m² de lote y 400 m² cubiertos. Completar ambos campos estructurados y confirmar dirección. |
| [Loteo de 3 lotes](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L346) | Exacta | Consultar | 3 | Separar el predio de las unidades. Verificar la reserva citada y vincular sólo las parcelas aprobadas. |
| [Casa a estrenar](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L390) | Zona | USD 58.000 | 1 | El cruce toma 300 m² de terreno. Hay 65 m² cubiertos. Confirmar vigencia del precio y de la oferta. |
| [Local 250 m²](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L432) | Zona | Consultar | 1 | Único alquiler. Definir moneda y periodicidad. La mención de gastronomía no acredita servicio de gas. |

[data/properties.json · 1-4](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L1-L4) · [docs/05-romero-research.md · 49-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/05-romero-research.md#L49-L55) · [ESTADO.md · 14-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L14-L20)

## Orden de corrección propuesto

### 1. Antes de otra demostración comercial

**Producto y responsable de la inmobiliaria** · H29, H33 a H39, H48

Separar rutas de prueba, retirar afirmaciones de automatización, aclarar quién aprueba y elegir sólo fichas autorizadas. Dejar constancia de las decisiones sobre «Avisame» y lotes.

### 2. Antes de trabajar con operaciones reales

**Desarrollo y pruebas** · H01 a H09, H13 a H17

Corregir importes, unidades, operaciones y canales de envío. Verificar cotización por hectárea y precio total, reservas, cierre, ocultamiento y reapertura. Repetir en teléfono y escritorio.

### 3. Antes de emitir materiales o indicaciones

**Desarrollo, contenido y responsable de publicación** · H21 a H31, H35 y H36

Separar contorno y destino. Probar correcciones de precio con el editor abierto y archivos en borrador. Confirmar derechos de mapa, material de origen y exportaciones por formato.

### 4. Antes del piloto público

**Operaciones y responsable de publicación** · H30 a H32, H39, H44 a H47

Configurar dominio y enlaces, proveedor, correo e invitación. Ensayar recuperación de base y fotos, aprobación de despliegue y vuelta atrás. Rechazar una compilación comercial incompleta. Decidir cuándo retirar noindex.

### 5. Antes de sumar otra agencia

**Producto, operaciones y desarrollo** · H10 a H12, H17 a H20, H40 a H44

Validar con dos marcas y referencias repetidas. Acordar el historial de cierres y avisos. Cronometrar carga, reserva y envío real con permiso. Separar costo de operación por cliente del costo de plataforma.

## Criterios de salida y pruebas adicionales

### Integridad del anuncio

Probar una venta y un alquiler con el mismo inmueble. Después de reservar, retirar, cerrar y reabrir, cotejar panel, tarjeta, ficha, WhatsApp, mapa y texto de redes. Una URL retirada debe dejar de ofrecerse donde se prepara el mensaje.

### Importes y medidas

Probar 12.500,00 USD y 50 ha a 2.000 USD/ha. El resumen debe incluir el importe correcto y el filtro debe comparar 100.000 USD totales. Distinguir en viviendas superficie del terreno y cubierta. Probar 28,5 y 28.5 ha, mínimos y máximos.

### Contenido y ubicación

Abrir el estudio sin fotos y actualizar el precio desde otra sesión. El texto final debe coincidir con la ficha. Confirmar un contorno de video con centro diferente del acceso y comprobar que se conserva el destino público mientras no se autorice moverlo.

### Operación con el cliente

En un teléfono real y con conectividad representativa, pedir al equipo de Romero que complete un alta y una reserva. El proyecto propone menos de cinco minutos para cargar y menos de diez segundos para reservar. Medir envío, correcciones y reconsultas por separado. Los tiempos aún no están acreditados.

### Publicación y recuperación

Comprobar en un entorno de ensayo el dominio final, los QR, las vistas previas, la invitación, la retirada de materiales de prueba y la restauración de una ficha con sus fotos. Exigir aprobación de inventario y usos de imágenes antes de habilitar el acceso público.

### Fuentes de la decisión de salida

[README.md · 100-105](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L100-L105) · [docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) · [docs/12-operations.md · 52-68](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L52-L68) · [docs/11-agency-system.md · 123-139](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L123-L139) · [app/layout.tsx · 8-12](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/layout.tsx#L8-L12)

Los enlaces conducen al commit auditado. Requieren acceso al repositorio privado.
