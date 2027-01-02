# Verificación de Ubicación y Fotos

> Registro de pruebas con datos ficticios. Las capturas de ejecución se conservan en el laboratorio. Las [maquetas](../README.md) muestran el diseño aprobado.

31/12/2026 · UX-02 · Sistema visual 7 · [Maquetas aprobadas, revisión 1](https://cortezalberto.github.io/inmorural-maquetas/carga/ubicacion/index.html)

## Comparación

Se inspeccionaron las cuatro vistas en Chrome a 390 × 844 y 1440 × 900. Las capturas muestran toda la página desplazable. Se usaron los componentes del panel dentro de su marco, con enrutamiento y respuestas simulados para el navegador, el motor MapLibre con un fondo local ilustrativo y datos de prueba. En los ocho casos se comprobó que el contenido no desbordaba el ancho de la pantalla.

| Pantalla y reproducción | Maqueta | Resultado observado a ambos tamaños | Prioridad |
|---|---|---|---|
| Ubicación móvil y escritorio. Abrir un campo y elegir Zona aproximada. | Zona esquemática, resumen público y datos privados plegados. | Se usa la marca B con zoom, coordenadas y precisión. Se explica la separación mínima de 1 km. El control de datos privados inicia el segundo mapa al abrirse. | Menor |
| Lote móvil y escritorio. Abrir como encargado con 1.200 m² y sin dibujo. | Casilla al comienzo para confirmar la fracción. | Incluye la medida ofrecida, el estado de la confirmación y la medida del dibujo. Es posible confirmar sin trazar. | Menor |
| Fotos móvil y escritorio. Abrir como vendedor con una elegida y una lista. | Portada, archivos con nombres de ejemplo, botón de permiso simulado. | La interfaz conserva los nombres en la sesión de subida. Al volver usa un identificador corto porque la API no entrega los nombres. «Cómo pedir permiso» aclara a quién recurrir. No envía mensajes. | Menor |
| Reintento móvil y escritorio. Con dos elegidas, cargar un WebP. | Error en Sin agregar, junto a las fotos. | El error queda al lado del selector, con reemplazo y descarte. Ante un corte permite repetir solo esa subida. Las dos fotos conservan sus posiciones. | Menor |

En las cuatro pantallas se conserva la navegación de la inmobiliaria real. El selector de perfil y los controles para generar ejemplos existen solo en los ensayos. Los datos comerciales y el permiso de difusión se muestran por separado. El aviso de guardado se activa después de una confirmación. No se observaron diferencias bloqueantes ni mayores en las vistas comprobadas.

## Pruebas de interacción

- Se verificaron la selección de un punto con el mapa, la apertura y salida de pantalla completa del mapa privado, los campos manuales y el paso sin mapa. Al quitar la zona pública se conservó el punto privado en el pedido. Se bloqueó el guardado con coordenadas vacías en modo zona y con una distancia insuficiente.
- Se confirmó una fracción sin contorno como encargado y se verificó el aviso al vendedor. Se comprobó que una constancia cancelada no pasa a otra foto ni a una revocación.
- Se agregó una foto, se cambió la portada, se quitó otra y se comprobó el orden enviado. También se continuó sin fotos. Entre un JPG válido, un WebP y un PNG de más de 10 MiB, solo el JPG generó un envío. Una interrupción inyectada permitió reintentar con la misma clave sin repetir el JPG.
- Sin errores de consola ni de red al capturar. En la prueba de interrupción, Chrome registró el HTTP 503 provocado de forma deliberada. Las dos vistas de la galería local abrieron las ocho imágenes.
- En el simulador autónomo se recorrieron el ejemplo con dos fotos y el alta nueva sin mapa ni fotos hasta la pantalla final de prueba. Al recargar se descartan los cambios. Las acciones y los roles son simulados.

## Límites y control pendiente

Los ensayos de API y base de datos se ejecutaron por separado. Falta el recorrido integrado con usuarios autenticados, almacenamiento real, procesamiento asíncrono y cartografía remota. En ese ambiente, guardar un lote como encargado, reabrirlo como vendedor y comprobar las marcas privadas, la fracción y la vista pública. Subir fotos de prueba, esperar el procesamiento, autorizar, cambiar la portada, recargar la cartera y revocar. Revisar también el contorno, el modo satelital y los conflictos con dos sesiones. Revisión y publicación no se rediseñaron en esta etapa.

## Créditos de las imágenes de ensayo

- [Caballos en un campo de Tandil](https://commons.wikimedia.org/wiki/File:Caballos_en_un_campo_de_Tandil_._-_panoramio.jpg) de Horacio_Fernandez, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
- [Casa de campo en Tandil](https://commons.wikimedia.org/wiki/File:CasadeCampo-AvdonBoscoyRuta74-Tandil-1.jpg) de ezarate, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Se usaron las copias de la maqueta con encuadre adaptable.
