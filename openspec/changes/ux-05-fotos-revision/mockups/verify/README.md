# Evidencia de Fotos y Revisión

> Registro de pruebas con datos ficticios. Las capturas de ejecución se conservan en el laboratorio. Las [maquetas](../README.md) muestran el diseño aprobado.

31/12/2026 · Sistema 7 · Revisión visual 1 aprobada · Chrome de escritorio y emulación táctil en Windows

[Reproducción anterior](antes.md) · [Maqueta aprobada](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/index.html) · [Guía de ensayo de fotos](../../../../../knowledge-base/entrega/UX-05/README.md)

## Comparación de pantallas

Se inspeccionaron los cinco estados en ambas vistas. Los cinco estados corresponden a la última sesión de escritorio desde cero con una foto y dos tamaños de ventana. El destino corresponde al recorrido integrado con dos fotos de tres, también ensayado con emulación táctil. La maqueta muestra el fragmento afectado. Los textos de estado y las acciones se conservan.

| Estado y acción comprobada | 390 × 844 | 1440 × 900 | Comparación con el diseño |
| --- | --- | --- | --- |
| Comprobando recepción tras la pérdida del 201 | Sí | Sí | Aviso ámbar y mensaje de verificación. El selector queda inactivo durante el pedido. |
| Recepción sin confirmar después de otro corte | Sí | Sí | Reintentar y Descartar en la fila del archivo. |
| Foto recibida tras recuperar la respuesta | Sí | Sí | Confirmación verde. La foto sigue fuera de la ficha hasta su autorización y selección. |
| Abriendo Revisión con el orden confirmado | Sí | Sí | Estado de avance y botón inactivo mientras navega. |
| Revisión está tardando tras siete segundos | Sí | Sí | Un enlace para abrir la revisión mediante lectura. Se retira la acción anterior. |
| Destino después de recuperar la navegación | Sí | Sí | Dos fotos elegidas, portada e importe conservados. Permiso de difusión pendiente. |

**Diferencias menores en ambos tamaños.** En las cinco pantallas la propuesta abreviada presenta solo la tarjeta, con índice de demostración y cabecera simple. El panel conserva el marco de agencia, los controles nativos y la vista previa. La longitud depende del número de archivos. Al reabrir, una foto puede llevar el identificador abreviado de la galería porque el nombre local solo existe en la pestaña que la subió. En la apertura el botón deshabilitado usa el estilo atenuado del panel. Para comparar, abrir la [propuesta](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/index.html) en el estado indicado y repetir el caso con el guion siguiente. Sin desborde horizontal, diferencias bloqueantes ni mayores en lo inspeccionado.

**Sin verificar en esta etapa** quedan Android e iOS físicos, lectores de pantalla y servicios externos de producción. Las capturas de página completa pueden mostrar la barra fija en la posición a la que se desplazó el navegador.

## Repetición y resultado

1. Crear CA-014 sin precio, reanudar desde Continuar, completar Los Aromos en Las Acacias y guardar. Reapertura y Ubicación.
2. Con potrero.jpg, interrumpir la respuesta tras recibir el 201 y luego interrumpir la primera consulta. Reintentar cuando vuelve la conexión. Se observaron un POST y dos GET con la misma clave y el mismo identificador. Desaparece Reintentar y se ve una sola foto. Se repitió en dos ofertas independientes. Se ensayó el corte en un móvil emulado y el reintento en escritorio.
3. En el lote mixto, cortar la respuesta de casa.jpg, sumar parcela.webp y sustituir solo la rechazada por parcela.png. Forzar un 503 antes de enviar el PNG. Se recuperó la casa con una consulta. El PNG se retransmitió después de verificar ausencia y elegir Reintentar. Quedaron tres fotos. Autorizar las primeras dos con constancias independientes y elegir potrero de portada.
4. Interrumpir la escritura antes de llegar al servidor. El editor retiene la selección. Repetir con doble clic y demorar la lectura de Revisión. Se observó una escritura efectiva y, al usar el enlace, una navegación GET de documento. Sin cambios previos, cero escrituras. En una transición normal también se llegó al destino.
5. En la primera prueba el protector de cambios pendientes interceptó el enlace de recuperación. Al separar el guardado de la navegación, el enlace abrió la revisión con la solicitud inicial demorada. Se repitió en ambos tamaños.
6. Pedir permiso, esperar, abrir la bandeja, registrar permiso, comprobar el envío habilitado, enviar y comprobar la decisión del encargado y la devolución. El ensayo técnico incluyó la devolución para verificar el circuito. El guion con personas se detiene antes.

En el primer arranque desde una copia sin compilar, el selector de archivos estaba habilitado antes de que se pudiera procesar la elección. El selector se habilita ahora al activar el panel. La prueba de HTML inicial cubre la condición. Otra ejecución evidenció una recarga en la misma ruta. El lanzador prepara la ruta de subida, bloquea la recarga automática de desarrollo y la prueba usa Seguir sin mapa para llegar a Fotos. El ensayo completo posterior superó ambos cortes, guardado fallido y apertura lenta. Se observó un aviso de cancelación al cerrar Playwright por la petición demorada intencionalmente. Se liberó el interceptor al navegar y se comprobó el cierre por separado.

