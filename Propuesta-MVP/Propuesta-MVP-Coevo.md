# El MVP para Romero | Coevo Inmobiliarias

25 de diciembre de 2026. Propuesta para validar con la inmobiliaria, basada en la revisión 21a9866.

[Versión PDF](pdf/Propuesta-MVP-Coevo.pdf) · [Manual y BPMN](../Analisis-funcional-BPMN/pdf/Manual-funcional-Coevo-BPMN.pdf) · [Investigación de competencia](../Discovery-competencia/pdf/Competencia-Coevo-Romero.pdf) · [Auditoría](../pdf/Auditoria-Coevo-Inmobiliarias.pdf)

Romero debería poder responder desde el celular con una ficha de su marca que muestre el precio correcto, proteja la ubicación y deje claro si la propiedad sigue disponible.

El caso inicial es una inmobiliaria familiar que ofrece campos, viviendas y lotes en el interior bonaerense. El comprador necesita decidir si avanza. El vendedor necesita responder sin volver a reunir datos y fotos, y retomar la conversación cuando algo cambia. La propuesta conserva los códigos del manual para que el equipo pueda rastrear cada decisión.

```mermaid
flowchart LR
    N0["Cargar y confirmar"]
    N1["Publicar la ficha"]
    N2["Responder por WhatsApp"]
    N3["Dar seguimiento"]
    N0 --> N1 --> N2 --> N3
    N4["Cambiar estado"]
    N5["Actualizar la oferta"]
    N6["Revisar avisos pendientes"]
    N7["Comprobar cada portal"]
    N4 --> N5 --> N6 --> N7
```

**Qué lanzar.** Seis módulos principales y tres de apoyo con alcance limitado. La agencia maneja su cartera, el comprador consulta sin cuenta y Coevo asiste con la carga inicial y el control de portales. El mismo inmueble puede tener varias ofertas sucesivas.

**Por qué empezar aquí.** En la encuesta de Romero, la tarea elegida para automatizar fue enviar la ficha. Para 2027 la agencia priorizó mapa, videos y web. El piloto reúne mapa y web en un catálogo, permite preparar el envío y prueba una plantilla de video por separado.

**Qué decidir antes de invertir más.** Comparar una consulta real anonimizada con el método actual y con un catálogo comercial. Si Romero ahorra tiempo, conserva el contacto y acepta pagar por ese beneficio, probar la propuesta con otras agencias. Si una alternativa cubre lo mismo, evaluar integrarla.

