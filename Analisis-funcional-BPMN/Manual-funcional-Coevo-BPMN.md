# Coevo Inmobiliarias | Manual de procesos y análisis funcional

[Fuentes en GitHub](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730) · [Manual PDF](pdf/Manual-funcional-Coevo-BPMN.pdf) · [Historias y reglas](Historias-y-reglas.md) · [Guía para la entrevista](Guia-de-validacion.md) · [Diagramas editables](Diagramas.md)

[Procesos BPMN](BPMN/README.md) · [Láminas en PDF](pdf/Procesos-BPMN-Coevo.pdf) · [Arquitectura objetivo](Arquitectura-objetivo.md) · [Arquitectura en PDF](pdf/Arquitectura-objetivo-Coevo.pdf)

Revisión del 24 de diciembre de 2026. Rama main, versión 21a9866. Se volvieron a ejecutar las 67 pruebas del proyecto en local, todas satisfactorias. Se añadieron contrastes en memoria de precio, estado y resumen, sin escribir en la base real ni enviar mensajes.

## 1. Qué problema está documentado

El pedido más concreto de Romero es poder responder una consulta sin volver a reunir fotos y datos. El sistema ya prepara el mensaje y el enlace. Para saber si el trabajo se resolvió falta distinguir una ficha vigente, una respuesta preparada, un envío y un interesado que requiere seguimiento.

El repositorio sí contiene trabajo de análisis previo. Hay una investigación de publicaciones, un resumen de la encuesta, decisiones internas y una descripción del servicio. Esos documentos pertenecen a momentos distintos. El código permite acciones que algunos textos todavía presentan como futuras, y muestra recorridos de demostración que no escriben en la base.

El manual reconstruye cómo funciona la versión estudiada. Las historias están redactadas a partir de esas evidencias. La fuente principal sobre el trabajo declarado por la agencia es la síntesis de su encuesta. Hay además notas de una conversación anterior en el documento de producto. No hubo entrevista nueva, acceso a conversaciones, observación del equipo trabajando ni inspección de registros de producción.

La oportunidad de ordenar la respuesta se sostiene en la encuesta. La existencia de pérdidas de clientes, sus causas y su importe no están cuantificados en el resumen. La afirmación de que se pierden consultas aparece como diagnóstico del proyecto.

