# B04 · Recepción de fotos y paso a Revisión

[Índice de UX-01](../UX-01.md) · [Estados de las fotos](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/index.html) · [Resultados técnicos](../../../openspec/changes/ux-05-fotos-revision/mockups/verify/README.md)

**Sesión técnica con datos sintéticos del 31 de diciembre de 2026.** B04 reproduce el caso de escritorio. La repetición en perfiles móviles se documenta por separado. El ejercicio no se contabiliza como participación humana.

## Repetición de escritorio

| Acción del equipo técnico | Qué verificar |
|---|---|
| Cortar la respuesta después de que el servidor reciba una imagen | La consulta de recepción permite confirmar el archivo sin crear otra copia. Si sigue la duda, se puede volver a comprobar. |
| Probar una selección mixta con un archivo rechazado | Conservar las imágenes válidas y reemplazar únicamente la rechazada. |
| Actualizar autorizaciones, recargar la página y reabrir la ficha | Conservar la asociación entre nombre, miniatura y archivo. En el recorrido documentado coincidieron las 27 etiquetas contrastadas. |
| Demorar la apertura de Revisión | Mostrar el progreso y ofrecer una salida al demorar la respuesta. Evitar envíos repetidos. |
| Otorgar el permiso de difusión después de abrir la ficha | Actualizar el estado de la versión correspondiente y permitir el envío al encargado. Detener el ensayo antes de publicar. |

La [reproducción inicial](../../../openspec/changes/ux-05-fotos-revision/mockups/verify/antes.md) explica las fallas de partida. El entorno de prueba, las capturas de ejecución y las respuestas de la API se conservan por separado.

## T23 · Mejoras en celulares · Revisión 3

Se repitió el recorrido en perfiles simulados de Android y iPhone. Se comprobó la apertura del borrador, el filtro y su limpieza, la selección de fotos y el envío. Tras el ajuste del arranque se repitió el tramo de Propiedades al editor. Se registraron 312 pruebas web en 27 archivos, además de la comprobación de tipos y ESLint.

[Controles táctiles de la maqueta](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/movil.html) · [Pruebas pendientes en teléfonos reales](../UX-04/Dispositivos.csv)