[F46 Coevo](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/01-product.md#L1-L17) · [F47 Coevo](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L45-L56) · [F49 Coevo](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L1-L45)

## Módulos funcionales

A identifica un requisito propuesto. P, HU, RN y H remiten a procesos, historias, reglas y hallazgos del manual y de la auditoría. T remite a las pruebas del discovery. Las condiciones de aceptación de este documento son propuestas para validar con Romero.

| ID | Módulo | Origen | Propósito | Alcance inicial | Después |
| --- | --- | --- | --- | --- | --- |
| M01 | Agencias y acceso | P02 | Una administración por agencia | Marca, usuarios, pertenencia y permisos. Coevo realiza el alta inicial y la agencia confirma quién publica y quién cierra. | Autogestión de altas, planes y cobros. |
| M02 | Inventario y publicación | P03, P05 | Una referencia para cada inmueble | Borrador, operación, versión, datos confirmados, unidad de precio, aprobación y retiro. Distinguir el inmueble de cada oferta. | Importaciones masivas y flujos de aprobación configurables. |
| M03 | Ubicación y loteos | P04, P13 | Exponer sólo lo autorizado | Punto privado, acceso confirmado y precisión pública. Mostrar lotes como ofertas simples con referencia y medidas. | Administración de subdivisiones y análisis agronómico. |
| M04 | Catálogo, ficha y envío | P06, P07, P08 | Responder desde el teléfono | Web de marca, mapa y lista, filtros, ficha estable y mensaje revisable con enlace. La persona decide el envío. | Bandeja de conversaciones y automatización de mensajes. |
| M05 | Disponibilidad y cierres | P09 | Una sola disponibilidad vigente | Reserva, cancelación, retiro, venta o alquiler, precio privado e historial. Prevenir dos cambios incompatibles. | Contratos, cobros, liquidaciones y cuotas. |
| M06 | Interesados y seguimiento | P10, P11 | Un próximo paso por pedido | Registrar persona, origen, pedido, contacto permitido, responsable y pendiente. Sugerir opciones y explicar por qué coinciden. | Campañas, puntuación de contactos y bot autónomo. |
| M07 | Contenido y archivos | P05, P12, P13 | Fotos seguras y video de prueba | Fotos autorizadas desde el primer día. Probar una plantilla de video con vista previa, sin alterar ubicación ni estado. | Estudio de edición, generación avanzada y publicación automática. |
| M08 | Resumen y actividad | P14 | Indicadores para trabajar | Pendientes, cambios recientes y cierres sin monto. Durante la prueba, medir tiempos en una planilla de evaluación. | Tablero financiero e informes automáticos al propietario. |
| M09 | Operación externa | P01, P15 | Tareas manuales verificables | Conciliar la planilla inicial. Por portal, guardar enlace, estado comprobado, responsable y próxima acción. Empezar con una lista operativa. | Conectores de escritura, sincronización continua y migrador universal. |

## Preparar una cartera confiable

A01 a A05 cubren el acceso, la carga, la ubicación y los archivos. La confirmación de datos sensibles queda en manos de la agencia.

### A01 · Aislar las inmobiliarias

M01 · HU03, HU04, HU05 · T8

Invitar a un miembro, resolver la agencia y permitir únicamente las acciones autorizadas. El visitante sólo accede a la vista pública.

**Aceptación.** Usar la misma referencia en dos agencias de ensayo. Una cuenta revocada pierde el acceso. Ninguna consulta, descarga o cambio cruza agencias.

### A02 · Validar la cartera inicial

M02 · HU02, HU12, HU14 · T4 · H33, H29

Conciliar las once referencias del proyecto con Romero. Confirmar propietario o fuente, vigencia, permiso de difusión y datos aptos para publicar.

**Aceptación.** Toda referencia queda validada u oculta. Las rutas y los datos de demostración quedan fuera de la publicación real, también ante un error de conexión.

### A03 · Cargar y revisar una oferta

M02 · HU06, HU07, HU08, HU13, HU20 · T1 · H02

Ingresar datos a mano o aprovechar un texto. Separar lo detectado de lo confirmado. Registrar tipo, operación, zona, precio, moneda, unidad, medidas y financiación informada.

**Aceptación.** Un precio ambiguo queda pendiente. Si se marca «a consultar», la ficha lo indica. Dos operadores que editan la misma versión reciben un aviso de conflicto.

### A04 · Ubicar sin revelar el acceso

M03 · HU09, HU10, HU11, HU37, HU38 · T2 · H25

Guardar por separado zona pública, punto privado, entrada confirmada y contorno. Permitir corrección manual si falla la búsqueda geográfica.

**Aceptación.** Al elegir zona aproximada, la web, las descargas y el mensaje omiten el punto privado. Confirmar el contorno no modifica la entrada. Sin acceso confirmado no se ofrece navegación exacta.

### A05 · Preparar material autorizado

M07 · HU34, HU37 · T2, T4 · H05, H25

Seleccionar fotos, ordenar la portada y revisar qué se mostrará. Vincular cada pieza con la oferta publicada que le dio origen.

**Aceptación.** Un archivo privado queda fuera de la ficha y sus descargas públicas. Un cambio de precio invalida el borrador de una pieza con el precio anterior.

## Publicar, responder y cerrar

A06 a A10 forman el recorrido que debe poder completar un vendedor desde el teléfono. Ponerlo a prueba antes de agregar canales.

### A06 · Autorizar la publicación

M02 · HU12, HU13, HU14 · T4 · H05, H33

Mostrar una vista previa y registrar fecha, persona y versión aprobada. La agencia define quién puede aprobar. Un borrador nunca reemplaza al contenido vigente.

**Aceptación.** El visitante ve sólo la versión confirmada. Una edición pendiente no modifica lo compartido. Al retirar la oferta, el enlace viejo deja de ofrecerla.

### A07 · Encontrar desde el mapa o la lista

M04 · HU02, HU15, HU17, HU20, HU31 · T1 · H02

Buscar por zona, tipo, operación, superficie y presupuesto. Aplicar la misma comparación en la web y en los avisos a interesados. Mantener la lista si falla el mapa.

**Aceptación.** Un campo de 50 ha a USD 2.000/ha queda fuera de un tope total de USD 5.000. Con USD 100.000 entra si los demás filtros coinciden.

### A08 · Abrir una ficha de marca

M04 · HU01, HU18, HU19, HU20 · T3, T4 · H05, H06

Compartir una dirección estable por oferta. Mostrar estado, precio y unidad, medidas, fotos, financiación comunicada y ubicación permitida. El comprador consulta con la referencia incluida.

**Aceptación.** La dirección abre desde un teléfono sin cuenta. Una baja no redirige a otra oferta. Si ya hay material impreso con QR, apunta a la misma referencia y respeta el retiro.

### A09 · Preparar la respuesta en WhatsApp

M04 · HU01, HU21, HU22, HU23 · T3, T4 · H05, H06

Armar texto y enlace con la versión vigente. Antes de abrir el canal, volver a consultar disponibilidad. Revisar destinatario y texto. Permitir copiar para otros canales.

**Aceptación.** Reservar desde otro dispositivo mientras se redacta. El sistema frena la oferta anterior antes de salir a WhatsApp. Cancelar en el canal no marca entrega ni aviso realizado.

### A10 · Reservar, cerrar y volver a ofrecer

M05 · HU24, HU25, HU26 · T4, T5 · H01, H07

Guardar reserva, liberación, venta o alquiler con autor y fecha. Mantener el importe de cierre privado y separado del precio público. Reabrir con historial.

**Aceptación.** Dos cambios simultáneos no se pisan. Al cerrar por USD 12.500,00 se conserva ese monto exacto. El nuevo alquiler no borra la venta ni cambia el enlace anterior a una oferta distinta.

## Retomar y controlar el trabajo

A11 a A14 permiten seguir pedidos y tareas del equipo. A15 es una prueba opcional de video. El envío por WhatsApp sigue bajo control humano.

### A11 · Registrar un pedido y su responsable

M06 · HU27, HU28, HU29 · T6

Anotar persona, canal de entrada, operación pedida, tipo, zona, tamaño, presupuesto con base y autorización para volver a contactar. Asignar responsable y próxima acción.

**Aceptación.** Un pedido de alquiler no se interpreta como compra. La baja excluye a la persona de la lista activa y detiene los avisos. Acordar el tratamiento de su historial. El equipo puede identificar qué sigue pendiente y quién debe actuar.

### A12 · Explicar coincidencias y evitar repeticiones

M06 · HU30, HU31, HU32 · T1, T6 · H02, H05

Ofrecer sólo inmuebles elegibles. Mostrar el motivo de la sugerencia, cuándo se avisó y quién lo marcó. Separar las opciones sin precio comparable.

**Aceptación.** Una ficha oculta no se sugiere. La misma versión marcada no vuelve a aparecer. Una rebaja queda para revisión humana según el criterio acordado con Romero.

### A13 · Revisar la jornada

M08 · HU39, HU41 · T5 · H01, H07

Mostrar pedidos pendientes, actividad reciente y cierres sin importe. Distinguir actividad, estado actual y hechos históricos. Cada cifra permite volver a su registro.

**Aceptación.** Al reofrecer un inmueble, la operación anterior permanece en su período. Una venta sin monto sigue identificada como incompleta y jamás se interpreta como venta por cero.

### A14 · Controlar la planilla y los portales

M09 · HU42, HU44 · T4, T8 · H05, H33

Realizar una única conciliación asistida de la planilla. Registrar por portal la referencia externa, el enlace, el encargado y si debe actualizarse o retirarse.

**Aceptación.** Repetir la carga de prueba sin duplicar pedidos. Una baja queda pendiente por canal hasta verificar la URL. Si no hay confirmación, se informa la tarea abierta.

### A15 · Probar un video con datos de la ficha

M07 · HU33, HU34, HU35, HU37, HU38 · T2, T4 · H25

En el piloto, generar un formato vertical con fotos permitidas, precio con unidad y referencia. Previsualizar y descargar para revisión humana. Desactivar el ensayo si compromete la operación.

**Aceptación.** Comparar el tiempo y las correcciones contra la tarea habitual. Cambiar precio o estado exige revisar la pieza antes de exportar. La prueba no mueve el punto de llegada.

## Estado y visibilidad

Política propuesta para el piloto. El manual describe comportamientos actuales que difieren de esta tabla. La agencia debe acordar el tratamiento de reservas, cierres y reaperturas antes de publicarlos.

| Situación | Catálogo | Enlace anterior | Nueva oferta por mensaje |
| --- | --- | --- | --- |
| Borrador u oculta | Fuera del mapa y la lista | Sin datos públicos | Bloquear |
| Publicada y disponible | En mapa o lista autorizada | Ficha y consulta | Permitir tras validar |
| Publicada y reservada | Fuera de disponibles | Reserva sin oferta activa | Pausar |
| Cierre publicado | Fuera de disponibles | Cierre sin importe privado | Bloquear |
| Retirada | Fuera de todos los listados | Mensaje neutro de baja | Bloquear |

**Qué tiene prioridad.** Son dos decisiones distintas, publicar y estar disponible. La ocultación y el retiro prevalecen sobre cualquier estado comercial. El cierre publicado sólo informa que se vendió o alquiló. El mismo control se aplica a sugerencias, impresión nueva, descargas y mensajes. La información interna sigue restringida a la agencia.

**Qué se considera una coincidencia.** Comparar operación, tipo, zona, superficie y precio. Normalizar unidades antes de filtrar. Si falta moneda, superficie necesaria o base del precio, separar el caso para revisión. Sin conversión acordada no se comparan monedas distintas.

**Qué sucede cuando cambia la oferta.** Una edición conserva el enlace de esa oferta. Una venta cerrada permanece en el historial. Crear otra operación genera otra oferta. Una reserva cancelada devuelve la anterior sólo tras confirmación. El equipo define quién puede liberar y cuándo.

**Qué ocurre si falla un servicio.** Sin datos vigentes, impedir la publicación y la preparación de una nueva oferta. Si falla el mapa, mantener la lista disponible cuando sea fiable. Si se desconoce el resultado de guardar o retirar, mostrarlo como pendiente hasta conciliarlo.

## Demostración de los tres casos

**Un campo de 50 hectáreas.** La agencia confirma USD 2.000 por hectárea. La ficha muestra la unidad original y USD 100.000 de total. Un pedido con tope total de USD 5.000 queda fuera. Un pedido de hasta USD 2.000 por hectárea se evalúa como precio unitario. Si también tiene tope total, ambos límites deben cumplirse.

**Una casa consultada el lunes.** El vendedor abre la ficha y prepara el mensaje. El viernes otro operador reserva la casa. Al volver a abrir el enlace se informa la reserva y se bloquea una nueva oferta. El texto ya entregado en WhatsApp queda fuera del control de Coevo.

**Un lote que vuelve al mercado.** El equipo cierra una venta y registra otra oferta posterior con una nueva referencia comercial para el mismo inmueble. El historial queda separado. Si Romero vende un desarrollo, preguntar qué debe suceder cuando dos personas quieran reservar la misma unidad.

**Cómo registrar cada resultado.** Anotar tipo de caso, herramienta, identificador anónimo, tiempo activo del vendedor y del soporte, correcciones, resultado y enlace revisado. Si una alternativa no pudo probarse, distinguirla de una que falló. No incluir contactos reales en la hoja de evaluación.

**Qué preguntar al terminar.** ¿Qué volverías a hacer a mano? ¿Qué dato necesitaste confirmar fuera del sistema? ¿Quién resolvió el cambio de disponibilidad? ¿Qué servicio dejarías de pagar? Registrar un ejemplo y una decisión para cada duda.

## Diferenciación

Hipótesis comerciales que se deben contrastar. La comparación usa la investigación del 24 de diciembre de 2026. Los enlaces conservan los identificadores F del discovery. No se acreditó una ventaja exclusiva ni se hicieron demostraciones privadas.

### La oferta rural responde a dos presupuestos

CAMPOSBA expone total y precio por hectárea. ArgenFields ofrece información técnica sobre la parcela.

[F24 CAMPOSBA](https://camposba.ar/campo/campo-de-17ha-agricola) · [F26 CAMPOSBA](https://camposba.ar/busquedas) · [F29 ArgenFields](https://www.argenfields.com/ficha/6abc3cdfd2aebe26852288a2)

**Propuesta.** Conservar la base del precio en la ficha, el mensaje y los avisos. Hacer coincidir pedidos por total y por hectárea, sin revelar el acceso privado.

**Validación.** T1 y T2. Repetir con un campo fraccionable y acceso distinto del centro.

### La agencia se queda con la conversación

CAMPOSBA recibe consultas bajo su marca. Propimap y AgenciaProp permiten a una inmobiliaria mostrar su cartera con identidad propia.

[F25 CAMPOSBA](https://camposba.ar/sumate) · [F01 Propimap](https://propimap.com/catalogo-inmobiliario) · [F07 AgenciaProp](https://agenciaprop.com/portal-web.php)

**Propuesta.** Combinar bajo la marca de Romero los campos y las viviendas. El comprador llega al vendedor con la referencia y el equipo conserva el próximo paso del pedido.

**Validación.** T3. Medir cuántos datos se reescriben y cuántas consultas quedan sin atender.

### Cada canal tiene una baja verificable

Propimap distingue importación manual y sincronización con Tokko. Mapaprop documenta que cerrar una operación no da de baja el aviso en Argenprop.

[F04 Propimap](https://propimap.com/blog/como-sacarle-el-maximo-a-propimap) · [F05 Propimap](https://propimap.com/integracion-tokko-broker) · [F21 Mapaprop](https://help.mapaprop.com/es/help/propiedades/publicacion/argenprop)

**Propuesta.** Comprobar los canales propios en cada cambio. Para los demás, identificar qué sigue publicado, quién lo resolverá y qué prueba de baja quedó.

**Validación.** T4 y T5. Abrir el enlace anterior y contrastarlo con el portal y los avisos.

### El asesor sabe por qué volver a llamar

Tokko documenta búsquedas con avisos por correo. 2clics ofrece fichas por WhatsApp y una bandeja adicional.

[F14 Tokko Broker](https://dudas.tokkobroker.com/es/articles/432254-como-configuro-los-seguimientos-automaticos-para-busquedas) · [F43 2clics](https://ayuda.2clics.app/es/articles/8324871-como-enviar-una-ficha-de-propiedad-por-whatsapp) · [F44 2clics](https://ayuda.2clics.app/es/articles/18970278-como-descargar-y-usar-la-app-de-2clics-en-tu-celular)

**Propuesta.** Mostrar qué criterio coincide y qué cambió desde el último contacto. La persona decide si corresponde avisar. No contar un clic como una conversación.

**Validación.** T6. Ensayar una rebaja, un retiro y la repetición de la misma versión.

### La prueba incluye el trabajo de Coevo

Propio genera contenido y Altum ofrece producción visual. Loteando e InmoMind administran etapas de la venta por unidad.

[F22 Propio](https://propio.com.ar/) · [F36 Altum Studio](https://altumstudio.ar/loteos) · [F34 Loteando](https://loteando.com.ar/precios) · [F35 InmoMind](https://www.inmomind.com.ar/software-para-desarrolladoras-inmobiliarias)

**Propuesta.** Probar el ahorro de una plantilla y de la carga asistida. Separar el precio del software de las horas de operación. Evitar comprometer un servicio imposible de sostener.

**Validación.** T7 y T8. Contrastar la gestión requerida y el esfuerzo inicial de migración.

## Arquitectura funcional propuesta

```mermaid
flowchart LR
    N0["Navegador"]
    N1["Proxy NGINX"]
    N2["Web Next.js"]
    N0 --> N1 --> N2
    N3["Clerk"]
    N4["Sesión verificable"]
    N0 --> N3 --> N4
    N5["API modular"]
    N6["PostgreSQL y PostGIS"]
    N1 --> N5 --> N6
    N7["Archivos privados"]
    N8["Fotos autorizadas"]
    N5 --> N7 --> N8
```

**Una identidad, permisos por agencia.** Clerk identifica al usuario. La API resuelve la agencia y valida su membresía y permiso para cada acción. Con Romero conviene acordar tres perfiles. Un responsable autoriza, un operador prepara y registra, y el soporte de Coevo trabaja sólo en las agencias asignadas.

**Un backend modular.** Separar Next.js de una API versionada. Concentrar el precio, la disponibilidad y la visibilidad en reglas compartidas. NGINX dirige la web y la API. Cada servicio propio tiene su imagen Docker. Nueve módulos funcionales pueden convivir en una API.

**Datos, archivos y precisión.** PostgreSQL conserva referencias, versiones y cierres. PostGIS separa geometría y ubicación pública. Los dibujos en píxeles sobre una fotografía necesitan georreferenciación antes de usarse como parcelas. Mantener los originales privados y entregar sólo el material autorizado.

**Continuidad que hay que demostrar.** Usar Compose para ensayo local. Para producción, probar réplicas en hosts distintos, un único escritor de datos y restauración aislada de base y archivos. Una operación con resultado incierto se verifica antes de repetirla. No prometer tiempos de recuperación sin medirlos.

## Secuencia de entrega

**Paso 1. Acordar la referencia.** Reunir tres ejemplos anonimizados y registrar cómo se resolvieron con planilla y WhatsApp. Definir quién puede publicar, reservar y retirar. Identificar los portales que Romero realmente usa y qué agencia conserva el contacto. El resultado debe ser una lista de casos y datos autorizados.

**Paso 2. Cerrar los ocho críticos.** H33 y H29 cubren vigencia y demostraciones. H01 y H02 cubren importes y precio rural. H05, H06 y H07 cubren retiro, cierre y reapertura. H25 protege el destino al editar un video. Corregir y repetir las pruebas antes de usar datos reales. Aislar una función pendiente si se puede demostrar que quedó inaccesible.

**Paso 3. Entregar el recorrido completo.** Preparar A01 a A10 en un entorno de prueba. Una misma ficha debe pasar de borrador al mapa, al mensaje y al retiro. Probar desde dos teléfonos y dos agencias de ensayo. Asegurar que la segunda no pueda ver ni modificar datos de la primera.

**Paso 4. Operar el piloto.** Añadir A11 a A14 con seguimiento sencillo, resumen y conciliación asistida. Incorporar A15 como ensayo optativo bajo revisión. Registrar cuándo intervino Coevo y durante cuánto tiempo. Confirmar recuperación de datos antes de depender del sistema.

**Paso 5. Elegir la siguiente inversión.** Medir durante diez días hábiles como propuesta inicial. Si faltan casos, ampliar la muestra. Comprobar una decisión de pago y repetir en otras dos agencias antes de comprometer infraestructura adicional. El plazo de evaluación no estima el tiempo de desarrollo.

## Validar la propuesta con Romero

Metas de ensayo propuestas, aún sin resultados. La validación busca detectar errores importantes y orientar una decisión comercial. Una muestra pequeña del piloto no representa el mercado argentino.

**Método de comparación.** Propuesta inicial de 12 casos anonimizados, cuatro por tipo de propiedad. Repetir el mismo pedido en el teléfono con la planilla actual, Coevo y Propimap o AgenciaProp cuando se acceda a una demostración autorizada. Alternar el orden. Si no se prueba un proveedor, dejar el resultado pendiente.

**Rapidez con calidad.** Medir desde la lectura de la consulta hasta una respuesta correcta lista para enviar. Registrar también fallos y repeticiones. En casos resueltos por ambos métodos, comparar medianas. Propongo reducir un 30 % la mediana frente al método actual sin aumentar los fallos. Si el tiempo de referencia es cero, comparar segundos absolutos.

**Confianza de la agencia.** Revisar todos los precios contra los datos confirmados. Reabrir enlaces retirados y verificar la precisión pública. Cualquier precio incorrecto, exposición privada, oferta retirada ofrecida como vigente o acceso cruzado entre agencias detiene la salida hasta corregirlo.

**Trabajo que queda pendiente.** Contar solicitudes sin responsable o sin próxima acción al final de la jornada. Para comparar días, dividir por los pedidos abiertos. Registrar también la demora de cada baja externa por separado. Sin casos, indicar que falta evidencia.

**Valor y costo de la asistencia.** Sumar los minutos activos de Romero y de Coevo por alta, cambio y consulta. Presentar por separado la propuesta de alta, abono y soporte. Preguntar qué sustituye y documentar aceptación, rechazo o condición. Un comentario favorable no demuestra disposición a pagar.

**Cómo decidir.** Avanzar si se cumplen los controles, el método ahorra tiempo total y existe compromiso de pago. Si sólo mejora la presentación, comparar el costo de configurar una herramienta existente. Si el ahorro depende de horas no cobradas de Coevo, revisar la oferta antes de escalar.

## Qué habilita la siguiente inversión

**Video y redes.** Mantener la prueba con una sola plantilla. Ampliar si baja el tiempo por pieza aprobada sin generar correcciones comerciales. No ofrecer publicación automática sin control de versión, derechos de las imágenes y revisión de la agencia.

**WhatsApp, formularios y CRM.** Partir con envío humano. Considerar bandeja compartida cuando queden consultas sin dueño o haya varios vendedores atendiendo el mismo número. Activar captación web sólo al definir autorización de contacto, baja y responsable de respuesta.

**Portales e importación.** Repetir primero la conciliación manual. Construir el primer conector cuando exista un canal contratado con volumen suficiente y se pueda verificar su costo, acceso y baja. Si otra agencia ya tiene CRM, acordar qué sistema manda sobre cada dato.

**Loteos y análisis territorial.** El MVP permite ofrecer lotes simples. Si Romero administra un desarrollo real, exigir control concurrente de reservas, historial y vencimiento por unidad. Validar cuotas, documentos y cobranzas por separado. Evaluar informes agronómicos externos antes de construirlos.

**Suscripciones e informes.** Validar el cobro mediante un acuerdo comercial asistido. Automatizar facturación y límites por plan cuando haya renovaciones y excepciones conocidas. Diferir reportes para propietarios hasta contar con eventos fiables y una definición acordada de consulta.

## Trazabilidad de las 44 historias

31 historias se incluyen en el MVP, cuatro se acotan, tres se resuelven con asistencia, dos se ensayan y cuatro quedan para después. La decisión corresponde a la historia. Un requisito puede cubrir sólo parte de su alcance.

| Historia | Proceso | Módulo | Decisión | Requisitos | Reglas de origen | Evidencia previa | Historia del manual | Alcance propuesto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HU01 | P01 | M04 | MVP | A08, A09 | RN01 | Relato | Como integrante de Romero quiero reutilizar la ficha para responder sin volver a reunir fotos y datos. | Aplicar el resultado propuesto del requisito. |
| HU02 | P01 | M04 | MVP | A02, A07 | RN01, RN03 | Relato | Como integrante de la inmobiliaria quiero ubicar y clasificar mi inventario para poder mostrarlo en conjunto. | Aplicar el resultado propuesto del requisito. |
| HU03 | P02 | M01 | MVP | A01 | RN04, RN05 | Código | Como miembro invitado quiero abrir el panel de mi agencia para operar su inventario. | Aplicar el resultado propuesto del requisito. |
| HU04 | P02 | M01 | MVP | A01 | RN05 | Prueba | Como integrante de una agencia quiero que cada equipo trabaje con su propia cartera. | Aplicar el resultado propuesto del requisito. |
| HU05 | P02 | M01 | Asistida | A01 | RN06 | Manual | Como operador de Coevo quiero incorporar una inmobiliaria para preparar su sitio. | Configurar la agencia piloto y comprobar el acceso. |
| HU06 | P03 | M02 | MVP | A03 | RN07, RN08 | Código | Como operador quiero pegar el aviso existente para aprovechar su información. | Aplicar el resultado propuesto del requisito. |
| HU07 | P03 | M02 | MVP | A03 | RN08, RN09 | Código | Como operador quiero iniciar la carga aunque todavía no tenga una descripción preparada. | Aplicar el resultado propuesto del requisito. |
| HU08 | P03 | M02 | MVP | A03 | RN07 | Brecha | Como operador quiero distinguir lo confirmado de lo supuesto para evitar publicar datos falsos. | Aplicar el resultado propuesto del requisito. |
| HU09 | P04 | M03 | MVP | A04 | RN10, RN11 | Código | Como operador quiero indicar un paraje para mostrar la zona sin entregar el punto privado. | Aplicar el resultado propuesto del requisito. |
| HU10 | P04 | M03 | MVP | A04 | RN12 | Prueba | Como visitante quiero reconocer si puedo usar la ubicación para llegar. | Aplicar el resultado propuesto del requisito. |
| HU11 | P04 | M03 | MVP | A04 | RN11 | Manual | Como operador quiero continuar la localización si falla la fuente externa. | Aplicar el resultado propuesto del requisito. |
| HU12 | P05 | M02 | MVP | A02, A06 | RN15 | Prueba | Como operador quiero retirar una ficha para que deje de verse en el catálogo. | Aplicar el resultado propuesto del requisito. |
| HU13 | P05 | M02 | MVP | A03, A06 | RN13 | Prueba | Como operador quiero detectar una edición simultánea de la misma ficha. | Aplicar el resultado propuesto del requisito. |
| HU14 | P05 | M02 | MVP | A02, A06 | RN15 | Brecha | Como agencia quiero identificar quién autorizó publicar el inmueble. | Aplicar el resultado propuesto del requisito. |
| HU15 | P06 | M04 | MVP | A07 | RN17 | Código | Como comprador quiero encontrar propiedades de un grupo en el mapa. | Aplicar el resultado propuesto del requisito. |
| HU16 | P06 | M04 | Después | — | RN18 | Código | Como visitante quiero consultar alternativas desde el detalle. | Posponer las sugerencias de inmuebles similares. Si quedan habilitadas deben respetar la vigencia. |
| HU17 | P06 | M04 | MVP | A07 | RN17 | Brecha | Como comprador quiero saber qué significa superar una superficie. | Aplicar el resultado propuesto del requisito. |
| HU18 | P07 | M04 | MVP | A08 | RN20 | Código | Como visitante quiero iniciar una consulta sin tener que describir el inmueble. | Aplicar el resultado propuesto del requisito. |
| HU19 | P07 | M04 | Parcial | A08 | RN21 | Código | Como comprador quiero llevar una copia de la propiedad. | Preservar QR e impresión segura donde existan. No crear un nuevo generador de PDF. |
| HU20 | P07 | M04 | MVP | A03, A07, A08 | RN19 | Código | Como interesado quiero saber cuándo debo preguntar el valor. | Aplicar el resultado propuesto del requisito. |
| HU21 | P08 | M04 | MVP | A09 | RN22 | Código | Como vendedor quiero responder con los datos y el enlace ya reunidos. | Aplicar el resultado propuesto del requisito. |
| HU22 | P08 | M04 | MVP | A09 | RN22, RN23 | Brecha | Como vendedor quiero evitar mandar como oferta una propiedad ya cerrada. | Aplicar el resultado propuesto del requisito. |
| HU23 | P08 | M04 | MVP | A09 | RN24 | Código | Como operador quiero revisar el destinatario antes del envío. | Aplicar el resultado propuesto del requisito. |
| HU24 | P09 | M05 | MVP | A10 | RN25 | Prueba | Como vendedor quiero registrar una reserva para informar al equipo. | Aplicar el resultado propuesto del requisito. |
| HU25 | P09 | M05 | MVP | A10 | RN26, RN27 | Brecha | Como integrante de la agencia quiero registrar correctamente la venta para consultar el total. | Aplicar el resultado propuesto del requisito. |
| HU26 | P09 | M05 | MVP | A10 | RN26 | Prueba | Como operador quiero conocer el efecto de volver a ofrecer una propiedad. | Aplicar el resultado propuesto del requisito. |
| HU27 | P10 | M06 | MVP | A11 | RN28 | Código | Como operador quiero anotar una llamada para encontrar opciones más tarde. | Aplicar el resultado propuesto del requisito. |
| HU28 | P10 | M06 | MVP | A11 | RN29 | Brecha | Como operador quiero registrar qué tipo de operación pide el interesado. | Aplicar el resultado propuesto del requisito. |
| HU29 | P10 | M06 | MVP | A11 | RN30 | Prueba | Como miembro del equipo quiero retirar un interesado que pide dejar de figurar. | Aplicar el resultado propuesto del requisito. |
| HU30 | P11 | M06 | MVP | A12 | RN31, RN33 | Código | Como asesor quiero ver los avisos pendientes para organizar mi trabajo. | Aplicar el resultado propuesto del requisito. |
| HU31 | P11 | M06 | MVP | A07, A12 | RN32 | Brecha | Como asesor quiero interpretar bien el presupuesto al ofrecer campos. | Aplicar el resultado propuesto del requisito. |
| HU32 | P11 | M06 | MVP | A12 | RN33 | Código | Como vendedor quiero marcar a quién ya avisé para quitar un pendiente. | Aplicar el resultado propuesto del requisito. |
| HU33 | P12 | M07 | Prueba | A15 | RN34, RN35 | Código | Como operador quiero reutilizar la propiedad para armar un post. | Probar una pieza reutilizable antes de añadir formatos. |
| HU34 | P12 | M07 | Parcial | A05, A15 | RN34 | Brecha | Como responsable de la agencia quiero evitar anuncios comerciales incorrectos. | Controlar la exactitud de fotos y anuncios. Sin campañas automáticas. |
| HU35 | P12 | M07 | Prueba | A15 | RN35, RN36 | Brecha | Como editor quiero saber si mis cambios quedaron guardados. | Distinguir guardado y exportación únicamente en el ensayo. |
| HU36 | P13 | M03 | Después | — | RN37 | Código | Como visitante quiero ver cuántos lotes figuran disponibles. | No prometer inventario de unidades sin confirmar quién administra el desarrollo. |
| HU37 | P13 | M03 | Parcial | A04, A05, A15 | RN38 | Brecha | Como operador quiero preparar material sin modificar por accidente las indicaciones de llegada. | Corregir H25 o aislar la función. La generación aérea completa queda fuera. |
| HU38 | P13 | M03 | Parcial | A04, A15 | RN39 | Decisión | Como integrante de la agencia quiero confirmar el terreno antes de difundirlo. | Confirmar la ubicación antes de mostrarla. El contorno automático queda fuera. |
| HU39 | P14 | M08 | MVP | A13 | RN40 | Código | Como integrante de la inmobiliaria quiero saber qué ventas carecen de importe. | Aplicar el resultado propuesto del requisito. |
| HU40 | P14 | M08 | Después | — | RN41 | Brecha | Como responsable quiero interpretar la demanda por tipo. | Comparar oferta y demanda sólo al acordar criterios y períodos. |
| HU41 | P14 | M08 | MVP | A13 | RN42 | Código | Como integrante del equipo quiero revisar lo último que se cambió. | Aplicar el resultado propuesto del requisito. |
| HU42 | P15 | M09 | Asistida | A14 | RN43 | Manual | Como operador de Coevo quiero mantener alineados los avisos de portales con las fichas de la inmobiliaria. | Comprobar manualmente acciones por portal. |
| HU43 | P15 | M09 | Después | — | RN44 | Propuesta | Como visitante quiero dejar mis preferencias para que me contacten si aparece algo adecuado. | Posponer el registro web Avisame hasta validar permisos y atención. |
| HU44 | P15 | M09 | Asistida | A14 | RN45 | Propuesta | Como inmobiliaria quiero conservar las búsquedas de mi planilla al cambiar de herramienta. | Conciliar la planilla en una carga controlada. |

## Preguntas de validación por proceso

Las preguntas proceden del relevamiento funcional. El objetivo es registrar una respuesta y un caso verificable antes de consolidar cada regla.

| Proceso | Tema | Pregunta a la agencia |
| --- | --- | --- |
| P01 | El trabajo comercial de Romero | ¿Cómo pasaron del primer mensaje a la última oferta real? Pedir un caso rural y uno urbano anonimizados. Identificar qué datos se vuelven a escribir y en qué paso se pierde tiempo. |
| P02 | Agencia, invitación y entrada al panel | ¿Qué puede hacer cada persona de la inmobiliaria y cada miembro de Coevo? Pedir una matriz nominal de lectura, carga, publicación, cierre y baja, sin solicitar credenciales. |
| P03 | Alta a partir de texto o carga manual | ¿Qué campos necesita validar la agencia para un campo, un lote, una casa, un departamento y un local? Pedir textos reales anonimizados y marcar los datos que nunca se deben deducir. |
| P04 | Ubicación, contorno y precisión pública | ¿Quién confirma el acceso real, la superficie y el nivel de exposición por canal? Pedir un campo con acceso distinto del centro del predio y un loteo con varias parcelas. |
| P05 | Guardar, publicar y retirar una ficha | ¿Quién autoriza primera publicación, cambio de precio y retiro? Presentar el caso de un operador que carga y otro que aprueba. Pedir evidencia del último retiro y de qué pasó con las fotos. |
| P06 | Encontrar inmuebles en el catálogo | ¿Se deben listar reservas y cierres como antecedentes? Comparar resultados esperados para «hasta USD 5.000», «más de 30 ha» y un lote sin precio, distinguiendo buscador y asesor. |
| P07 | Leer, consultar e imprimir la ficha | ¿Qué debe poder hacer un visitante sobre una reserva o una venta histórica? Pedir un ejemplo de consulta y de ficha impresa. Acordar qué representa «con consultas» y para qué entidad. |
| P08 | Responder enviando una ficha | ¿Qué reglas aplican para mandar una disponible, reservada, vendida, alquilada u oculta? Pedir textos de ejemplo y discutir la diferencia entre oferta y antecedente. |
| P09 | Reservar, cerrar y volver a ofrecer | ¿Cómo se prueba una reserva, se cancela o se reabre una venta? Pedir ejemplos con fechas e importes y decidir qué se mantiene cuando la misma propiedad vuelve al mercado. |
| P10 | Registrar y eliminar interesados | ¿Una persona puede tener varias búsquedas, zonas o monedas? Pedir encabezados anonimizados de la planilla, ejemplos de cambios, tratamiento de duplicados y cómo registran la autorización de contacto. |
| P11 | Cruzar oferta y demanda y marcar avisos | ¿Una rebaja, un reingreso o una modificación de búsqueda justifican avisar otra vez? Pedir al equipo que clasifique pares reales como avisar, consultar primero o descartar. |
| P12 | Preparar publicaciones y videos | ¿Debe una rebaja o venta comprobarse con un evento previo? Solicitar una pieza real, la versión de la ficha de la que salió y cómo se dio el visto bueno. |
| P13 | Loteos y pieza «Desde arriba» | ¿Se vende el conjunto o cada lote? Pedir plano, correspondencia entre número y parcela, medida ofrecida, disponibilidad y acceso. Identificar quién habilita imagen y contorno por canal. |
| P14 | Interpretar el resumen de actividad | ¿Una reapertura revierte una venta histórica o inicia otra oferta? Pedir un informe mensual real y definir, con ejemplos, el período, el numerador y los filtros de cada indicador. |
| P15 | Portales y seguimiento fuera del sistema | ¿En qué portales se carga, quién reconcilia cambios y quién confirma la baja externa? Pedir el último anuncio actualizado y decidir si se requiere registrar cada resultado o mantenerlo fuera del producto. |