[docs/01-product.md · 19-29](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/01-product.md#L19-L29) · [docs/06-discovery-form.md · 45-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56) · [docs/07-open-decisions.md · 7-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L7-L20) · [docs/11-agency-system.md · 9-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L45) · [docs/12-operations.md · 22-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L22-L37) · [ESTADO.md · 7-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L7-L19)

Para analizar el problema de Romero, empezar por P01, P08, P10 y P11. Para delimitar módulos, contrastar P05 y P09 con las matrices y el modelo de datos. Los códigos P, RN, HU y H significan proceso, regla, historia y hallazgo de la auditoría previa.

La etiqueta de una historia indica la evidencia que motivó su redacción. En Código y Prueba, el escenario describe el resultado observado o deducido. En Relato, Brecha, Manual, Decisión o Propuesta sirve para validar con el equipo. No se atribuyen historias textuales a Romero ni se asume que un comportamiento defectuoso sea una política deseada.

| Evidencia | Cómo interpretarla |
| --- | --- |
| Relato | Síntesis de lo declarado en la encuesta. No es la respuesta original ni una frecuencia medida por el sistema. |
| Decisión | Criterio escrito por el equipo del proyecto. Puede diferir de la implementación o seguir pendiente de aceptación por Romero. |
| Manual | Acción fuera de la aplicación o procedimiento operativo documentado. Su cumplimiento real no se verificó. |
| Código | Comportamiento leído en pantalla, lógica o migración vigente. No certifica que alguien lo use en producción. |
| Prueba | Comportamiento respaldado por un caso ejecutado. El alcance se limita a la condición indicada. |
| Brecha | Desacuerdo entre capas, evidencia contradictoria o necesidad no cubierta. La solución sigue abierta. |
| Propuesta | Intención de los documentos o hipótesis de organización indicada expresamente. No equivale a una función entregada. |

## 2. Actores y circuitos

| Actor o canal | Responsabilidad observada o documentada | Fuente |
| --- | --- | --- |
| Propietario de un campo | Ofrece el inmueble directamente en el recorrido rural relatado. No consta un acceso de propietario al panel. | [docs/06-discovery-form.md · 49-50](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L50) |
| Cliente que consulta | Puede explorar la web y preparar una consulta. También puede entrar por carteles, oficina, Instagram, recomendaciones o WhatsApp. | [docs/06-discovery-form.md · 50-52](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L50-L52) · [components/Ficha.tsx · 41-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L41-L51) |
| Inmobiliaria | Aporta material, valida comercialmente, comparte la ficha, registra interesados y cambia estados según el reparto previsto. También puede cargar o editar. | [docs/11-agency-system.md · 9-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L20) |
| Coevo | Configura el sitio y puede operar carga, edición y estados. Se le asignan los portales de forma manual. El contrato definitivo no está aportado. | [docs/11-agency-system.md · 9-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L24) · [docs/12-operations.md · 71-79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L71-L79) |
| Miembro autenticado | Es el actor que la base reconoce en las escrituras examinadas. La pertenencia a una agencia no explica por sí sola qué responsabilidades se delegan. | [supabase/migrations/0001_panel.sql · 13-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L13-L19) · [supabase/migrations/0001_panel.sql · 116-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L116-L122) |
| Canales y proveedores | WhatsApp recibe un enlace preparado. El navegador imprime o exporta. Georef y ARBA aportan datos al mapa. Los portales se tratan fuera del panel. | [docs/12-operations.md · 31-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L37) · [components/Actions.tsx · 8-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L8-L20) · [docs/11-agency-system.md · 18-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L20) |

### Oferta rural declarada

```mermaid
flowchart LR
    A["Propietario"] --> B["Agencia"] --> C["Difusión por WhatsApp"] --> D["Trato individual"]
```

Sólo queda documentado el contacto hasta una posible oferta. P01.

### Respuesta a demanda

```mermaid
flowchart LR
    A["Consulta recibida"] --> B["Buscar propiedad"] --> C["Preparar ficha"] --> D["Operador envía"]
```

El envío ocurre en WhatsApp. La consulta también puede llegar fuera de la web. P06 a P08.

### Captura manual en el panel

```mermaid
flowchart LR
    A["Operador anota"] --> B["Interesado y pedido"] --> C["Comparar inventario"] --> D["Pares pendientes"]
```

La aplicación necesita la carga del operador en el recorrido conectado. P10 y P11.

### Seguimiento de un par

```mermaid
flowchart LR
    A["Pendiente"] --> B["Escribirle"] --> C["Marcar aviso"] --> D["Par registrado"]
```

La marca corresponde a la acción del operador. No acredita entrega. P11.

### Difusión según el servicio

```mermaid
flowchart LR
    A["Ficha aprobada"] --> B["Coevo"] --> C["Carga manual"] --> D["Portal externo"]
```

Responsabilidad documentada. Falta evidencia de conciliación o retiro. P15.

[docs/06-discovery-form.md · 45-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56) · [docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [components/Panel.tsx · 141-169](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L169) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166)

## 3. Índice de procesos

| Proceso | Denominación | Historias | Reglas | Hallazgos |
| --- | --- | --- | --- | --- |
| P01 | El trabajo comercial de Romero | HU01 a HU02 | RN01 a RN03 | — |
| P02 | Agencia, invitación y entrada al panel | HU03 a HU05 | RN04 a RN06 | H43, H44 |
| P03 | Alta a partir de texto o carga manual | HU06 a HU08 | RN07 a RN09 | H03, H13, H14, H34 |
| P04 | Ubicación, contorno y precisión pública | HU09 a HU11 | RN10 a RN12 | H26, H27, H28, H36 |
| P05 | Guardar, publicar y retirar una ficha | HU12 a HU14 | RN13 a RN15 | H08, H30, H33, H39 |
| P06 | Encontrar inmuebles en el catálogo | HU15 a HU17 | RN16 a RN18 | H16, H29, H32 |
| P07 | Leer, consultar e imprimir la ficha | HU18 a HU20 | RN19 a RN21 | — |
| P08 | Responder enviando una ficha | HU21 a HU23 | RN22 a RN24 | H05, H06 |
| P09 | Reservar, cerrar y volver a ofrecer | HU24 a HU26 | RN25 a RN27 | H01, H07, H17, H19 |
| P10 | Registrar y eliminar interesados | HU27 a HU29 | RN28 a RN30 | H04, H09, H10 |
| P11 | Cruzar oferta y demanda y marcar avisos | HU30 a HU32 | RN31 a RN33 | H02, H11, H15 |
| P12 | Preparar publicaciones y videos | HU33 a HU35 | RN34 a RN36 | H21, H22, H23, H24 |
| P13 | Loteos y pieza «Desde arriba» | HU36 a HU38 | RN37 a RN39 | H25, H31, H35 |
| P14 | Interpretar el resumen de actividad | HU39 a HU41 | RN40 a RN42 | H12, H18, H20 |
| P15 | Portales y seguimiento fuera del sistema | HU42 a HU44 | RN43 a RN45 | H37, H38, H40 |

## 4. Procedimientos, reglas e historias

### P01   /   El trabajo comercial de Romero

**Relato y decisiones.** Agencia y propietario de un campo. Reconstruir cómo se presentan las propiedades y por qué se repite el trabajo. Para esta secuencia se usa la síntesis de la encuesta del 18/12/2026.

**Entrada.** El dueño ofrece un campo. Para casas y lotes, la fuente identifica las redes como canal de venta, sin describir cómo se capta cada propiedad.

```mermaid
flowchart LR
    A["Oferta directa"] --> B["Difusión del campo"] --> C["Contacto individual"] --> D["Posible oferta"]
```

**BPMN 2.0 · Circuito comercial informado**

![Proceso P01](BPMN/SVG/P01.svg)

[Abrir el modelo P01](BPMN/P01.bpmn) · [Ampliar el gráfico](BPMN/SVG/P01.svg)

Se muestran dos recorridos mencionados en la encuesta. Una oferta por el campo es un resultado posible. La fuente no precisa cómo continúa la negociación.

**Alcance y cautelas.** El ejemplo de una casa vendida en dos semanas no permite inferir el proceso de todas las ventas urbanas.

1. Para campos, el dueño se acerca a la agencia. La síntesis indica que este rubro genera más ingresos y más trabajo.
2. La agencia difunde información por listas de WhatsApp entre personas del sector. Para lotes y casas, el documento destaca la difusión en redes.
3. El trato con un posible comprador de campo continúa uno a uno. Se repiten pedidos de precio, ubicación, medidas, financiación y material visual.
4. La encuesta menciona unas tres semanas hasta una oferta. El resumen no identifica el mecanismo de negociación, reserva, escrituración ni cobro.

**Resultado.** Hay una oferta potencial y consultas por responder. El equipo declara que sigue a los interesados en una planilla y dedica entre 5 y 10 horas semanales a redes.

**Límite o excepción.** Las tres semanas corresponden a una oferta. La venta de una casa en dos semanas es un caso narrado. Ninguna cifra constituye una promesa de plazo.

**Para validar.** ¿Cómo pasaron del primer mensaje a la última oferta real? Pedir un caso rural y uno urbano anonimizados. Identificar qué datos se vuelven a escribir y en qué paso se pierde tiempo.

Evidencia del proceso · [docs/06-discovery-form.md · 45-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56) · [docs/01-product.md · 12-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/01-product.md#L12-L21) · [docs/07-open-decisions.md · 7-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L7-L9) · [docs/11-agency-system.md · 9-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L22)

**RN01 · Relato.** La automatización prioritaria en la respuesta abierta es enviar la ficha. Mapa, videos y web corresponden a la selección de tres deseos para 2027.

[docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56)

**RN02 · Relato.** WhatsApp, Instagram, carteles, recomendaciones y oficina son entradas declaradas. Una consulta puede existir fuera de la aplicación.

[docs/06-discovery-form.md · 50-52](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L50-L52)

**RN03 · Decisión.** Coevo planteó un servicio con carga y soporte, y operación compartida. El alcance comercial, el precio y las personas del piloto aún requieren confirmación.

[docs/07-open-decisions.md · 7-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L7-L9) · [docs/07-open-decisions.md · 30-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L30-L31) · [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144) · [docs/11-agency-system.md · 9-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L19)

#### HU01 · P01 · Relato

**Como integrante de Romero quiero reutilizar la ficha para responder sin volver a reunir fotos y datos.**

- **Dado** una consulta sobre un inmueble.
- **Cuando** se prepara la respuesta.
- **Entonces** contrastar los datos pedidos con la ficha y registrar qué hubo que completar a mano.

RN01 · [docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56)

#### HU02 · P01 · Relato

**Como integrante de la inmobiliaria quiero ubicar y clasificar mi inventario para poder mostrarlo en conjunto.**

- **Dado** las propiedades que la agencia reconoce como vigentes.
- **Cuando** se consulta el mapa.
- **Entonces** cotejar el universo visible y la clasificación con el inventario confirmado por la agencia.

RN01, RN03 · [docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) · [docs/07-open-decisions.md · 7-9](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L7-L9) · [docs/07-open-decisions.md · 30-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L30-L31) · [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144) · [docs/11-agency-system.md · 9-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L9-L19)

### P02   /   Agencia, invitación y entrada al panel

**Manual y conectado.** Coevo y miembro invitado. Distinguir la configuración de la agencia, la identidad de una persona y el acceso a sus datos.

**Entrada.** Coevo dispone de una marca con identificador de ruta y una persona a incorporar. La aplicación puede estar conectada o en modo de muestra.

```mermaid
flowchart LR
    A["Configurar marca"] --> B["Vincular cuenta"] --> C["Iniciar sesión"] --> D["Cargar panel"]
```

**BPMN 2.0 · Alta de acceso y primera entrada**

![Proceso P02](BPMN/SVG/P02.svg)

[Abrir el modelo P02](BPMN/P02.bpmn) · [Ampliar el gráfico](BPMN/SVG/P02.svg)

La identificación de la agencia en la ruta y la comprobación de pertenencia son dos controles distintos. El diagrama se centra en el alta inicial con base conectada.

**Alcance y cautelas.** Se omiten las variantes de correo, código y Google. La disponibilidad concreta depende del entorno. El flujo no asigna facultades por rol que el código no compruebe.

1. La guía enumera marca en el código, recursos, fila de agencia, usuarios, membresías e inventario inicial. La raíz del sitio apunta al piloto.
2. En el entorno conectado se invita por correo y se vincula la cuenta con la agencia. La guía pide usar primero el enlace de invitación.
3. La persona entra desde el panel. Según la configuración, usa enlace o código. La opción de Google está condicionada a su habilitación.
4. La pantalla carga los datos de la agencia según la sesión. Contrastar una cuenta admitida con una sin membresía mediante las pruebas locales.

**Resultado.** Queda una sesión con acceso al panel correspondiente. La marca de la URL y la pertenencia del usuario cumplen funciones diferentes.

**Límite o excepción.** En desarrollo sin base se abre una muestra. La compilación de producción sin base devuelve 404 para el panel. La configuración real de correo no se comprobó en este relevamiento.

**Para validar.** ¿Qué puede hacer cada persona de la inmobiliaria y cada miembro de Coevo? Pedir una matriz nominal de lectura, carga, publicación, cierre y baja, sin solicitar credenciales.

Hallazgos relacionados · H43, H44

Evidencia del proceso · [docs/12-operations.md · 61-79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L79) · [lib/tenants.ts · 20-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L20-L36) · [app/\[tenant\]/panel/page.tsx · 16-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/panel/page.tsx#L16-L27) · [components/Access.tsx · 63-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Access.tsx#L63-L82) · [test/access.test.ts · 21-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L46)

**RN04 · Código.** Cada agencia tiene un identificador y un slug único. Una persona puede relacionarse con distintas agencias mediante pares usuario y agencia.

[supabase/migrations/0001_panel.sql · 7-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L7-L19)

**RN05 · Código.** Se guardan los roles agency y coevo. Las operaciones revisadas verifican pertenencia. La etiqueta por sí sola no demuestra separación de atribuciones entre ambos roles.

[supabase/migrations/0001_panel.sql · 76-78](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L76-L78) · [supabase/migrations/0001_panel.sql · 116-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L116-L122) · [supabase/migrations/0004_place.sql · 50-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L50-L55) · [test/access.test.ts · 21-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L45)

**RN06 · Manual.** Invitar y asignar una membresía son pasos separados. En desarrollo sin base se habilita un panel de muestra. En producción sin base la ruta de panel responde 404.

[docs/12-operations.md · 61-66](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L66) · [app/\[tenant\]/panel/page.tsx · 16-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/panel/page.tsx#L16-L27)

#### HU03 · P02 · Código

**Como miembro invitado quiero abrir el panel de mi agencia para operar su inventario.**

- **Dado** una sesión vinculada con la agencia.
- **Cuando** se consulta el panel conectado.
- **Entonces** se recuperan su identidad y los datos de esa agencia.

RN04, RN05 · [supabase/migrations/0001_panel.sql · 7-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L7-L19) · [supabase/migrations/0001_panel.sql · 76-78](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L76-L78) · [supabase/migrations/0001_panel.sql · 116-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L116-L122) · [supabase/migrations/0004_place.sql · 50-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L50-L55) · [test/access.test.ts · 21-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L45)

#### HU04 · P02 · Prueba

**Como integrante de una agencia quiero que cada equipo trabaje con su propia cartera.**

- **Dado** una cuenta sin membresía para la agencia solicitada.
- **Cuando** la prueba consulta el panel de esa agencia.
- **Entonces** no se obtiene la cartera de la agencia ajena.

RN05 · [supabase/migrations/0001_panel.sql · 76-78](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L76-L78) · [supabase/migrations/0001_panel.sql · 116-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L116-L122) · [supabase/migrations/0004_place.sql · 50-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L50-L55) · [test/access.test.ts · 21-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L21-L45)

#### HU05 · P02 · Manual

**Como operador de Coevo quiero incorporar una inmobiliaria para preparar su sitio.**

- **Dado** una segunda marca.
- **Cuando** se contrastan los pasos de incorporación.
- **Entonces** se identifican cambios de configuración, archivos, registros e invitaciones. El alta autónoma queda pendiente.

RN06 · [docs/12-operations.md · 61-66](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L66) · [app/\[tenant\]/panel/page.tsx · 16-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/panel/page.tsx#L16-L27)

### P03   /   Alta a partir de texto o carga manual

**Panel conectado.** Miembro de la inmobiliaria o de Coevo. Transformar el texto disponible en una ficha revisable. La lectura automática se basa en expresiones del código.

**Entrada.** En Propiedades se elige Agregar. La fuente puede ser texto enviado por la agencia. También existe la opción de continuar sin texto.

```mermaid
flowchart LR
    A["Agregar"] --> B["Pegar o continuar"] --> C["Revisar datos"] --> D["Completar ubicación"]
```

**BPMN 2.0 · Preparar la ficha de un inmueble**

![Proceso P03](BPMN/SVG/P03.svg)

[Abrir el modelo P03](BPMN/P03.bpmn) · [Ampliar el gráfico](BPMN/SVG/P03.svg)

Continuar sin texto también permite llegar al formulario. La lectura del texto propone valores que el operador puede corregir antes de guardar.

**Alcance y cautelas.** El final representa un formulario abierto. Completar la ubicación corresponde a P04 y la confirmación de la ficha, a P05.

1. El operador pega una descripción o pulsa «Seguir sin texto». El sistema prepara datos en memoria.
2. La aplicación busca tipo, operación, zona, precio, superficie y otras características. Enumera algunos faltantes.
3. El operador revisa el título, zona, tipo, operación, financiación, descripción, etiquetas y datos destacados. Puede añadir fotos.
4. Si falta el punto, el formulario abre el editor de ubicación. El guardado y la visibilidad se estudian en P04 y P05.

**Resultado.** Hay un formulario por confirmar. El texto interpretado aún puede corregirse. Abrirlo no acredita que exista un borrador persistente.

**Límite o excepción.** El tipo inicial puede resultar casa y la operación, venta. La negación y coincidencias parciales pueden cambiar la interpretación. «Gastronomía» llegó a sugerir gas en la auditoría. El campo de 28,5 ha figura con aptitudes distintas en los materiales.

**Para validar.** ¿Qué campos necesita validar la agencia para un campo, un lote, una casa, un departamento y un local? Pedir textos reales anonimizados y marcar los datos que nunca se deben deducir.

Hallazgos relacionados · H03, H13, H14, H34

Evidencia del proceso · [components/EditListing.tsx · 27-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L27-L45) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93) · [lib/draft.ts · 39-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L69) · [supabase/migrations/0003_listings.sql · 17-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L37) · [ESTADO.md · 18](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L18)

**RN07 · Código.** El borrador interpreta como alquiler una coincidencia del patrón de alquiler y en otro caso elige venta. Si no identifica el tipo, el alta puede partir de casa.

[lib/draft.ts · 39-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L55) · [components/EditListing.tsx · 30-38](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L38)

**RN08 · Código.** La lista de faltantes varía por tipo y puede advertir falta de precio, fotos o superficie. Advertencia y obligatoriedad al guardar son controles diferentes.

[lib/draft.ts · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L61-L69) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93)

**RN09 · Código.** La base admite campo, lote, loteo, casa, departamento y local. Título y zona tienen entre 1 y 80 caracteres tras recortar. Se admite venta o alquiler.

[supabase/migrations/0003_listings.sql · 17-28](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L28)

#### HU06 · P03 · Código

**Como operador quiero pegar el aviso existente para aprovechar su información.**

- **Dado** un texto sobre un campo.
- **Cuando** se pulsa Seguir.
- **Entonces** aparece una propuesta editable con los datos reconocidos y advertencias según el texto.

RN07, RN08 · [lib/draft.ts · 39-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L55) · [components/EditListing.tsx · 30-38](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L38) · [lib/draft.ts · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L61-L69) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93)

#### HU07 · P03 · Código

**Como operador quiero iniciar la carga aunque todavía no tenga una descripción preparada.**

- **Dado** un inicio sin texto.
- **Cuando** se continúa manualmente.
- **Entonces** se abre el formulario y puede completarse el inmueble. Al guardar sin punto se solicita ubicación.

RN08, RN09 · [lib/draft.ts · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L61-L69) · [components/EditListing.tsx · 81-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L81-L93) · [supabase/migrations/0003_listings.sql · 17-28](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L28)

#### HU08 · P03 · Brecha

**Como operador quiero distinguir lo confirmado de lo supuesto para evitar publicar datos falsos.**

- **Dado** un aviso que niega el alquiler o menciona gastronomía.
- **Cuando** se interpreta el texto.
- **Entonces** contrastar operación y servicios contra el original. El caso auditado invalida la aceptación automática.

RN07 · [lib/draft.ts · 39-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L39-L55) · [components/EditListing.tsx · 30-38](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L38)

### P04   /   Ubicación, contorno y precisión pública

**Panel y mapa.** Operador y visitante. Determinar qué lugar conserva el panel y qué referencia geográfica recibe una persona que visita la web.

**Entrada.** Una propiedad en carga o edición requiere un punto. Puede haber una referencia de localidad, calle, partida o una geometría de apoyo.

```mermaid
flowchart LR
    A["Buscar o marcar"] --> B["Elegir punto"] --> C["Definir precisión"] --> D["Ver mapa público"]
```

**BPMN 2.0 · Definir la ubicación de la ficha**

![Proceso P04](BPMN/SVG/P04.svg)

[Abrir el modelo P04](BPMN/P04.bpmn) · [Ampliar el gráfico](BPMN/SVG/P04.svg)

El circuito presenta la búsqueda asistida y su alternativa manual. El contorno es opcional. Las fuentes externas ayudan a ubicar el terreno, sin certificar qué parte está a la venta.

**Alcance y cautelas.** También se puede marcar directamente o utilizar la ubicación del dispositivo. La exposición del punto en la web depende del nivel elegido y del guardado posterior.

1. El operador busca localidad o calle, busca una partida o utiliza su ubicación. Puede marcar manualmente en el mapa.
2. Cuando corresponde, selecciona parcelas o dibuja un contorno. La guía limita la fuente de ARBA a la provincia de Buenos Aires.
3. Elige cuán precisa será la posición pública y confirma. Al guardar la ficha se conservan punto, nivel y contorno opcional.
4. La consulta pública con base aplica la cuadrícula según la precisión. La ficha muestra una leyenda y ofrece indicaciones sólo para un punto exacto.

**Resultado.** La ficha privada conserva el punto. La respuesta pública ordinaria omite el contorno original. Las piezas exportadas y los polígonos dibujados sobre una foto requieren análisis separado.

**Límite o excepción.** Un cruce de calles o centro de localidad puede haberse marcado exacto. Un contorno catastral sugerido o dibujado no acredita por sí mismo la superficie que se comercializa.

**Para validar.** ¿Quién confirma el acceso real, la superficie y el nivel de exposición por canal? Pedir un campo con acceso distinto del centro del predio y un loteo con varias parcelas.

Hallazgos relacionados · H26, H27, H28, H36

Evidencia del proceso · [docs/12-operations.md · 31-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L37) · [components/PlaceEditor.tsx · 145-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L145-L174) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [lib/public.ts · 29-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L29-L37) · [lib/camera.ts · 35-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/camera.ts#L35-L36)

**RN10 · Código.** Se conservan cinco niveles. Exacto usa radio 0, cercanía 500 m, paraje y zona 2.000 m y partido 8.000 m. El radio es una representación gráfica.

[lib/public.ts · 29-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L29-L45)

**RN11 · Código.** El contorno admite fuentes arba o mano y entre 1 y 60 anillos. La consulta pública enumera los datos que devuelve y omite outline.

[supabase/migrations/0004_place.sql · 7-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L7-L24) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [docs/12-operations.md · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L35)

**RN12 · Prueba.** Las indicaciones dependen de que la ubicación sea exacta. Un nivel de precisión designa lo que se muestra, sin verificar por sí mismo la calidad del punto.

[lib/camera.ts · 35-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/camera.ts#L35-L36) · [test/camera.test.ts · 9-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/camera.test.ts#L9-L17)

#### HU09 · P04 · Código

**Como operador quiero indicar un paraje para mostrar la zona sin entregar el punto privado.**

- **Dado** un campo con nivel paraje.
- **Cuando** se solicita la ficha pública.
- **Entonces** se muestra la referencia de paraje, con círculo de 2 km y sin contorno privado en la respuesta.

RN10, RN11 · [lib/public.ts · 29-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L29-L45) · [supabase/migrations/0004_place.sql · 7-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L7-L24) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [docs/12-operations.md · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L35)

#### HU10 · P04 · Prueba

**Como visitante quiero reconocer si puedo usar la ubicación para llegar.**

- **Dado** una propiedad aproximada y otra exacta.
- **Cuando** se comparan sus fichas.
- **Entonces** la acción Cómo llegar corresponde sólo a la exacta.

RN12 · [lib/camera.ts · 35-36](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/camera.ts#L35-L36) · [test/camera.test.ts · 9-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/camera.test.ts#L9-L17)

#### HU11 · P04 · Manual

**Como operador quiero continuar la localización si falla la fuente externa.**

- **Dado** una búsqueda sin resultado utilizable.
- **Cuando** se opta por la vía manual.
- **Entonces** se puede marcar el punto y dibujar el contorno. Sigue pendiente confirmar su exactitud.

RN11 · [supabase/migrations/0004_place.sql · 7-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L7-L24) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [docs/12-operations.md · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L35)

### P05   /   Guardar, publicar y retirar una ficha

**Panel conectado.** Miembro de la agencia o Coevo. Pasar del formulario al inventario y comprobar su efecto en la web.

**Entrada.** El operador inicia un alta o una ficha abierta para editar. La agencia debe resolver qué material permite publicar.

```mermaid
flowchart LR
    A["Revisar detalles"] --> B["Elegir visibilidad"] --> C["Guardar versión"] --> D["Verificar web"]
```

**BPMN 2.0 · Control de versión y visibilidad**

![Proceso P05](BPMN/SVG/P05.svg)

[Abrir el modelo P05](BPMN/P05.bpmn) · [Ampliar el gráfico](BPMN/SVG/P05.svg)

En edición se compara la versión abierta con la guardada. La rama de alta obtiene una referencia sin colisión. Se representa el camino de datos válidos.

**Alcance y cautelas.** La visibilidad sólo describe la lectura pública ordinaria. El formulario no deja constancia de una aprobación independiente. El retiro de fotos se gestiona aparte.

1. En Propiedades, revisar que la selección siga siendo la deseada después de filtrar. Abrir Editar o completar un alta.
2. Añadir fotos, cambiar la portada o quitarlas. Revisar precio, datos destacados y financiación. La carga del archivo precede al guardado de la ficha.
3. Decidir «Mostrar en la web». La opción viene activada en el alta. Guardar. El sistema asigna referencia y versión o compara la versión al editar.
4. Verificar el detalle del panel y hacer una nueva lectura pública. Una referencia retirada deja de resolverse en la ruta ordinaria de ficha.

**Resultado.** La base conserva el inmueble y la visibilidad. Se registra un alta, una edición o un cambio de precio. Las fotos tienen un ciclo independiente.

**Límite o excepción.** Una ficha oculta continúa en el panel. Una imagen quitada puede seguir accesible. El modelo revisado no identifica un aprobador separado. El inventario inicial requiere confirmación comercial. Si hay conflicto de versión, el panel intenta refrescar el dato guardado.

**Para validar.** ¿Quién autoriza primera publicación, cambio de precio y retiro? Presentar el caso de un operador que carga y otro que aprueba. Pedir evidencia del último retiro y de qué pasó con las fotos.

Hallazgos relacionados · H08, H30, H33, H39

Evidencia del proceso · [components/EditListing.tsx · 67-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L67-L93) · [components/EditListing.tsx · 142-148](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L142-L148) · [supabase/migrations/0004_place.sql · 48-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L48-L85) · [docs/11-agency-system.md · 11-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L19) · [docs/12-operations.md · 37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L37) · [components/Panel.tsx · 72-82](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L72-L82)

**RN13 · Código.** La referencia es única por agencia. Las altas evitan nombres de rutas y agregan sufijo ante colisión. En edición se contrasta la marca temporal de la ficha.

[supabase/migrations/0003_listings.sql · 17-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L22) · [supabase/migrations/0004_place.sql · 55-76](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L55-L76) · [test/listings.test.ts · 46-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L46-L51)

**RN14 · Código.** Se admiten hasta 30 fotos y 12 datos destacados. El panel prepara las fotos para su carga. Eliminar el vínculo con la ficha no elimina el objeto.

[supabase/migrations/0003_listings.sql · 2-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L2-L15) · [supabase/migrations/0003_listings.sql · 141-143](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L141-L143) · [docs/12-operations.md · 37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L37) · [components/EditListing.tsx · 70-79](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L70-L79)

**RN15 · Brecha.** La guía asigna la aprobación a la agencia. El alta inicia con publicación activa y la función recibe un indicador de visibilidad. No hay una etapa de aprobación registrada en ese flujo.

[docs/11-agency-system.md · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L14) · [components/EditListing.tsx · 30-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L37) · [supabase/migrations/0004_place.sql · 67-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L67-L85) · [test/listings.test.ts · 33-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L33-L45)

#### HU12 · P05 · Prueba

**Como operador quiero retirar una ficha para que deje de verse en el catálogo.**

- **Dado** una ficha publicada.
- **Cuando** se desmarca la visibilidad y se guarda.
- **Entonces** la consulta pública nueva la omite y la referencia se conserva en el panel.

RN15 · [docs/11-agency-system.md · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L14) · [components/EditListing.tsx · 30-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L37) · [supabase/migrations/0004_place.sql · 67-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L67-L85) · [test/listings.test.ts · 33-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L33-L45)

#### HU13 · P05 · Prueba

**Como operador quiero detectar una edición simultánea de la misma ficha.**

- **Dado** dos personas que abren la misma versión.
- **Cuando** la segunda guarda después de la primera.
- **Entonces** la segunda escritura de la ficha recibe conflicto de versión.

RN13 · [supabase/migrations/0003_listings.sql · 17-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L22) · [supabase/migrations/0004_place.sql · 55-76](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L55-L76) · [test/listings.test.ts · 46-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L46-L51)

#### HU14 · P05 · Brecha

**Como agencia quiero identificar quién autorizó publicar el inmueble.**

- **Dado** una ficha visible.
- **Cuando** se revisa la evidencia de publicación.
- **Entonces** la visibilidad y el registro de edición resultan insuficientes para reconstruir una aprobación separada.

RN15 · [docs/11-agency-system.md · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L11-L14) · [components/EditListing.tsx · 30-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L30-L37) · [supabase/migrations/0004_place.sql · 67-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L67-L85) · [test/listings.test.ts · 33-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/listings.test.ts#L33-L45)

### P06   /   Encontrar inmuebles en el catálogo

**Web pública.** Visitante o integrante de la agencia. Entender qué conjunto se consulta y por qué una búsqueda puede diferir de la lista interna de interesados.

**Entrada.** Una persona accede a la ruta de una agencia reconocida por la aplicación.

```mermaid
flowchart LR
    A["Abrir catálogo"] --> B["Buscar y filtrar"] --> C["Revisar opciones"] --> D["Abrir referencia"]
```

**BPMN 2.0 · Explorar el catálogo público**

![Proceso P06](BPMN/SVG/P06.svg)

[Abrir el modelo P06](BPMN/P06.bpmn) · [Ampliar el gráfico](BPMN/SVG/P06.svg)

Para una marca conocida, la fuente depende de la configuración. Un error al leer una base configurada no activa la carga desde el archivo.

**Alcance y cautelas.** El visitante puede abrir una referencia desde los resultados. El diagrama muestra una búsqueda. Un nuevo filtro vuelve a calcular la lista.

1. La aplicación resuelve la marca. Si está configurada para base de datos consulta las fichas publicadas. En el modo sin base usa el archivo.
2. El visitante elige grupo o escribe términos. Las reglas interpretan palabras, tipos y determinados límites de monto o superficie.
3. La vista permite revisar resultados y mapa. Comprobar precio, unidad, zona y estado en cada opción.
4. Al elegir la propiedad se abre su referencia. La ficha también calcula hasta tres sugerencias por grupo y superficie.

**Resultado.** Se obtiene una selección pública. Explorar o buscar no crea una persona interesada en la base.

**Límite o excepción.** El buscador y las coincidencias manejan distinto un precio faltante. En la web pública sin base puede aparecer el archivo de muestra. Las vistas de ensayo del loteo tienen rutas propias.

**Para validar.** ¿Se deben listar reservas y cierres como antecedentes? Comparar resultados esperados para «hasta USD 5.000», «más de 30 ha» y un lote sin precio, distinguiendo buscador y asesor.

Hallazgos relacionados · H16, H29, H32

Evidencia del proceso · [lib/tenants.ts · 30-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L44) · [components/Explorer.tsx · 13-32](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Explorer.tsx#L13-L32) · [lib/insights.ts · 82-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L82-L87) · [lib/insights.ts · 99-123](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L123) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44)

**RN16 · Código.** La consulta conectada incluye inmuebles publicados y no exige estado disponible. Si falta la fila de estado muestra disponible. Con base configurada, un fallo de consulta se diferencia del modo sin base.

[supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [lib/tenants.ts · 30-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L44)

**RN17 · Código.** Lote y loteo se agrupan como Lotes. La búsqueda interpreta límites con unidad. La comparación numérica incluye la igualdad aun para expresiones como «más de».

[lib/insights.ts · 5-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L5-L21) · [lib/insights.ts · 99-116](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L116)

**RN18 · Código.** Las sugerencias excluyen la misma referencia, vendidas y alquiladas. Priorizan grupo y superficie y pueden incluir reservadas u otra operación.

[lib/insights.ts · 82-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L82-L87) · [components/Ficha.tsx · 86-94](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L86-L94)

#### HU15 · P06 · Código

**Como comprador quiero encontrar propiedades de un grupo en el mapa.**

- **Dado** un catálogo mixto.
- **Cuando** selecciono Lotes.
- **Entonces** se consideran tanto lote como loteo dentro del grupo.

RN17 · [lib/insights.ts · 5-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L5-L21) · [lib/insights.ts · 99-116](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L116)

#### HU16 · P06 · Código

**Como visitante quiero consultar alternativas desde el detalle.**

- **Dado** una referencia con otras opciones.
- **Cuando** se calculan sugerencias.
- **Entonces** se muestran hasta tres, sin la propia ficha ni las vendidas o alquiladas.

RN18 · [lib/insights.ts · 82-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L82-L87) · [components/Ficha.tsx · 86-94](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L86-L94)

#### HU17 · P06 · Brecha

**Como comprador quiero saber qué significa superar una superficie.**

- **Dado** una propiedad de exactamente 30 ha.
- **Cuando** se aplica «más de 30 ha».
- **Entonces** el límite actual admite la igualdad. La interpretación que se ofrecerá requiere validación.

RN17 · [lib/insights.ts · 5-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L5-L21) · [lib/insights.ts · 99-116](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L116)

### P07   /   Leer, consultar e imprimir la ficha

**Web pública.** Visitante y agencia receptora. Comprender el inmueble y comenzar una consulta identificable.

**Entrada.** La referencia está publicada y pertenece a una agencia configurada. Se llega por catálogo, enlace o QR de ficha.

```mermaid
flowchart LR
    A["Abrir referencia"] --> B["Revisar datos"] --> C["Elegir consulta"] --> D["Pasar a WhatsApp"]
```

**BPMN 2.0 · Consultar, compartir o imprimir**

![Proceso P07](BPMN/SVG/P07.svg)

[Abrir el modelo P07](BPMN/P07.bpmn) · [Ampliar el gráfico](BPMN/SVG/P07.svg)

Se representa una acción por visita a la ficha. La acción de consulta aparece para disponible o consultada. Esta última etiqueta no forma parte del tipo SQL de estado del inmueble.

**Alcance y cautelas.** Compartir e imprimir están fuera del control de estado del botón Consultar. La impresión y el envío se completan fuera del sitio.

1. La página busca la referencia dentro del catálogo de la agencia. Si no está disponible para la web, devuelve la página de recurso no encontrado.
2. Se muestran estado, zona, precio o texto de consulta, financiación si existe, fotos, datos, ubicación y, cuando corresponde, información de campo o loteo.
3. Si la ficha admite consulta, el botón prepara un mensaje a la agencia con título, zona y referencia. También se ofrece compartir o imprimir.
4. El visitante completa el envío en WhatsApp. Para una copia impresa o PDF usa el diálogo de impresión del navegador.

**Resultado.** Queda un texto preparado o una copia local. El panel no recibe automáticamente identidad, conversación ni confirmación de lectura por abrir el enlace.

**Límite o excepción.** Una ficha reservada o cerrada puede conservar Compartir. La vista pública admite la etiqueta «consultada», ausente del catálogo de cuatro estados de la tabla de inmuebles.

**Para validar.** ¿Qué debe poder hacer un visitante sobre una reserva o una venta histórica? Pedir un ejemplo de consulta y de ficha impresa. Acordar qué representa «con consultas» y para qué entidad.

Evidencia del proceso · [app/\[tenant\]/\[ref\]/page.tsx · 25-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L25-L35) · [components/Ficha.tsx · 20-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L20-L51) · [components/Ficha.tsx · 67-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L67-L83) · [lib/public.ts · 83-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L83-L87) · [components/Actions.tsx · 8-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L8-L20)

**RN19 · Código.** Cuando falta precio se muestra «Precio a consultar». Sin fotos hay un reemplazo textual. La financiación sólo se presenta si existe.

[lib/public.ts · 68](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L68) · [components/Ficha.tsx · 37-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L37-L45)

**RN20 · Código.** La ficha habilita consultar para disponible o consultada. Compartir e imprimir se sitúan fuera de esa condición. El estado «consultada» no está en el tipo SQL de estados del inmueble.

[components/Ficha.tsx · 20-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L20-L22) · [components/Ficha.tsx · 46-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L46-L51) · [supabase/migrations/0001_panel.sql · 5](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L5) · [lib/public.ts · 83-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L83-L87)

**RN21 · Código.** El QR de ficha se genera con sitio, agencia y referencia. El QR de Mandar apunta a la agencia. La acción de impresión utiliza el navegador.

[app/\[tenant\]/\[ref\]/page.tsx · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L31-L35) · [app/\[tenant\]/mandar/page.tsx · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/mandar/page.tsx#L11-L14) · [components/Actions.tsx · 20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L20)

#### HU18 · P07 · Código

**Como visitante quiero iniciar una consulta sin tener que describir el inmueble.**

- **Dado** una ficha disponible.
- **Cuando** pulso Consultar.
- **Entonces** se prepara el mensaje hacia la agencia con la referencia en mayúsculas. El envío depende de mí.

RN20 · [components/Ficha.tsx · 20-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L20-L22) · [components/Ficha.tsx · 46-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L46-L51) · [supabase/migrations/0001_panel.sql · 5](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L5) · [lib/public.ts · 83-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L83-L87)

#### HU19 · P07 · Código

**Como comprador quiero llevar una copia de la propiedad.**

- **Dado** una ficha pública.
- **Cuando** elijo Imprimir o PDF.
- **Entonces** se abre la impresión del navegador. El QR de esa ficha utiliza la dirección configurada.

RN21 · [app/\[tenant\]/\[ref\]/page.tsx · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L31-L35) · [app/\[tenant\]/mandar/page.tsx · 11-14](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/mandar/page.tsx#L11-L14) · [components/Actions.tsx · 20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L20)

#### HU20 · P07 · Código

**Como interesado quiero saber cuándo debo preguntar el valor.**

- **Dado** una propiedad sin precio publicado.
- **Cuando** abro su detalle.
- **Entonces** se informa que el precio es a consultar.

RN19 · [lib/public.ts · 68](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L68) · [components/Ficha.tsx · 37-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L37-L45)

### P08   /   Responder enviando una ficha

**Web, panel y canal externo.** Integrante de la inmobiliaria. Reducir la repetición de fotos y datos en cada respuesta. Es la necesidad priorizada en la encuesta.

**Entrada.** Existe un pedido específico o una referencia que se quiere compartir. La persona que envía debe reconocer al destinatario.

```mermaid
flowchart LR
    A["Identificar pedido"] --> B["Seleccionar ficha"] --> C["Preparar texto"] --> D["Enviar por fuera"]
```

**BPMN 2.0 · Preparar y enviar una ficha**

![Proceso P08](BPMN/SVG/P08.svg)

[Abrir el modelo P08](BPMN/P08.bpmn) · [Ampliar el gráfico](BPMN/SVG/P08.svg)

Se toma la pantalla Mandar como punto de partida. Copiar es una salida distinta de abrir el canal. La vista previa en el panel es otra vía de preparación.

**Alcance y cautelas.** El envío depende del operador. La aplicación no acredita entrega ni lectura. Marcar un aviso en P11 es una acción independiente.

1. En Mandar se busca por texto. En el panel se puede iniciar desde Propiedades o desde una coincidencia con un interesado.
2. El operador reconoce la propiedad por título, zona, precio y referencia. Para controlar vigencia tiene que revisar la ficha y su estado.
3. Mandar o Copiar prepara título, operación, zona, datos, precio, financiación si existe y enlace. En el diálogo del panel se previsualiza el texto.
4. La acción abre WhatsApp. El operador selecciona destinatario si hace falta y decide si envía. En un aviso asociado puede marcarlo por separado en P11.

**Resultado.** Texto o enlace preparado. Sin una acción adicional con persona identificada, el sistema no conserva una constancia de contacto en este recorrido.

**Límite o excepción.** Se reprodujo una venta cerrada compartible con texto de venta y sin estado. También hay ofertas de propiedades ocultas desde otros accesos. Revisar la ficha antes de usar el mensaje.

**Para validar.** ¿Qué reglas aplican para mandar una disponible, reservada, vendida, alquilada u oculta? Pedir textos de ejemplo y discutir la diferencia entre oferta y antecedente.

Hallazgos relacionados · H05, H06

Evidencia del proceso · [docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) · [components/SendList.tsx · 9-31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L9-L31) · [lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87) · [components/Panel.tsx · 272-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L272-L291) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

**RN22 · Código.** El mensaje saliente incorpora la operación, pero omite el estado comercial. En el sentido inverso, la consulta del visitante sí incorpora la referencia explícita.

[lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87)

**RN23 · Código.** El envío directo de Propiedades comprueba que no esté oculta. Mandar toma los resultados de búsqueda pública. El detalle de interesados usa el comparador sin ese filtro de visibilidad.

[components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 287-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L287-L291) · [components/SendList.tsx · 9-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L9-L25)

**RN24 · Código.** Con teléfono argentino reconocible se prepara el destinatario. Si no se reconoce se deja vacío. Abrir WhatsApp y marcar un aviso son acciones independientes.

[lib/phone.ts · 1-8](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/phone.ts#L1-L8) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

#### HU21 · P08 · Código

**Como vendedor quiero responder con los datos y el enlace ya reunidos.**

- **Dado** una ficha vigente con financiación.
- **Cuando** pulso Copiar desde Mandar.
- **Entonces** el texto preparado incluye datos, financiación y enlace. Copiar no acredita envío.

RN22 · [lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87)

#### HU22 · P08 · Brecha

**Como vendedor quiero evitar mandar como oferta una propiedad ya cerrada.**

- **Dado** un lote vendido que sigue publicado.
- **Cuando** se prepara desde Mandar.
- **Entonces** el mensaje carece de estado. Debe decidirse si se bloquea o se permite como antecedente identificado.

RN22, RN23 · [lib/public.ts · 70-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L70-L87) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 287-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L287-L291) · [components/SendList.tsx · 9-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L9-L25)

#### HU23 · P08 · Código

**Como operador quiero revisar el destinatario antes del envío.**

- **Dado** un interesado sin teléfono reconocible.
- **Cuando** se abre WhatsApp desde el aviso.
- **Entonces** el enlace no selecciona un teléfono y queda a cargo del operador elegirlo.

RN24 · [lib/phone.ts · 1-8](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/phone.ts#L1-L8) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

### P09   /   Reservar, cerrar y volver a ofrecer

**Panel conectado.** Miembro de la agencia o Coevo. Actualizar la disponibilidad comercial, separándola de la visibilidad web y del importe privado de cierre.

**Entrada.** En Propiedades hay una ficha seleccionada y un cambio comercial conocido por el operador. El mecanismo de comprobación de la operación está pendiente.

```mermaid
flowchart LR
    A["Revisar operación"] --> B["Elegir estado"] --> C["Registrar cambio"] --> D["Revisar cierre"]
```

**BPMN 2.0 · Cambiar disponibilidad y registrar el cierre**

![Proceso P09](BPMN/SVG/P09.svg)

[Abrir el modelo P09](BPMN/P09.bpmn) · [Ampliar el gráfico](BPMN/SVG/P09.svg)

El panel permite reservar, volver a disponible o cerrar según la operación. Cambiar de estado limpia el monto vigente y sólo los cierres reciben fecha de cierre.

**Alcance y cautelas.** El importe de una venta es opcional y se actualiza aparte. Se muestra el guardado aceptado. La captura de importes con decimales presenta el defecto H01.

1. El operador revisa el inmueble y su operación. El panel ofrece disponible, reservada y un cierre dependiente de la operación.
2. El sistema compara el estado que el operador vio con el almacenado. Si no coinciden informa de un conflicto. Repetir el mismo estado no genera un cambio adicional.
3. Al cambiar, se registra el valor anterior y posterior, quién y cuándo. Vendida o alquilada reciben fecha de cierre. El cambio no modifica la bandera de publicación.
4. En una vendida se puede guardar un importe privado en USD. Si se cambia de estado, revisar los efectos en el resumen y en el historial.

**Resultado.** El estado actual y la secuencia de cambios quedan en registros distintos. En la fecha de cierre se utiliza la del cambio en el sistema. La guía plantea que el estado sea visible lo antes posible. No se midió un plazo real.

**Límite o excepción.** La interfaz no exige una reserva previa. No se encontró un contrato de reserva con titular, vencimiento o seña. Cambiar la operación en Editar puede dejar un estado incompatible. Guardar el importe privado tampoco compara la versión anterior del importe.

**Para validar.** ¿Cómo se prueba una reserva, se cancela o se reabre una venta? Pedir ejemplos con fechas e importes y decidir qué se mantiene cuando la misma propiedad vuelve al mercado.

Hallazgos relacionados · H01, H07, H17, H19

Evidencia del proceso · [components/Panel.tsx · 100-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L100-L117) · [components/Panel.tsx · 276-287](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L287) · [supabase/migrations/0002_summary.sql · 6-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83) · [docs/11-agency-system.md · 124-126](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L124-L126)

**RN25 · Código.** En venta, el panel ofrece vendida. En alquiler, alquilada. La función de cambio controla el estado anterior sin validar la combinación con la operación guardada por separado.

[components/Panel.tsx · 276-285](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L285) · [supabase/migrations/0002_summary.sql · 6-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L17) · [supabase/migrations/0004_place.sql · 74-81](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L74-L81) · [test/access.test.ts · 52-58](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L52-L58)

**RN26 · Código.** El valor privado es opcional y sólo se actualiza para una propiedad vendida. Si se informa debe ser positivo y menor a mil millones de USD. Cambiar de estado limpia el importe.

[supabase/migrations/0002_summary.sql · 2-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L2-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83)

**RN27 · Brecha.** La captura privada elimina los caracteres no numéricos. Se reprodujo el caso 12.500,00 guardado como 1.250.000. Es un defecto observado, sin constancia de impacto real.

[components/Panel.tsx · 111-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L111-L117) · [supabase/migrations/0002_summary.sql · 19-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L19-L25)

#### HU24 · P09 · Prueba

**Como vendedor quiero registrar una reserva para informar al equipo.**

- **Dado** una ficha disponible.
- **Cuando** dos personas intentan cambiarla partiendo del mismo estado.
- **Entonces** el cambio posterior basado en el estado anterior se rechaza si éste ya cambió.

RN25 · [components/Panel.tsx · 276-285](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L285) · [supabase/migrations/0002_summary.sql · 6-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L17) · [supabase/migrations/0004_place.sql · 74-81](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L74-L81) · [test/access.test.ts · 52-58](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L52-L58)

#### HU25 · P09 · Brecha

**Como integrante de la agencia quiero registrar correctamente la venta para consultar el total.**

- **Dado** un cierre de USD 12.500,00.
- **Cuando** ingreso el importe con separadores argentinos.
- **Entonces** el ensayo lo multiplicó por cien. Validar formato y precisión antes de fijar el criterio de aceptación.

RN26, RN27 · [supabase/migrations/0002_summary.sql · 2-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L2-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83) · [components/Panel.tsx · 111-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L111-L117) · [supabase/migrations/0002_summary.sql · 19-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L19-L25)

#### HU26 · P09 · Prueba

**Como operador quiero conocer el efecto de volver a ofrecer una propiedad.**

- **Dado** una venta con importe registrado.
- **Cuando** se vuelve a disponible.
- **Entonces** el precio y la fecha del cierre actual se limpian. La secuencia de estados se conserva.

RN26 · [supabase/migrations/0002_summary.sql · 2-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L2-L25) · [test/access.test.ts · 73-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L73-L83)

### P10   /   Registrar y eliminar interesados

**Panel conectado.** Miembro de la agencia o Coevo. Representar una búsqueda y recuperar a quién podría interesar una propiedad.

**Entrada.** Llega una consulta por algún canal o se consulta la planilla declarada. Sólo el alta manual del panel se trata aquí como escritura operativa.

```mermaid
flowchart LR
    A["Abrir Interesados"] --> B["Cargar necesidad"] --> C["Guardar registro"] --> D["Consultar o borrar"]
```

**BPMN 2.0 · Alta y eliminación de interesados**

![Proceso P10](BPMN/SVG/P10.svg)

[Abrir el modelo P10](BPMN/P10.bpmn) · [Ampliar el gráfico](BPMN/SVG/P10.svg)

El alta conserva persona y búsqueda en la misma fila. La captura asocia Locales con alquiler y el resto de los grupos visibles con venta. El teléfono es opcional.

**Alcance y cautelas.** El borrado necesita confirmación. El diagrama describe la baja en la aplicación y no presupone cambios en las planillas o las conversaciones externas.

1. En Interesados, pulsar Agregar. Escribir nombre y, si se conoce, teléfono. Elegir el grupo con los botones disponibles.
2. Indicar desde, hasta y presupuesto en USD cuando corresponda. Revisar la unidad del grupo seleccionado.
3. Al guardar, el sistema asigna la operación según grupo, arma el origen a partir de quién anotó el registro y crea una fila de interesado con su búsqueda.
4. Consultar las opciones que muestra el panel. Para eliminar a una persona se pide confirmación. La baja retira también las marcas de aviso relacionadas.

**Resultado.** Queda un registro con persona y criterio de búsqueda juntos. El origen del alta manual identifica al operador, sin especificar por qué canal llegó la consulta.

**Límite o excepción.** Faltan zona y edición de la búsqueda en el recorrido inspeccionado. No se acredita la importación de la planilla ni el registro automático desde WhatsApp. Los puntos decimales se eliminan.

**Para validar.** ¿Una persona puede tener varias búsquedas, zonas o monedas? Pedir encabezados anonimizados de la planilla, ejemplos de cambios, tratamiento de duplicados y cómo registran la autorización de contacto.

Hallazgos relacionados · H04, H09, H10

Evidencia del proceso · [components/Panel.tsx · 31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L31) · [components/Panel.tsx · 141-169](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L169) · [components/Panel.tsx · 295-319](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L295-L319) · [supabase/migrations/0001_panel.sql · 39-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L60) · [supabase/migrations/0001_panel.sql · 143-158](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L143-L158)

**RN28 · Código.** Nombre obligatorio de hasta 80 caracteres, teléfono opcional de hasta 30. Los límites y el presupuesto son opcionales y la base exige valores positivos si se informan.

[supabase/migrations/0001_panel.sql · 39-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L51) · [components/Panel.tsx · 295-307](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L295-L307)

**RN29 · Brecha.** El panel ofrece Campos, Lotes, Casas y Locales. Asigna alquiler para Locales y venta para el resto. La base también admite Departamentos y ambas operaciones.

[components/Panel.tsx · 31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L31) · [components/Panel.tsx · 150-156](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L150-L156) · [supabase/migrations/0001_panel.sql · 45-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L45-L46)

**RN30 · Código.** El panel multiplica las hectáreas por 10.000 y guarda metros cuadrados. Al interpretar el número elimina puntos y trata la coma como decimal. La eliminación de la persona arrastra sus avisos.

[components/Panel.tsx · 141-155](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L155) · [supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 152-158](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L152-L158) · [test/access.test.ts · 59-65](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L59-L65)

#### HU27 · P10 · Código

**Como operador quiero anotar una llamada para encontrar opciones más tarde.**

- **Dado** un nombre sin teléfono.
- **Cuando** guardo una búsqueda válida.
- **Entonces** se crea la fila con origen vinculado a quien la anotó.

RN28 · [supabase/migrations/0001_panel.sql · 39-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L51) · [components/Panel.tsx · 295-307](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L295-L307)

#### HU28 · P10 · Brecha

**Como operador quiero registrar qué tipo de operación pide el interesado.**

- **Dado** una solicitud de casa en alquiler.
- **Cuando** intento cargarla desde Interesados.
- **Entonces** el panel asigna venta a Casas. La intención no queda representada fielmente.

RN29 · [components/Panel.tsx · 31](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L31) · [components/Panel.tsx · 150-156](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L150-L156) · [supabase/migrations/0001_panel.sql · 45-46](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L45-L46)

#### HU29 · P10 · Prueba

**Como miembro del equipo quiero retirar un interesado que pide dejar de figurar.**

- **Dado** una persona con marcas de aviso.
- **Cuando** confirmo su eliminación en el panel conectado.
- **Entonces** se quitan su registro y las marcas dependientes en la base. La planilla externa queda fuera del alcance.

RN30 · [components/Panel.tsx · 141-155](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L141-L155) · [supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 152-158](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L152-L158) · [test/access.test.ts · 59-65](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L59-L65)

### P11   /   Cruzar oferta y demanda y marcar avisos

**Panel conectado.** Integrante de la inmobiliaria. Saber a quién escribirle y evitar repetir una marca de aviso por la misma referencia.

**Entrada.** Hay fichas e interesados. El panel usa los datos cargados al evaluar coincidencias. No se identificó un envío autónomo en este flujo.

```mermaid
flowchart LR
    A["Comparar criterios"] --> B["Listar pendientes"] --> C["Abrir el mensaje"] --> D["Marcar aviso"]
```

**BPMN 2.0 · Evaluar una coincidencia y registrar el aviso**

![Proceso P11](BPMN/SVG/P11.svg)

[Abrir el modelo P11](BPMN/P11.bpmn) · [Ampliar el gráfico](BPMN/SVG/P11.svg)

Se evalúa una pareja de inmueble e interesado. Las reglas de compatibilidad se detallan en el árbol de decisión. Para avisar omite ocultas y parejas ya registradas.

**Alcance y cautelas.** Se puede marcar el aviso sin abrir WhatsApp. La marca no distingue una versión nueva de la oferta. Una escritura fallida puede revertir la marca en pantalla.

1. El comparador descarta reservadas, vendidas y alquiladas. Comprueba grupo y operación. Si se pidió superficie y no se conoce, descarta la ficha.
2. Aplica los límites de medida y el presupuesto según el texto del precio. Para avisar filtra ocultas y pares ya marcados en modo conectado.
3. Por cada par pendiente, Escribirle abre la vista previa. Abrir WhatsApp y enviar quedan a cargo de la persona.
4. El operador elige «Ya le avisé». Se guarda la pareja de interesado y referencia. El detalle puede seguir mostrando el botón Avisado.

**Resultado.** La marca conserva quién la registró y cuándo. El contador representa parejas pendientes de gestionar según el filtro, sin prueba de envío, entrega o respuesta.

**Límite o excepción.** Una rebaja o un reingreso no distingue versiones en la clave del aviso. Un precio por hectárea puede compararse como total. Hay accesos que no aplican el control de ocultas.

**Para validar.** ¿Una rebaja, un reingreso o una modificación de búsqueda justifican avisar otra vez? Pedir al equipo que clasifique pares reales como avisar, consultar primero o descartar.

Hallazgos relacionados · H02, H11, H15

Evidencia del proceso · [lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [components/Panel.tsx · 56-62](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L62) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166)

**RN31 · Código.** El grupo, la operación y las cotas de superficie son filtros. La primera medida reconocida se toma en este orden, Superficie, Terreno, Desde y Cubiertos. La zona no forma parte del comparador.

[lib/match.ts · 5-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L5-L23) · [lib/insights.ts · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L14-L21)

**RN32 · Brecha.** El filtro interno compara precios que comienzan con USD extrayendo dígitos. Si no se obtiene precio, el presupuesto no lo excluye. El filtro público con tope exige valor comparable.

[lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [lib/insights.ts · 103-111](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L103-L111) · [test/match.test.ts · 19-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/match.test.ts#L19-L24)

**RN33 · Código.** Una marca se identifica por interesado y referencia. La repetición no crea otra fila. No hay versión de precio en la clave ni verificación de entrega.

[supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166) · [components/Panel.tsx · 325-332](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L332) · [components/Panel.tsx · 56-59](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L59)

#### HU30 · P11 · Código

**Como asesor quiero ver los avisos pendientes para organizar mi trabajo.**

- **Dado** una oferta visible y disponible que cumple los criterios de dos interesados aún sin marcar.
- **Cuando** consulto Para avisar.
- **Entonces** esa propiedad aporta dos pares al contador.

RN31, RN33 · [lib/match.ts · 5-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L5-L23) · [lib/insights.ts · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L14-L21) · [supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166) · [components/Panel.tsx · 325-332](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L332) · [components/Panel.tsx · 56-59](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L59)

#### HU31 · P11 · Brecha

**Como asesor quiero interpretar bien el presupuesto al ofrecer campos.**

- **Dado** 50 ha a USD 2.000 por ha y un máximo total de USD 5.000.
- **Cuando** se ejecuta el cruce.
- **Entonces** el ensayo lo admite pese a un valor calculado de USD 100.000. Determinar cómo se expresan ambos importes.

RN32 · [lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [lib/insights.ts · 103-111](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L103-L111) · [test/match.test.ts · 19-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/match.test.ts#L19-L24)

#### HU32 · P11 · Código

**Como vendedor quiero marcar a quién ya avisé para quitar un pendiente.**

- **Dado** una pareja de referencia e interesado.
- **Cuando** se registra dos veces la misma marca.
- **Entonces** hay un único registro. Una rebaja por sí sola no genera otra pareja.

RN33 · [supabase/migrations/0001_panel.sql · 54-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) · [supabase/migrations/0001_panel.sql · 160-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L166) · [components/Panel.tsx · 325-332](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L332) · [components/Panel.tsx · 56-59](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L59)

### P12   /   Preparar publicaciones y videos

**Panel conectado.** Persona que prepara contenido. Reutilizar la ficha para armar material y distinguir editar, descargar, aprobar y publicar.

**Entrada.** El operador accede a Contenido o elige Hacer contenido desde una ficha con imágenes.

```mermaid
flowchart LR
    A["Elegir propiedad"] --> B["Elegir momento"] --> C["Ordenar fotos"] --> D["Descargar pieza"]
```

**BPMN 2.0 · Componer y exportar contenido**

![Proceso P12](BPMN/SVG/P12.svg)

[Abrir el modelo P12](BPMN/P12.bpmn) · [Ampliar el gráfico](BPMN/SVG/P12.svg)

Se ilustra una edición con guardado y descarga. El guardado automático de preferencias y la exportación son acciones distintas. La rama de fallo termina en el intento observado.

**Alcance y cautelas.** Sin imágenes se detectó un fallo de apertura. Elegir una pieza de rebaja o cierre no prueba el hecho comercial. La publicación en redes queda fuera del editor.

1. El panel conectado envía al editor las propiedades con fotos. El operador elige una y revisa qué datos se reutilizan.
2. Se elige un motivo de comunicación, alta, cambio de precio o cierre. El sistema compone texto a partir de datos de la ficha.
3. Se ajusta el orden y la selección de imágenes de la ficha y uno de los estilos. El editor intenta guardar los cambios.
4. Se revisa la vista previa, se puede copiar texto y descargar material. El paso de subirlo a una red o enviarlo para aprobación es externo a este editor.

**Resultado.** La base identifica preferencias por agencia, referencia y momento. El archivo exportado queda en el dispositivo. No hay evidencia en ese guardado de publicación social.

**Límite o excepción.** Con cero fotos se observó un fallo de apertura. La pieza abierta puede conservar un precio anterior. Un guardado fallido puede dejar información visible sólo en memoria.

**Para validar.** ¿Debe una rebaja o venta comprobarse con un evento previo? Solicitar una pieza real, la versión de la ficha de la que salió y cómo se dio el visto bueno.

Hallazgos relacionados · H21, H22, H23, H24

Evidencia del proceso · [components/Panel.tsx · 212-221](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L212-L221) · [components/ContentStudio.tsx · 90-121](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L90-L121) · [components/ContentStudio.tsx · 198-237](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L237) · [docs/11-agency-system.md · 70-74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L70-L74) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73)

**RN34 · Código.** El panel filtra por presencia de fotos. El editor distingue los momentos new, price y closed. La elección del momento no valida por sí sola una transición comercial.

[components/Panel.tsx · 215-219](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L219) · [lib/content.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/content.ts#L6-L15) · [components/ContentStudio.tsx · 198-206](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L206)

**RN35 · Código.** Se conservan estilo y referencias de fotos de la ficha. La escritura observada envía título y texto como nulos. La clave es agencia, referencia y momento.

[components/ContentStudio.tsx · 103-120](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L120) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73) · [supabase/migrations/0001_panel.sql · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L168-L174) · [components/Panel.tsx · 215-220](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220)

**RN36 · Brecha.** La selección de contenido guardada reemplaza la anterior para la misma clave. El editor intenta recuperar un guardado fallido en el próximo cambio. No usa el control de versión de la ficha.

[components/ContentStudio.tsx · 103-121](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L121) · [supabase/migrations/0001_panel.sql · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L168-L174) · [test/access.test.ts · 66-72](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L66-L72)

#### HU33 · P12 · Código

**Como operador quiero reutilizar la propiedad para armar un post.**

- **Dado** una ficha con fotografías.
- **Cuando** cambio estilo y orden y el guardado se confirma.
- **Entonces** al volver a ese momento se recuperan las preferencias de fotos y estilo guardadas.

RN34, RN35 · [components/Panel.tsx · 215-219](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L219) · [lib/content.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/content.ts#L6-L15) · [components/ContentStudio.tsx · 198-206](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L206) · [components/ContentStudio.tsx · 103-120](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L120) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73) · [supabase/migrations/0001_panel.sql · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L168-L174) · [components/Panel.tsx · 215-220](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220)

#### HU34 · P12 · Brecha

**Como responsable de la agencia quiero evitar anuncios comerciales incorrectos.**

- **Dado** una ficha sin cierre real.
- **Cuando** selecciono la pieza de cierre.
- **Entonces** el selector permite ese motivo. Queda por validar si se necesita un evento o autorización.

RN34 · [components/Panel.tsx · 215-219](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L219) · [lib/content.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/content.ts#L6-L15) · [components/ContentStudio.tsx · 198-206](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L198-L206)

#### HU35 · P12 · Brecha

**Como editor quiero saber si mis cambios quedaron guardados.**

- **Dado** una interrupción al guardar.
- **Cuando** vuelvo a abrir la misma pieza.
- **Entonces** contrastar la pantalla con una nueva carga desde la base. La memoria local no basta para comprobar persistencia.

RN35, RN36 · [components/ContentStudio.tsx · 103-120](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L120) · [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73) · [supabase/migrations/0001_panel.sql · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L168-L174) · [components/Panel.tsx · 215-220](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220) · [components/ContentStudio.tsx · 103-121](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L121) · [test/access.test.ts · 66-72](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/access.test.ts#L66-L72)

### P13   /   Loteos y pieza «Desde arriba»

**Función y demostración.** Operador de contenido y visitante. Separar la oferta de un lote, el plano ilustrativo sobre una foto y el contorno que se utiliza al generar material aéreo.

**Entrada.** Existe una ficha de terreno. Puede tener una foto con lotes e información por unidad o requerir marcar la superficie para la pieza.

```mermaid
flowchart LR
    A["Identificar predio"] --> B["Revisar contorno"] --> C["Confirmar terreno"] --> D["Preparar pieza"]
```

**BPMN 2.0 · Lotes de la ficha y pieza aérea**

![Proceso P13](BPMN/SVG/P13.svg)

[Abrir el modelo P13](BPMN/P13.bpmn) · [Ampliar el gráfico](BPMN/SVG/P13.svg)

Son dos recorridos independientes. La vista pública representa lotes sobre una foto. La otra ruta corresponde a marcar un terreno en el editor para crear la pieza aérea.

**Alcance y cautelas.** Dejar pendiente una parcela dudosa es el criterio documental. Al confirmar, la aplicación puede modificar también el destino de la ficha. La incidencia H25 sigue abierta.

1. En la ficha pública, si existen foto y elementos de loteo, revisar números, medidas y estados de los lotes. Su forma se expresa sobre la imagen.
2. En el flujo de contenido aéreo se utiliza un contorno o se pide marcarlo. Puede haber una sugerencia de parcela. El equipo debe identificar el predio correcto.
3. Al confirmar el terreno para video se invoca el guardado de la ficha desde el panel. La rutina transmite tanto ubicación como contorno.
4. Contrastar antes y después el enlace de indicaciones, la medida mostrada y la procedencia de la imagen. El archivo derivado es distinto del dibujo público sobre foto.

**Resultado.** Se puede producir una pieza del terreno. El inmueble tiene un estado global. Los datos de cada lote, cuando existen, están anidados y no constituyen filas independientes de estados comerciales.

**Límite o excepción.** En la prueba local con parcela simulada, el destino del lote de 560 m² se movió unos 100 m. El repo pide confirmar qué parcelas se venden. La demo 3D no demuestra inventario real.

**Para validar.** ¿Se vende el conjunto o cada lote? Pedir plano, correspondencia entre número y parcela, medida ofrecida, disponibilidad y acceso. Identificar quién habilita imagen y contorno por canal.

Hallazgos relacionados · H25, H31, H35

Evidencia del proceso · [components/Lots.tsx · 4-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Lots.tsx#L4-L24) · [lib/public.ts · 6-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L6-L15) · [components/PlaceEditor.tsx · 162-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L162-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323) · [ESTADO.md · 8-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L8-L10)

**RN37 · Código.** La vista de lotes necesita una foto y una colección no vacía. Cuenta como libres los elementos con estado disponible. Los puntos de la forma se expresan en píxeles de la foto.

[components/Lots.tsx · 4-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Lots.tsx#L4-L24) · [lib/public.ts · 5-7](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L5-L7)

**RN38 · Brecha.** El editor de terreno para video puede devolver un punto nuevo y el panel lo incorpora en la escritura. El destino público puede cambiar si la precisión lo hace visible.

[components/PlaceEditor.tsx · 57-61](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L57-L61) · [components/PlaceEditor.tsx · 169-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L169-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323)

**RN39 · Decisión.** La guía considera tentativa la parcela sugerida. Si la agencia no la reconoce, la pieza queda sin hacer. La autorización de la imagen para exportar está pendiente.

[docs/11-agency-system.md · 72-74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L72-L74) · [ESTADO.md · 8-8](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L8-L8)

#### HU36 · P13 · Código

**Como visitante quiero ver cuántos lotes figuran disponibles.**

- **Dado** una foto y unidades con estados.
- **Cuando** abro el detalle del loteo.
- **Entonces** la vista cuenta sólo los elementos disponibles y muestra su número y medida, si se informó.

RN37 · [components/Lots.tsx · 4-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Lots.tsx#L4-L24) · [lib/public.ts · 5-7](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L5-L7)

#### HU37 · P13 · Brecha

**Como operador quiero preparar material sin modificar por accidente las indicaciones de llegada.**

- **Dado** un lote con destino conocido.
- **Cuando** se confirma un contorno distinto en la pieza aérea.
- **Entonces** comparar los destinos. El caso auditado cambió el enlace y exige definir si esos datos se guardan por separado.

RN38 · [components/PlaceEditor.tsx · 57-61](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L57-L61) · [components/PlaceEditor.tsx · 169-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L169-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323)

#### HU38 · P13 · Decisión

**Como integrante de la agencia quiero confirmar el terreno antes de difundirlo.**

- **Dado** una parcela sugerida que no puedo reconocer.
- **Cuando** se analiza la pieza.
- **Entonces** según la guía se deja pendiente. No se ha probado una verificación automática de titularidad o lindes.

RN39 · [docs/11-agency-system.md · 72-74](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L72-L74) · [ESTADO.md · 8-8](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L8-L8)

### P14   /   Interpretar el resumen de actividad

**Panel conectado.** Miembro que consulta el resumen. Determinar qué mide cada cifra y qué no puede deducirse de ella.

**Entrada.** El panel recibió inventario interno, interesados, cierres actuales, actividad y pares pendientes.

```mermaid
flowchart LR
    A["Leer inventario"] --> B["Contar cierres"] --> C["Comparar demanda"] --> D["Revisar actividad"]
```

**BPMN 2.0 · Calcular e interpretar el resumen**

![Proceso P14](BPMN/SVG/P14.svg)

[Abrir el modelo P14](BPMN/P14.bpmn) · [Ampliar el gráfico](BPMN/SVG/P14.svg)

La secuencia ilustra las operaciones del cálculo, sin exigir una consulta independiente por indicador. El resumen compara totales por grupo y cuenta estados actuales.

**Alcance y cautelas.** Las ventas reabiertas pueden cambiar el resultado anual. El monto de ventas no representa comisiones ni ingresos de Coevo. Se muestran hasta doce movimientos recientes.

1. Revisar disponibles y reservadas. El cálculo usa la colección interna que recibe, incluidas las ocultas con ese estado.
2. Identificar vendidas y alquiladas que conservan cierre del año actual. El total privado en USD suma las vendidas con importe registrado.
3. Consultar altas de interesados del mes y comparación por grupo. Revisar por separado la operación y el tamaño requeridos si se quiere interpretar la demanda.
4. La sección de actividad combina cambios de estado, avisos, altas de interesados y cambios de ficha. La consulta limita el resultado a doce movimientos recientes.

**Resultado.** Se obtiene una lectura del estado actual del panel. La suma de ventas es un importe declarado de inmuebles. No se identificaron comisiones, ingresos de Coevo ni una contabilidad de caja en ese cálculo.

**Límite o excepción.** La reapertura modifica la cifra anual. El resumen por grupo no representa coincidencias exactas. El historial de actividad no detalla cada campo modificado. Los clics o mensajes entregados no forman parte de esa suma.

**Para validar.** ¿Una reapertura revierte una venta histórica o inicia otra oferta? Pedir un informe mensual real y definir, con ejemplos, el período, el numerador y los filtros de cada indicador.

Hallazgos relacionados · H12, H18, H20

Evidencia del proceso · [components/Panel.tsx · 211-213](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L211-L213) · [lib/summary.ts · 9-26](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L26) · [supabase/migrations/0004_place.sql · 99-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L99-L112) · [supabase/migrations/0002_summary.sql · 10-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L10-L16)

**RN40 · Código.** El indicador de cierres del año cuenta ventas y alquileres que siguen cerrados, con fecha en el año de consulta. La suma USD usa sólo ventas. Ventas sin importe se distinguen por separado.

[lib/summary.ts · 9-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L21)

**RN41 · Código.** La comparación de demanda cuenta interesados por grupo frente a disponibles del mismo grupo. No filtra aquí por operación, zona, presupuesto o publicación.

[lib/summary.ts · 14-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L14-L25) · [components/Panel.tsx · 211-213](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L211-L213)

**RN42 · Código.** La actividad combina cuatro orígenes, ordena por fecha descendente y limita a doce. Si en una edición cambia el precio, el registro de esa escritura se clasifica como precio.

[supabase/migrations/0004_place.sql · 81-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L81-L85) · [supabase/migrations/0004_place.sql · 107-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L107-L112)

#### HU39 · P14 · Código

**Como integrante de la inmobiliaria quiero saber qué ventas carecen de importe.**

- **Dado** una vendida del año sin importe.
- **Cuando** consulto Resumen.
- **Entonces** se cuenta en los cierres y se identifica sin precio. No añade un importe estimado a la suma.

RN40 · [lib/summary.ts · 9-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L21)

#### HU40 · P14 · Brecha

**Como responsable quiero interpretar la demanda por tipo.**

- **Dado** una búsqueda de alquiler y una propiedad en venta del mismo grupo.
- **Cuando** veo la comparación.
- **Entonces** los dos registros pueden compartir renglón sin formar coincidencia comercial.

RN41 · [lib/summary.ts · 14-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L14-L25) · [components/Panel.tsx · 211-213](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L211-L213)

#### HU41 · P14 · Código

**Como integrante del equipo quiero revisar lo último que se cambió.**

- **Dado** más de doce movimientos registrados.
- **Cuando** el panel recupera actividad.
- **Entonces** la respuesta contiene los doce más recientes entre las categorías contempladas.

RN42 · [supabase/migrations/0004_place.sql · 81-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L81-L85) · [supabase/migrations/0004_place.sql · 107-112](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L107-L112)

### P15   /   Portales y seguimiento fuera del sistema

**Documentado o propuesto.** Coevo, inmobiliaria e interesado. Delimitar el trabajo ofrecido como servicio que todavía no cuenta con un flujo operativo completo comprobable en la aplicación.

**Entrada.** Una ficha se prepara para difusión externa. El formulario también recoge actualización de portales y seguimiento entre las tareas repetitivas.

```mermaid
flowchart LR
    A["Ficha de agencia"] --> B["Intervención de Coevo"] --> C["Carga manual"] --> D["Portal externo"]
```

**BPMN 2.0 · Actualización de portales y simulación de Avisame**

![Proceso P15](BPMN/SVG/P15.svg)

[Abrir el modelo P15](BPMN/P15.bpmn) · [Ampliar el gráfico](BPMN/SVG/P15.svg)

El recorrido superior representa el reparto de trabajo previsto para Coevo, no una publicación externa verificada. El segundo es una demostración independiente del producto.

**Alcance y cautelas.** El repositorio no acredita sincronización automática con portales ni creación de interesados desde el formulario simulado. El alta conectada se documenta en P10.

1. La documentación describe una etapa de carga y aprobación por la agencia. El modo de documentar esa aprobación queda abierto en P05.
2. A Coevo se le asigna cargar y actualizar manualmente en portales. No se especifica un conjunto de portales confirmado para Romero.
3. No se encontró en las funciones de escritura revisadas un registro por portal que permita verificar fecha, identificador externo, resultado o retiro.
4. Por otro canal, la demostración representa una conversación o un formulario Avisame. La captura operativa observada en el panel sigue siendo el alta manual de P10.

**Resultado.** Se distingue un compromiso de servicio, una demostración y una función conectada. El repositorio no permite concluir que se completó una publicación externa o que se importó la planilla.

**Límite o excepción.** Los documentos difieren en la etapa de Avisame. La página de resultados para el propietario, el bot, la integración de CRM y el alta autónoma aparecen como planes. No hay prueba aquí de su uso en producción.

**Para validar.** ¿En qué portales se carga, quién reconcilia cambios y quién confirma la baja externa? Pedir el último anuncio actualizado y decidir si se requiere registrar cada resultado o mantenerlo fuera del producto.

Hallazgos relacionados · H37, H38, H40

Evidencia del proceso · [docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [docs/11-agency-system.md · 36-45](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L36-L45) · [docs/11-agency-system.md · 117-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L117-L131) · [components/Arrive.tsx · 19-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Arrive.tsx#L19-L44) · [docs/07-open-decisions.md · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L14-L21)

**RN43 · Decisión.** El reparto documentado atribuye carga y actualización manual de portales a Coevo. El tiempo por carga es una variable que el documento propone medir.

[docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [docs/07-open-decisions.md · 19-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L19-L20)

**RN44 · Propuesta.** El registro web de interesados figura en etapas distintas. El componente de demostración declara que simula el recorrido sin enviar ni guardar.

[docs/07-open-decisions.md · 19-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L19-L20) · [docs/11-agency-system.md · 125-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L125-L131) · [components/Arrive.tsx · 19-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Arrive.tsx#L19-L44)

**RN45 · Propuesta.** La importación de planilla, la integración con un CRM y las métricas para propietarios son intenciones sujetas a definición. Faltan columnas de la planilla y autorización de contacto.

[docs/11-agency-system.md · 117-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L117-L131) · [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144)

#### HU42 · P15 · Manual

**Como operador de Coevo quiero mantener alineados los avisos de portales con las fichas de la inmobiliaria.**

- **Dado** un cambio de estado.
- **Cuando** se revisa el acuerdo de trabajo.
- **Entonces** la guía atribuye la tarea a Coevo. Quedan pendientes el mecanismo de notificación y la evidencia de cumplimiento.

RN43 · [docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) · [docs/07-open-decisions.md · 19-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L19-L20)

#### HU43 · P15 · Propuesta

**Como visitante quiero dejar mis preferencias para que me contacten si aparece algo adecuado.**

- **Dado** la demostración de Avisame.
- **Cuando** se completa el recorrido simulado.
- **Entonces** se ve una simulación. Para aceptarlo como función real faltaría comprobar persistencia, permiso de contacto y gestión de la baja.

RN44 · [docs/07-open-decisions.md · 19-20](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L19-L20) · [docs/11-agency-system.md · 125-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L125-L131) · [components/Arrive.tsx · 19-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Arrive.tsx#L19-L44)

#### HU44 · P15 · Propuesta

**Como inmobiliaria quiero conservar las búsquedas de mi planilla al cambiar de herramienta.**

- **Dado** una planilla cuyos campos aún no se confirmaron.
- **Cuando** se evalúa la importación.
- **Entonces** quedan por acordar equivalencias, duplicados y evidencia de autorización. No hay criterio cerrado de migración.

RN45 · [docs/11-agency-system.md · 117-131](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L117-L131) · [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144)

## 5. Tablas de decisión

### Estado y visibilidad

| Condición | Web | Consultar | Mandar | Avisos | Similares |
| --- | --- | --- | --- | --- | --- |
| Visible y disponible | Sí | Sí | Sí | Según par | Posible |
| Visible y reservada | Sí | No | Sí | No | Posible |
| Visible y vendida | Sí | No | Sí | No | No |
| Visible y alquilada | Sí | No | Sí | No | No |
| Oculta y disponible | No | Fuera | No | No | No |
| Oculta y cerrada | No | Fuera | No | No | No |

**Presencia pública.** La bandera published decide si la consulta pública incluye la ficha. Sin ella, la ficha no se ofrece por su ruta pública ordinaria. El detalle interno de un interesado puede seguir proponiendo una oculta disponible.

**Estado comercial.** Las opciones del panel son disponible, reservada y el cierre que corresponde a la operación. La base modifica estado y operación mediante escrituras separadas. La reserva no es un paso obligatorio para el cierre.

**Lectura de la tabla.** Mandar representa la pantalla pública con búsqueda vacía. Consultar representa la acción de la ficha. Avisos se refiere a Para avisar en el panel conectado. Similares indica elegibilidad, no posición asegurada. La lista presupone una consulta pública nueva.

**Excepciones.** El botón Compartir también aparece en fichas públicas cerradas. La interfaz contempla consultada, pero el tipo SQL de estado del inmueble no. Los lotes embebidos tienen etiquetas propias. No extender esta tabla al estado de cada lote.

[supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [components/Ficha.tsx · 20-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L20-L51) · [components/SendList.tsx · 9-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L9-L25) · [components/Panel.tsx · 56-59](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L59) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [lib/insights.ts · 82-87](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L82-L87)

### Precio, unidades y comparabilidad

Prueba local aislada. Se usó un campo disponible de 50 ha en venta y un interesado compatible con presupuesto de USD 5.000. Se varió sólo el precio y se compararon la búsqueda «hasta USD 5.000» y el cruce interno. Los importes son sintéticos.

| Precio de la ficha | Buscar | Cruzar | Qué demuestra |
| --- | --- | --- | --- |
| Sin precio | Fuera | Admite | La duda se trata distinto. |
| $ 500.000 | Fuera | Admite | El cruce no convierte a USD. |
| USD 2.000 por ha | Admite | Admite | Ambos toman 2.000. |
| USD 100.000 | Fuera | Fuera | Supera el tope. |
| USD 5.000 | Admite | Admite | Incluyen la igualdad. |

**Cálculo de control.** 50 ha × USD 2.000 por ha = USD 100.000. Un presupuesto total de USD 5.000 no cubre el inmueble completo. El ejemplo presupone compra de todo el campo. Debe confirmarse si una búsqueda se expresa por hectárea o por total.

**Moneda e importe.** El editor normaliza formatos simples y puede tratar una cifra sin símbolo como USD. El precio de oferta es texto. El importe privado del cierre es numérico y opcional. El presupuesto del interesado se registra en USD. No son valores intercambiables.

**Superficie.** La función prioriza Superficie, Terreno, Desde y Cubiertos, en ese orden. Si hay límites y no se encuentra medida, el comparador descarta el par. En el alta de búsqueda 28,5 ha equivale a 285.000 m². Usar punto decimal puede multiplicar la superficie.

**Decisión pendiente.** Cuando falta dato, separar la decisión de mostrar en catálogo de la de recomendar al cliente. Solicitar respuestas del equipo para cada fila, para ventas y alquileres y para presupuestos unitarios y totales.

[lib/match.ts · 13-23](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L13-L23) · [lib/insights.ts · 99-116](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L99-L116) · [lib/listing.ts · 3-8](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/listing.ts#L3-L8) · [components/Panel.tsx · 150-156](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L150-L156) · [lib/summary.ts · 9-26](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L26)

## 6. Datos e infraestructura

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

| Dominio | Objetos | Alcance | Evidencia |
| --- | --- | --- | --- |
| Identidad y pertenencia | tenants, memberships, auth.users | Un slug identifica una ruta. La sesión y la pertenencia dirigen la consulta privada. La marca visible se completa desde código. Los roles guardados no definen una matriz comercial completa. | [supabase/migrations/0001_panel.sql · 7-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L7-L19) · [lib/tenants.ts · 6-29](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L6-L29) |
| Inventario | listings, listing_changes | Clave de ficha por agencia y referencia. Contiene operación, publicación, precio textual, financiación, ubicación, fotos, lotes y contorno. La edición controla updated_at. Hay sucesos new, edit y price. | [supabase/migrations/0003_listings.sql · 17-50](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L50) · [supabase/migrations/0004_place.sql · 23-27](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L23-L27) · [supabase/migrations/0004_place.sql · 74-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L74-L85) |
| Disponibilidad | statuses, status_changes | El estado actual comparte agencia y referencia de forma lógica con la ficha. Los cambios guardan origen, destino, autor y fecha. El importe se guarda en el estado actual, separado del precio público. | [supabase/migrations/0001_panel.sql · 21-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L21-L37) · [supabase/migrations/0002_summary.sql · 1-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L1-L25) |
| Interesados y avisos | leads, told | Cada fila de leads combina persona y búsqueda, sin tabla operativa independiente de búsquedas en estas migraciones. told enlaza directamente al interesado. Su clave no incluye el evento de oferta. | [supabase/migrations/0001_panel.sql · 39-60](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L39-L60) · [supabase/migrations/0001_panel.sql · 143-166](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L143-L166) |
| Archivos y piezas | content, fotos, Storage | La composición se guarda por agencia, referencia y momento. Fotos y lotes son datos embebidos en la ficha. Una ruta de foto es distinta del archivo almacenado y de la copia exportada. | [supabase/migrations/0001_panel.sql · 62-73](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L62-L73) · [supabase/migrations/0003_listings.sql · 29-34](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L29-L34) · [supabase/migrations/0003_listings.sql · 141-143](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L141-L143) |
| Lecturas e informes | public_listings y my_panel | La primera consulta selecciona información pública y aplica la precisión. La segunda trae fichas internas, cierres, interesados, avisos, contenido y movimientos. El navegador calcula coincidencias y resumen. | [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [supabase/migrations/0004_place.sql · 89-114](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L89-L114) · [components/Panel.tsx · 56-59](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L59) · [lib/summary.ts · 9-26](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L26) |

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

La medición local previa está en el [anexo de escalabilidad](../Plan-de-escalabilidad-Coevo.md).

## 7. Módulos candidatos

Hipótesis de organización para discutir con el equipo. Se agrupan responsabilidades por los datos que cambian juntos. Ninguna fila exige un servicio, servidor o base de datos independiente.

| Módulo candidato | Procesos | Responsabilidad | Dependencia técnica | Decisión previa |
| --- | --- | --- | --- | --- |
| Agencias y acceso | P02 | Configuración de marca, pertenencia y alcance del usuario. | Sitio, membresías y contexto de agencia. Separar la resolución pública de la autorización interna. | Definir quién invita, edita y aprueba. Una marca nueva aún requiere cambios fuera de la base. |
| Inventario y publicación | P03, P05 | Datos del inmueble y decisión de exponerlo. Diferenciar información recibida, campos inferidos y versión guardada. | Lectura y escritura de fichas, referencias y versiones. Proveer una regla de publicación consultable por todos los canales. | Acordar datos mínimos, moneda, unidad y evidencia de aprobación. Determinar qué identifica una nueva oferta. |
| Ubicación y loteos | P04, P13 | Punto real, precisión pública, contorno, medida y unidades de loteo. | Georef y ARBA, cálculo geográfico, proyección pública y transformaciones para imágenes. | Resolver si una unidad se negocia de manera independiente y quién autoriza la geometría a exportar. |
| Catálogo, ficha y envío | P06, P07, P08 | Lectura pública, filtros, sugerencias, ficha, impresión, QR y texto preparado. | Consultas acotadas, rutas por marca y referencia, verificación de vigencia. Mantener separado el resultado de la conversación. | Definir si se muestran cierres históricos y qué canales admiten una ficha oculta. |
| Disponibilidad y cierres | P09 | Estado actual, transiciones, importe privado y conservación del cierre. | Actualización coherente de operación y estado, concurrencia y fuente para el resumen. | Acordar reserva, vencimiento, reapertura e historial antes de decidir qué cambios deben ser inseparables. |
| Interesados y seguimiento | P10, P11 | Persona, pedido, criterios de coincidencia, pendiente y marca del operador. | Consultas por agencia y comparación con inventario elegible. Procesar por cambios sólo si el volumen lo justifica. | Resolver múltiples búsquedas, contacto autorizado, precios no comparables y vigencia de avisos. |
| Contenido y archivos | P05, P12, P13 | Fotos, estilos, composición y archivos derivados. | Controlar versiones y ciclo de retiro en almacenamiento. Separar la vista previa del procesamiento que pudiera ejecutarse en segundo plano. | Confirmar derechos, material permitido, quién valida rebajas y si hace falta publicar en redes. |
| Resumen y actividad | P14 | Trazar cada indicador hasta su dato de origen y describir su período. | Lecturas agregadas y actividad por agencia. Evaluar historia persistente si se requiere una serie que sobreviva a las reaperturas. | Definir si se informa cartera actual, operaciones históricas o actividad comercial. |
| Operación externa | P01, P15 | Prestación manual de Coevo, planilla y portales. Es una responsabilidad a estudiar, no un conector ya implementado. | Identificar el sistema que manda por dato y canal antes de diseñar intercambio automático. Los portales pueden continuar como tarea manual. | Confirmar canales, volúmenes, acreditación de retiro, importación e integración que el cliente realmente necesita. |

## 8. Verificación de casos críticos

El dato de referencia es la versión fijada del repositorio. Los ensayos H01 a H33 citados en esta selección proceden de la auditoría anterior de esa misma versión. Los siete primeros son reproducciones locales. H33 es un contraste documental.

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

## 9. Trazabilidad de los 48 hallazgos

Los hallazgos de entorno, diseño y documentación conservan su categoría. Vincular un hallazgo a un proceso indica dónde discutirlo. No equivale a haberlo corregido.

| ID | Gravedad anterior | Proceso o ámbito | Hallazgo y fuente primaria |
| --- | --- | --- | --- |
| H01 | P0 | P09 | [El precio de cierre se multiplicó por cien](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L111-L117) |
| H02 | P0 | P11 | [Un precio por hectárea se compara como total](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L23-L29) |
| H03 | P1 | P03 | [La moneda puede quedar decidida por omisión](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/listing.ts#L3-L9) |
| H04 | P1 | P10 | [El punto decimal cambia la superficie buscada](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L146-L162) |
| H05 | P0 | P08 | [Una ficha oculta todavía se puede ofrecer](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L62) |
| H06 | P0 | P08 | [El mensaje de una venta cerrada parece una oferta vigente](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L11-L25) |
| H07 | P0 | P09 | [La misma ficha puede decir alquiler y vendida](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L87-L93) |
| H08 | P1 | P05 | [El filtro puede dejar activo un inmueble que ya no se ve](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L171-L178) |
| H09 | P1 | P10 | [El alta impone la operación y excluye departamentos](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L30-L31) |
| H10 | P1 | P10 | [No se puede filtrar por zona ni corregir una búsqueda](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L93-L101) |
| H11 | P1 | P11 | [«Ya le avisé» no distingue una rebaja ni un reingreso](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) |
| H12 | P2 | P14 | [El resumen mezcla demanda y oferta incompatibles](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L27) |
| H13 | P1 | P03 | [«Gastronomía» agrega gas y una negación da vuelta la operación](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L9-L20) |
| H14 | P1 | P03 | [El borrador completa faltantes sin advertir todos los supuestos](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L26-L45) |
| H15 | P1 | P11 | [Una casa se mide por terreno y otra por superficie cubierta](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L14-L21) |
| H16 | P2 | P06 | [El plural y los límites alteran los resultados](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L90-L122) |
| H17 | P1 | P09 | [Dos guardados de precio o contenido se reemplazan sin aviso](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L74-L79) |
| H18 | P1 | P14 | [La cifra anual depende del estado de hoy](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L10-L16) |
| H19 | P1 | P09 | [Una nueva ficha puede heredar una reserva previa](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L21-L27) |
| H20 | P2 | P14 | [El historial no explica todos los cambios que afectan al público](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L77-L86) |
| H21 | P1 | P12 | [Contenido deja de abrir si no hay fotos](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220) |
| H22 | P1 | P12 | [La pieza abierta conserva un precio anterior](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L37-L39) |
| H23 | P1 | P12 | [Se puede anunciar una venta o rebaja sin que haya sucedido](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L201-L207) |
| H24 | P2 | P12 | [Un guardado fallido puede parecer recuperado](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L126) |
| H25 | P0 | P13 | [Preparar un video puede mover el punto de la web](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L21-L28) |
| H26 | P1 | P04 | [Un multipolígono puede duplicar la superficie](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/land.ts#L38-L43) |
| H27 | P1 | P04 | [El sistema puede llamar catastral a una estimación](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/land.ts#L38-L43) |
| H28 | P2 | P04 | [El panel y SQL eligen centros distintos en empates](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L30-L48) |
| H29 | P0 | P06 | [Dos pantallas de prueba responden en producción](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/muestra/page.tsx#L11-L18) |
| H30 | P1 | P05 | [Ocultar una ficha no retira sus imágenes](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L64-L80) |
| H31 | P1 | P13 | [El exportador conserva un crédito fijo y muestra el terreno](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/basemap.ts#L3-L10) |
| H32 | P1 | P06 | [Sin base, la compilación pública vuelve al catálogo de muestra](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L46) |
| H33 | P0 | P05 | [Las once ofertas aparecen disponibles sin validación vigente](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L33-L37) |
| H34 | P1 | P03 | [La aptitud del campo de 28,5 ha tiene dos versiones](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/public/romero/photos/campo285.jpg) |
| H35 | P1 | P13 | [La superficie del predio no es la de los tres lotes](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/sample-loteo.json#L1-L10) |
| H36 | P1 | P04 | [Un cruce de calles se presenta como destino exacto](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/public/romero/photos/lote625.jpg) |
| H37 | P1 | P15 | [«Avisame» cambia de etapa según el documento](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L14-L21) |
| H38 | P1 | P15 | [El recorrido promete registro automático y métricas sin respaldo actual](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/recorrido/steps.ts#L8-L12) |
| H39 | P1 | P05 | [Aprobar y publicar son acciones indistinguibles](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L8-L20) |
| H40 | P2 | P15 | [El costo del servicio queda fuera de la estimación técnica](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) |
| H41 | P1 | Datos | [El modelo de datos envía a una migración inexistente](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/04-data-model.md#L3-L12) |
| H42 | P2 | Datos | [El diagrama técnico combina planes futuros con la solución actual](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/03-architecture.md#L6-L35) |
| H43 | P2 | P02 | [La segunda inmobiliaria exige más que una fila](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/10-stack-and-saas.md#L27-L36) |
| H44 | P2 | P02 | [Las instrucciones de acceso y publicación se contradicen](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L78-L85) |
| H45 | P1 | Entorno | [La ruta de arranque del README falla en Windows](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/package.json#L8-L20) |
| H46 | P2 | Entorno | [La demo falla en Windows y el arranque real sigue otro camino](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/demo/build.mjs#L8-L18) |
| H47 | P1 | Pruebas | [La prueba de salida a producción deja fuera fallos del negocio](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/navegador.mjs#L36-L51) |
| H48 | P2 | Diseño | [La guía visual y el estado del proyecto describen revisiones distintas](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/09-design-system.md#L16-L20) |

## 10. Información necesaria antes de diseñar

**Captación.** Sólo se describe que propietarios de campos se acercan directamente. Quedan sin detalle la tasación, toma de autorización, vigencia del encargo y comprobación de documentos.

**Operación inmobiliaria.** No se puede reconstruir con estas fuentes una secuencia completa de visitas, ofertas formales, negociación, señas, contratos, comisiones, cobro o escrituración. La marca de cierre del panel cubre sólo una parte.

**Interesados.** Faltan las columnas reales de la planilla, criterio de duplicado, historial de conversación y un ejemplo de cómo se registra autorización para volver a escribir. No se concluye cumplimiento normativo.

**Sitio y contenido.** El material de prueba no acredita derechos, precisión de parcelas, permiso del titular ni vigencia de textos. Revisar por separado web, impresión, redes y video.

**Escala.** Faltan cuentas activas, picos de visitas, volumen de fotos, concurrencia de edición, tiempos de respuesta exigidos y tolerancia a pérdidas. Este análisis no fija servidores, proveedores nuevos ni disponibilidad.

**SaaS y otros productos.** Autoservicio, pagos, planes, cuotas y soporte contractual se estudian aparte. Las desarrolladoras se separaron en la decisión del proyecto. Los costos y fases anteriores son escenarios de planificación.

Sugerencia de trabajo. Recorrer un caso rural y uno urbano con la agencia. Para cada caso, identificar qué ocurrió, quién intervino, qué dato cambió y qué evidencia quedó. Registrar diferencias con este manual antes de elegir una solución técnica.

### Mediciones propuestas, aún sin resultados

**Tiempo de preparación.** Desde la selección de un pedido hasta tener el mensaje revisado. Observar por canal y tipo de inmueble. La encuesta prioriza la tarea, sin dar una línea base.

**Consultas pendientes.** Contar pedidos sin respuesta al inicio y al final de cada jornada observada. Antes definir qué es responder y qué canales se incluyen. El contador de avisos no responde esa pregunta.

**Calidad de la respuesta.** Tomar las fichas enviadas que se puedan cotejar y clasificar errores de vigencia, importe, unidad, operación o ubicación. Acordar la muestra y el responsable.

**Carga y cambios.** Registrar por separado tiempo humano de Coevo y de la agencia en alta, corrección, retiro y actualización de portales. Distinguir espera del cliente de procesamiento técnico.

**Capacidad técnica.** Medir por agencia tamaño de catálogo y panel, latencia, pares evaluados, peso de fotos, exportaciones y ediciones en simultáneo. Usar datos de ensayo, sin mezclar personas reales con muestras.

[docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) · [docs/11-agency-system.md · 22-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L22-L24) · [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144) · [docs/07-open-decisions.md · 14-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L14-L21)

## De la necesidad declarada al módulo candidato

| Necesidad | Origen | Procesos | Cobertura y límites | Módulos propuestos |
| --- | --- | --- | --- | --- |
| Enviar una ficha con menos trabajo | [docs/06-discovery-form.md · 49-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) | P07, P08, P11 | La aplicación arma el mensaje. No se puede demostrar aquí cuánto tiempo ahorra o si el comprador lo recibió. | M04, M06 |
| Inventario regional en un mapa y una web | [docs/06-discovery-form.md · 55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L55) · [docs/01-product.md · 12-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/01-product.md#L12-L15) | P03 a P07 | Hay catálogo y ubicación. Falta validar el inventario autorizado, los puntos y la vigencia. | M02, M03, M04 |
| Preparar videos de inmuebles | [docs/06-discovery-form.md · 55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L55) | P12, P13 | Hay composición y descarga. La revisión, licencia de imágenes y difusión deben validarse. | M07, M03 |
| Dar seguimiento a interesados | [docs/06-discovery-form.md · 50-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L50-L51) | P10, P11 | El alta es manual. Se sugiere a quién contactar. Falta reconciliarlo con la planilla y las consultas reales. | M06 |
| Actualizar portales | [docs/06-discovery-form.md · 50](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L50) · [docs/11-agency-system.md · 18-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L18-L24) | P15 | Es una tarea prevista para Coevo. No se acredita sincronización ni confirmación de baja. | M09 |
| Responder sobre precio, ubicación, medidas, financiación y fotos | [docs/06-discovery-form.md · 52](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L52) | P03 a P08 | La ficha admite estos datos, pero su presencia, precisión y consistencia dependen de la carga y del canal. | M02, M03, M04, M07 |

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

## 11. Arquitectura objetivo

[Abrir el anexo en PDF](pdf/Arquitectura-objetivo-Coevo.pdf)

### 1. Arquitectura objetivo de Coevo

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

### 2. Servicios y fronteras de red

La separación se comprueba si se puede publicar una nueva versión del frontend sin reconstruir la API y si el navegador deja de tener un camino de escritura directo a la base.

**Entrada, DNS y TLS.** Situar un balanceador redundante delante de al menos dos proxies NGINX en nodos diferentes. Permitir sólo dominios registrados y verificados. Rechazar hosts desconocidos, sin marca por defecto. Reemplazar encabezados de reenvío del cliente por valores de la cadena de confianza y renovar certificados sin interrumpir el servicio.

**Rutas del proxy.** Servir la web y sus recursos desde Next.js. Enviar /api/v1/ al backend. Restringir la red de administración. Fijar límites de tamaño, plazos y tiempos de espera por operación. Reintentar lecturas seguras de forma acotada. No repetir una escritura al cambiar de réplica sin una clave de operación verificada.

**Frontend.** Mantener mapa, panel, selección de fotos, vista previa e impresión en el cliente. Usar una imagen independiente por versión. El renderizado de servidor consume la API con el contexto apropiado. No distribuir secretos, credenciales SQL ni el contenido completo del panel al sitio público.

**Backend.** Un único servicio modular inicial puede reunir agencias, inventario, geografía, publicación, disponibilidad, interesados, contenido e informes. Una especificación OpenAPI versionada, pruebas de contrato y compatibilidad con la versión anterior permiten desplegarlo independientemente del frontend.

**Caché y retiro.** Usar caché larga sólo para recursos con versión. Evitar caché compartida de sesiones y respuestas privadas. Para disponibilidad y retiro, empezar con lectura vigente al preparar la respuesta. Si se añade caché pública, incluir agencia y versión y probar la invalidación entre todas las réplicas de Next.js.

**Puertos internos.** Separar tráfico de entrada, aplicación y datos. No exponer PostgreSQL, el coordinador de base, el control del clúster ni las consolas al navegador. Las comprobaciones del balanceador deben retirar una instancia no apta aunque el proceso siga vivo.

**Base actual.** [lib/tenants.ts · 20-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L20-L44) · [lib/session.ts · 60-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/session.ts#L60-L83) · [components/Actions.tsx · 5-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Actions.tsx#L5-L16)

**Documentación técnica.** [NGINX · proxy HTTP](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) · [Next.js · alojamiento propio](https://nextjs.org/docs/app/guides/self-hosting) · [Docker · servicios replicados](https://docs.docker.com/engine/swarm/services/)

### 3. Clerk y la autorización por inmobiliaria

P02 cambia de proveedor de identidad. Las reglas para operar inventario, ver interesados o registrar una venta deben permanecer explícitas en el backend.

**1. Enlace de identidades.** Clerk identifica a la persona. Mantener un identificador interno estable y una correspondencia única entre emisor y sujeto de Clerk. No convertir el identificador de Clerk a UUID. Hoy memberships.user_id referencia auth.users. Preservar el vínculo original durante la migración y revisar los casos ambiguos antes de habilitarlos.

**2. Autenticación de cada solicitud privada.** El frontend obtiene la sesión mediante Clerk. La API debe verificar el token con el SDK de servidor para la instancia correcta, firma, emisor, vigencia, origen autorizado y audiencia cuando corresponda. Si se usan cookies, proteger también las escrituras contra solicitudes cruzadas. No aceptar un ID de usuario declarado por el navegador.

**3. Autorización local.** Propuesta inicial de una única fuente de permisos en PostgreSQL. Resolver la agencia por ruta o dominio verificado y comprobar membresía activa y permiso para la acción en cada solicitud. Admitir varias agencias por persona. Clerk Organizations puede evaluarse después. Evitar dos administraciones de permisos que puedan discrepar.

**4. Transición desde Supabase.** Las políticas y funciones actuales dependen de auth.uid(). Cambiar únicamente la pantalla de acceso rompería ese contrato. Si la API usa SQL directo, llevar usuario y agencia verificados al contexto de cada transacción, adaptar las políticas y revisar funciones con privilegios elevados. El rol normal no debe ser propietario ni tener BYPASSRLS. Probar reutilización de conexiones entre agencias.

**5. Revocación y caída del proveedor.** La baja local impide nuevos accesos a esa agencia aunque el token aún no haya vencido. Con claves públicas válidas y disponibles se pueden verificar sesiones vigentes según política. No extenderlas ante una caída. Una revocación remota no se conoce al instante con validación local. Si no se puede verificar, cerrar el acceso privado y conservar la lectura pública independiente.

**Prueba de salida.** Ensayar una cuenta en dos agencias, otra sin membresía y una revocación con sesión activa. Verificar aislamiento en ficha, fotos, exportación, trabajos, caché y resumen. Ninguna identidad se enlaza únicamente por coincidencia de correo.

**Base actual.** [supabase/migrations/0001_panel.sql · 13-19](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L13-L19) · [supabase/migrations/0001_panel.sql · 76-98](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L76-L98) · [supabase/migrations/0001_panel.sql · 116-122](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L116-L122) · [supabase/migrations/0004_place.sql · 50-58](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L50-L58)

**Documentación técnica.** [Clerk · validación en servidor](https://clerk.com/docs/reference/backend/authenticate-request) · [Clerk · tokens de sesión](https://clerk.com/docs/guides/sessions/manual-jwt-verification) · [PostgreSQL · políticas por fila](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

### 4. PostgreSQL y PostGIS para el inventario

P04, P05, P06 y P13 requieren distinguir ubicación, precisión de publicación, geometría de apoyo y superficie comercial. Un cálculo geométrico no certifica una mensura.

**Punto privado y destino de acceso.** Conservar el punto de navegación confirmado en una geometría Point con SRID 4326 y orden longitud, latitud. Si la agencia necesita un acceso distinto del centro de parcela, guardarlo de forma explícita. El editor de video trabaja con la geometría del terreno. No debe modificar el destino sin una acción de ubicación.

**Contorno y lotes.** Representar contornos geográficos mediante MultiPolygon con origen y versión. Validar anillos, huecos, solapamientos y coordenadas antes de aceptar una migración. Las formas de lotes en la foto actual están en píxeles. Mantenerlas separadas hasta que exista una georreferenciación válida. Dejar para revisión los casos ambiguos.

**Superficie y precio.** Calcular áreas métricas de geometrías válidas mediante geography o una proyección métrica adecuada. Guardar por separado área calculada y superficie comercial confirmada. Una hectárea equivale a 10.000 m². Para precios guardar monto decimal, moneda y unidad. Cuando la unidad sea USD/ha, multiplicar el precio unitario por la superficie comercial confirmada en hectáreas. Sin ella el total queda pendiente.

**Mapa público.** Proyectar primero la ubicación pública autorizada y limitar la búsqueda al rectángulo visible. Aplicar filtros y agrupaciones sobre esa proyección, sin inferir la posición real mediante conteos. Evitar que el contorno privado salga en respuestas, archivos o imágenes sin autorización.

**Índices y medición.** Probar GiST en la geometría consultada y un índice por agencia, publicación y referencia. Usar ST_Intersects en la ventana cuando aplique. Comparar planes y latencia con datos desiguales. Recuperar una ficha por referencia y agencia, dividir el panel en consultas e impedir que una búsqueda descargue toda la cartera.

**Aceptación.** Cotejar pares de coordenadas conocidas, lotes dentro de un predio, multipolígonos y puntos en bordes de cuadrícula. Confirmar que las superficies no se duplican, que el QR conserva su referencia y que el video no cambia Cómo llegar.

**Base actual.** [supabase/migrations/0003_listings.sql · 17-39](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L17-L39) · [supabase/migrations/0004_place.sql · 7-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L7-L24) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323) · [lib/public.ts · 5-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L5-L15)

**Documentación técnica.** [PostGIS · ST_Area](https://postgis.net/docs/ST_Area.html) · [PostGIS · ST_IsValid](https://postgis.net/docs/ST_IsValid.html) · [PostGIS · índices espaciales](https://postgis.net/documentation/faq/spatial-indexes/)

### 5. Servicios Docker y despliegue

La misma imagen debe poder promocionarse entre entornos. Cada servicio se recupera según si conserva datos, atiende solicitudes o procesa trabajos.

**Desarrollo y ensayo.** Docker Compose con contenedores de proxy, frontend, API y PostgreSQL con PostGIS. Incluir el trabajador si hay tareas diferidas. Usar una instancia de desarrollo de Clerk separada y registros sintéticos. Ensayar cada migración con una base descartable e imágenes de prueba. Compose en una sola máquina es útil para integración local.

**Producción distribuida.** Una opción es Docker Swarm con tres gestores en dominios de falla independientes. Se necesitan dos de tres para conservar el control del clúster. Usar nodos con capacidad suficiente para mantener la carga tras perder uno. Elegir si se separa el plano de control de las cargas según presupuesto y riesgo.

**Servicios sin estado.** Al menos dos réplicas de NGINX, Next.js y API repartidas en hosts distintos por servicio. Limitar CPU y memoria. Arrancar nuevas instancias antes de retirar las anteriores si hay capacidad. Declarar comprobaciones de arranque, salud y disponibilidad. Drenar conexiones y revertir la versión si aumentan los errores.

**Trabajos y efectos externos.** Guardar el cambio y el evento pendiente juntos en PostgreSQL. Consumir con reserva temporal de trabajo, número de intentos y clave única por agencia, operación y versión. Antes de ejecutar, volver a comprobar vigencia y permisos. Ante respuesta externa incierta, reconciliar antes de repetir. El flujo manual de WhatsApp se conserva.

**Persistencia y secretos.** Construir imágenes mínimas versionadas, ejecutar sin privilegios innecesarios y entregar secretos en tiempo de ejecución. Mantener roles y credenciales separados por servicio. Las fotos viven en almacenamiento de objetos redundante. Una carga abandonada requiere limpieza controlada y las URLs de entrega deben poder caducar.

**Control de despliegue.** Publicar primero cambios compatibles de esquema, después API y luego frontend. Ejecutar cada migración una vez. Mantener la versión anterior operativa mientras se verifica el cambio. Condicionar el retiro de columnas antiguas a conciliación y fin del plazo de reversión.

**Base actual.** [supabase/migrations/0001_panel.sql · 160-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L160-L174) · [supabase/migrations/0003_listings.sql · 141-143](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0003_listings.sql#L141-L143) · [components/Panel.tsx · 325-333](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L325-L333)

**Documentación técnica.** [Docker · Compose](https://docs.docker.com/compose/how-tos/production/) · [Docker · servicios replicados](https://docs.docker.com/engine/swarm/services/) · [Docker · mayoría de gestores](https://docs.docker.com/engine/swarm/admin_guide/) · [Next.js · alojamiento propio](https://nextjs.org/docs/app/guides/self-hosting)

### 6. Conmutación y recuperación de datos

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

### 7. Qué debe ocurrir ante una falla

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

### 8. Ruta de migración desde el producto actual

La secuencia propuesta mantiene una sola autoridad de escritura por operación. La sustitución de identidad y el cambio físico de base se ensayan en momentos distintos.

**1. Contratos y datos de referencia.** Documentar las llamadas de lib/session.ts y lib/tenants.ts, fijar las respuestas públicas y privadas, inventariar usuarios y rutas de fotos. Repetir los ocho casos críticos. Corregir los errores comerciales antes de abrir el nuevo flujo a clientes.

**2. Extraer la API.** Crear frontend y API desplegables por separado. Encapsular primero las lecturas y después los comandos existentes. Mientras se use Supabase Auth, mantener el contexto del usuario. Comparar resultados con la vía anterior y retirar gradualmente las llamadas directas del navegador.

**3. Introducir Clerk por agencia.** Preparar la correspondencia de identidades, revisar permisos y adaptar las políticas. Probar con dos agencias de ensayo y referencias iguales. Cambiar una cohorte, controlar denegaciones y sesiones. Retirar accesos antiguos cuando ya no sean necesarios. No aceptar identidades alternativas sin verificación explícita.

**4. Migrar la geografía y los archivos.** Instalar PostGIS en el entorno elegido, convertir por lotes y comparar cantidades, precisión pública, áreas y enlaces. Migrar objetos con inventario y verificación. Antes de cambiar el escritor, pausar todas las escrituras o conciliar un corte incremental ensayado.

**5. Pasar a infraestructura distribuida.** Ejecutar el ensayo de pérdida de un nodo, conmutación SQL, restauración y degradación de externos. Repetir los procesos P03 a P14 con la arquitectura nueva. Comparar resultados con el modelo de negocio acordado.

**6. Volver atrás si la verificación falla.** Detener el cambio de tráfico. Si ya hay escrituras nuevas, reconciliarlas antes de reactivar la versión anterior. Revertir aplicación de forma compatible, conservar historial y mantener bloqueadas las operaciones cuyo resultado esté en duda.

**Base actual.** [lib/session.ts · 60-83](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/session.ts#L60-L83) · [lib/tenants.ts · 20-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L20-L44) · [supabase/migrations/0004_place.sql · 29-44](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L29-L44) · [supabase/migrations/0004_place.sql · 89-114](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L89-L114)

**Documentación técnica.** [Clerk · validación en servidor](https://clerk.com/docs/reference/backend/authenticate-request) · [PostgreSQL · políticas por fila](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) · [PostGIS · ST_IsValid](https://postgis.net/docs/ST_IsValid.html)

### 9. Criterios para aceptar la infraestructura

Propuesta de objetivos para ensayo. Son valores de diseño a validar con el equipo y el presupuesto. Todavía no se han medido en esta infraestructura.

**Servicio sin estado.** Objetivo inicial al retirar una réplica o perder un host de aplicación con capacidad restante suficiente, recuperar la atención normal de nuevas solicitudes en menos de 60 segundos. Registrar las solicitudes afectadas y el tiempo hasta estabilidad.

**Base de datos.** Probar una conmutación de hasta cinco minutos ante pérdida de un nodo. Objetivo de cero pérdidas de transacciones confirmadas en ese escenario con sincronía estricta y aislamiento del primario anterior. Registrar por separado transacciones inciertas y casos en que la protección obligue a suspender escrituras.

**Desastre y recuperación.** Objetivos para discutir ante corrupción o pérdida del clúster, RPO de hasta 15 minutos para la base y RTO de hasta cuatro horas para el servicio. RPO mide cuánto dato se acepta perder y RTO cuánto se acepta tardar en recuperar. Fijar aparte los objetivos de objetos y verificar la consistencia conjunta.

**Seguimiento técnico y funcional.** Medir latencia por ruta, tasa de errores, disponibilidad por réplica, saturación de conexiones, demora de replicación, antigüedad del último WAL archivado, fallos de archivos y trabajo pendiente más antiguo. Correlacionar por operación y agencia, sin copiar mensajes, teléfonos, tokens ni coordenadas privadas en los registros.

**Decisiones antes de contratar.** Acordar presupuesto, región, proveedor, equipo de guardia, carga pico por agencia, retención y tolerancia a pausas. La estimación previa para Vercel y Supabase no cubre esta topología distribuida. Las páginas siguientes separan el trabajo de migración de los gastos de servicio.

**Alcance de esta entrega.** Los diagramas y el plan no modifican autenticación, permisos, datos o servidores. El desarrollo de identidad y seguridad requiere revisión humana expresa. Para la migración, preparar por separado contratos, pruebas y estrategia de reversión.

**Base actual.** [docs/11-agency-system.md · 22-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L22-L24) · [docs/12-operations.md · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L69)

**Documentación técnica.** [PostgreSQL · réplica síncrona](https://www.postgresql.org/docs/current/warm-standby.html) · [Patroni · modos de réplica](https://patroni.readthedocs.io/en/latest/replication_modes.html) · [PostgreSQL · recuperación](https://www.postgresql.org/docs/current/continuous-archiving.html) · [Docker · mayoría de gestores](https://docs.docker.com/engine/swarm/admin_guide/)

### 10. Prioridades, plazos e inversión

Escenario de planificación en USD antes de impuestos. Conserva las tareas del plan SaaS y sustituye su estimación económica para esta arquitectura. Los supuestos requieren revisión después de F0.

| Etapa | Semanas | Horas | Trabajo¹ | Operación | Etapa USD | Acum. USD |
| --- | --- | --- | --- | --- | --- | --- |
| F0 · Críticos | 1–3 | 144 | 5.220 | 0 | 5.220 | 5.220 |
| F1 · Piloto | 4–10 | 286 | 10.536 | 200 | 10.736 | 15.956 |
| F2 · Consultas | 11–17 | 294 | 10.908 | 200 | 11.108 | 27.064 |
| F3 · Agencias | 18–25 | 345 | 12.714 | 229 | 12.943 | 40.007 |
| F4 · Avisos | 26–29 | 166 | 6.126 | 114 | 6.240 | 46.247 |
| F5 · Capacidad | 30–39 | 322 | 11.898 | 2.445 | 14.343 | 60.590 |
| F6 · Cobros | 40–49 | 239 | 8.754 | 2.445 | 11.199 | 71.789 |

¹ Incluye reserva del 20 %. Acumulado hasta F5 de USD 60.590. Con F6 opcional llega a USD 71.789.

[Desglose de horas y costos](Costos-por-etapa.csv) · [Tareas y criterios del plan inicial](../Plan-implementacion-SaaS-Coevo.md). Para esta propuesta rigen los importes de este anexo.

**F0 · Resolver los ocho críticos.** Confirmar inventario, retirar las rutas de ejemplo, corregir importes y precios, controlar transiciones, excluir fichas ocultas, preservar el historial y separar el destino de navegación del contorno. Validar H33, H29, H01, H02, H07, H05, H06 y H25 antes de habilitar uso real.

**F1 y F2 · Extraer y probar.** En F1 añadir Compose, NGINX, contratos y una primera operación completa desde el navegador hasta la API. En F2 completar lecturas y comandos, ensayar PostGIS con copias de prueba y comparar con la versión actual. Hasta aquí se prevé un piloto controlado de validación.

**F3 y F4 · Identidad, datos y trabajos.** En F3 validar el acceso con Clerk en dos agencias y ensayar la conversión de datos y fotos. En F4 hacer que los trabajos se reanuden sin duplicar acciones. El cambio definitivo de tráfico depende de las pruebas de F5.

**F5 y F6 · Producción y opción comercial.** F5 incluye distribución, conmutación, restauración y dos semanas de observación. Si pasa los ensayos, habilitar por grupos. F6 añade el cobro y cuatro semanas para observar un ciclo. Sólo avanzar si hay demanda y aprobación de alcance.

**Cómo se estimó.** Capacidad semanal por rol y tarifa por hora en USD. Desarrollo y operaciones 30 h a 35, calidad 10 h a 20 y producto 8 h a 25. Cada etapa dura lo que tarda el rol más cargado, redondeado a semanas, más observación. El trabajo incluye 20 % de reserva. El CSV detalla el esfuerzo añadido por rol.

**Base actual.** [docs/06-discovery-form.md · 45-56](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56) · [docs/11-agency-system.md · 22-24](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L22-L24) · [docs/12-operations.md · 31-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L31-L37)

**Documentación técnica.** [Docker · servicios replicados](https://docs.docker.com/engine/swarm/services/) · [Clerk · validación en servidor](https://clerk.com/docs/reference/backend/authenticate-request) · [PostGIS · ST_Area](https://postgis.net/docs/ST_Area.html)

### 11. Costo mensual de operación

Ejemplo para dimensionar una opción de seis servidores, una máquina de ensayo y dos agencias. Los precios de referencia son públicos. La región, el tamaño, el uso y la capacidad del equipo aún deben validarse.

| Servicio de referencia | Cantidad y precio | USD al mes |
| --- | --- | --- |
| Aplicación · Linux de 4 GB | 3 × USD 24 | 72,00 |
| Datos · Linux de 8 GB | 3 × USD 44 | 132,00 |
| Discos para datos | 3 × 128 GB × USD 0,10 | 38,40 |
| Balanceador Lightsail | 1 × USD 18 | 18,00 |
| Ensayo · Linux de 4 GB | 1 × USD 24 | 24,00 |
| Identidad · Clerk Pro | 1 × USD 20 equivalente | 20,00 |

Referencia al 24 de diciembre de 2026. Subtotal de USD 304,40 por mes antes de provisiones y atención.

**Servicios con precio de referencia.** Tres máquinas para entrada, web, API y gestores Swarm. Otras tres para PostgreSQL, Patroni y etcd. Repartir cada grupo entre tres zonas si están disponibles. Probar que dos máquinas por grupo sostienen la carga. Comprobar latencia de disco y replicación, permisos de aislamiento y redes privadas antes de contratar.

**Provisiones y atención.** Agregar USD 95 mensuales como hipótesis para objetos, archivo WAL y otras copias, monitoreo, correo, dominio y transferencia. Con 16 h de operación adicional a USD 35 y 2 h de soporte a USD 25 por cada una de dos cuentas se suman USD 660. No se incluye una guardia permanente.

**Total después del lanzamiento.** USD 304,40 de referencias más USD 95 de provisiones y USD 660 de atención dan USD 1.059,40 al mes. Si las horas de operación se duplican, el total sube a USD 1.619,40. Revisar también sobreconsumos, retención, impuestos, servicios anteriores simultáneos y mapas.

**Qué se imputó al cronograma.** F0 usa recursos locales. En F1 a F4 se estima un entorno de ensayo de USD 24 más una provisión de USD 100 mensuales para servicios y transición. En F5 y F6 se reserva el costo mensual completo. Se prorratea cada fase por semanas × 12 / 52 y se redondea a dólares enteros.

**Compromisos y límites.** Clerk Pro supone pago anual equivalente a USD 20 mensuales, o USD 240 por año. El prorrateo expresa costo económico. La fecha de pago puede anticipar caja. La capacidad y los tiempos de recuperación sólo se aceptarán tras los ensayos.

**Base actual.** [docs/11-agency-system.md · 143-144](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L143-L144) · [docs/12-operations.md · 61-69](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/12-operations.md#L61-L69)

**Documentación técnica.** [AWS · precios de Lightsail](https://aws.amazon.com/lightsail/pricing/) · [AWS · balanceo entre zonas](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-lightsail-load-balancers.html) · [Clerk · planes](https://clerk.com/pricing)