Las pérdidas de red deliberadas y el 503 simulado se registraron por separado. En la transición ordinaria, permiso, envío y devolución no aparecieron errores en los controles de consola, página o red. No se midieron tiempos de usuarios. El [ensayo de escritorio documentado](../../../../../knowledge-base/entrega/UX-05/README.md) usa una sola foto para reproducir los cortes y la navegación.

## Borradores y estados de las fotos · Revisión 2

[Maqueta aprobada](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/borradores-fotos.html) sobre el sistema de diseño 7. Comprobación del 31/12/2026 en Chrome a 1440 × 900 y 390 × 844. La maqueta agrupa muestras de dos pantallas. El laboratorio presenta cada ejemplo en su pantalla real, con la navegación, la barra lateral y los controles propios del panel.

| Pantalla y situación | Qué se comprobó | Evidencia |
|---|---|---|
| Propiedades, dos campos sin nombre | CA-014 y CAMPO-1 aparecen primero en el título. Cada código figura una vez en su fila. La hora del último guardado ocupa otra línea. | Comprobado · Comprobado |
| Fotos recibidas y ninguna elegida | «Esperando permiso», explicación, acción «Revisar sin fotos» y ausencia del botón de agregar antes de autorizar. | Comprobado · Comprobado |
| Una foto elegida, otra autorizada y otra en espera | Se identifica qué foto falta guardar y cuál ya se puede agregar. | Comprobado · Comprobado |
| Reapertura tras guardar | El potrero es portada. Las dos elegidas indican «Guardada en la ficha». La tercera sigue sin agregar. | Comprobado · Comprobado |

**Diferencia menor corregida en Propiedades, ambos tamaños.** Al guardar un borrador sin paraje y salir, la hora quedaba a continuación del título. Se separó la hora en su propia línea. El [ensayo de escritorio documentado](../../../../../knowledge-base/entrega/UX-05/README.md) compara la posición de los dos textos. Las capturas de Propiedades corresponden a esa segunda pasada.

**Alcance.** En B04 se pasó por la galería con dos fotos autorizadas y una pendiente. La portada se cambió de casa a potrero. La lámina ilustra estos mismos estados con una cantidad y un orden de ejemplo. Sin diferencias pendientes en los textos y controles aprobados, sin desborde horizontal ni errores de red, consola o página en el flujo ordinario. Las interrupciones provocadas se verificaron aparte. La lectura visual se limitó a la lista y a la galería del vendedor. No se compararon otras pantallas con la lámina, ni se probaron teléfonos físicos.

## T23 · Revisión 3 en celulares

Sistema de diseño 7. Comparación de los [extractos aprobados](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/movil.html) con el panel real. Se comprobó el control pertinente en cada estado. Las vistas móviles son de 390 × 844 px. La columna de escritorio se tomó a 1440 × 900 px con página completa para detectar regresiones. Las capturas corresponden a fichas ficticias.

| Pantalla y reproducción | Observación | Móvil | Escritorio |
|---|---|---|---|
| Propiedades, filtrar Borradores y buscar ca-014 | Etiqueta visible, filtro segundo y cuenta 1 de 2. El escritorio mantiene el orden original. | Comprobado | Comprobado |
| Ubicación, continuar CA-014 | El botón de salida y el enlace Editar alcanzan 44 px de alto en celular. | Comprobado | Comprobado |
| Fotos, elegir potrero como portada | Barra con cantidad y estado antes de guardar. Escritorio con las mismas fotos ya guardadas. | Comprobado | Comprobado |
| Revisión, solicitar permiso | Se ve el botón durante la edición. Con el permiso aparece Enviar a revisión. | Comprobado | Comprobado |
| Resultado, enviar una vez y esperar cinco segundos | En móvil el título recibe el foco debajo de la cabecera. El escritorio conserva su posición. | Comprobado | Comprobado |

**Control adicional.** Marcar una zona desde Datos, comprobar las dos coordenadas y volver a Solo el paraje. Android simulado y iPhone simulado. El mapa usa un fondo de prueba.

**Diferencias.** La lámina reúne extractos de estados sucesivos. La aplicación conserva el encabezado de agencia, los pasos, las miniaturas y las acciones de cada foto. En el teléfono de menor altura se necesita desplazar para leer toda la ayuda del permiso. La acción sigue visible. En horizontal de poca altura se muestra el botón y se mantiene el estado por imagen sin repetir la cantidad en la barra. Sin diferencias bloqueantes en las vistas aprobadas. No se compararon controles nativos de cámara, teclado, lector ni otras áreas del panel.

**Control del arranque.** Se demoró el JavaScript del panel en cada navegador hasta comprobar que el buscador, el selector de tipo y las pestañas no recibían acciones prematuras. Se reanudó la descarga y se activó Borradores con un solo toque al quedar disponible. Se escribió «ca-014», se comprobó «1 de 2 borradores», se borró el texto y se continuó CA-014. Se verificó a 320 × 568 en Chrome y WebKit, a 412 × 839 en Pixel y a 390 × 664 en iPhone. A 320 px hay que desplazar la lista para llegar a Continuar. Sin desplazamiento lateral del documento.
