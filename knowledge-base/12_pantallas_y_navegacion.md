# Pantallas y navegación

## Carga guiada en el PR 69

El recorrido propuesto se divide en Datos, Ubicación, Fotos y Revisión. Los indicadores distinguen datos fijos, requisitos para guardar o enviar y campos opcionales. Al retomar un borrador se debe comprobar su referencia. Para fotos se muestran por separado recepción, permiso, selección y posición pendiente de guardar.

Para recorrer las vistas en el navegador, abrí el [catálogo](https://cortezalberto.github.io/inmorural-maquetas/#catalogo), la [carga](https://cortezalberto.github.io/inmorural-maquetas/#carga) o los [estados de fotos](https://cortezalberto.github.io/inmorural-maquetas/#fotos). El PR 71 permite comparar búsqueda, mapa y galería en la aplicación de ensayo.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

Derivada de los recorridos de [03 Módulos](../Definitiva/03-Modulos.md). La referencia aprobada de la base son las [maquetas de C-04](../openspec/changes/archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html); el mapa de navegación está en el [sistema de diseño](../design-system/README.md).

| Pantalla | Quién | Operaciones | Sprint S6 |
|---|---|---|---|
| Ingreso y elección de agencia | R, O, C | E01_01 | R04 |
| Pedir el alta | V | E01_14 | R04 |
| Elegir la contraseña propia | U | E01_20 | R04 |
| Equipo | R | E01_11–E01_13, E01_18, E01_19 | R04 |
| Datos de la inmobiliaria | R | E01_04, E01_05 | R04 |
| Inmobiliarias: solicitudes, alta y estado | P | E01_02–E01_04, E01_15–E01_17, E01_21 | R04 |
| Cartera: inmuebles y ofertas | R, O, C | E02_01–E02_06 | R04 |
| Editor de borrador | R, O, C | E02_08, E02_09 | R05 |
| Ubicación y contorno | R, O, C | E03_01–E03_03 | R05 |
| Fotos | R, O, C | E07_01–E07_05, E02_08 | R07 |
| Revisión y publicación | R aprueba | E02_10–E02_14 | R08 |
| Reserva, cierre y reoferta | R, O | E05_01–E05_08 | R08 |
| Catálogo, ficha y QR | V | E04_01–E04_03 | R09 |
| Respuesta: copiar o compartir | R, O | E04_04–E04_06 | R10 |
| Canales y bajas de avisos externos | R, O; los canales los carga R | E09_02, E09_04–E09_06 | R11 |

## Fotos en la base integrada (C-11b)

`/panel/<inmobiliaria>/propiedad/<ref>/fotos`, tercer paso de la propiedad, entre «Ubicación» y «Revisión», y también desde el detalle. Sigue la maqueta `fotos/LA-014` de C-04.

- **Subir:** JPEG o PNG de hasta 10 MB, de a varias. Cada foto queda «Pendiente» hasta que el trabajador prepara la copia sin metadatos, y después «Lista». «Actualizar estados» relee la lista.
- **En la ficha, en este orden:** las fotos elegidas. La primera dice «Portada». Cada una se mueve un lugar, pasa a ser la primera o se quita. «Guardar fotos» guarda el borrador con esa lista (hasta 30) y los demás datos sin cambios.
- **Cargadas y sin usar:** el resto. Solo una «Autorizada» se puede sumar a la ficha.
- **Permiso:** solo el encargado ve «Autorizar» (en una «Lista») y «Revocar» (en una pendiente, lista o autorizada), y cada uno pide la constancia del propietario. Revocar la saca de todas las revisiones y de la ficha publicada en el momento. El vendedor y el colaborador ven los estados sin esos botones; igual lo decide la API.
- **Sin cambios:** con la revisión enviada, aprobada o devuelta, o con la propiedad cerrada, las fotos se ven pero no se cambian. Para cambiarlas se edita el borrador, que copia las de la anterior.
- **Vista en el panel:** las miniaturas son la copia depurada (E07_04), pedida por la web con la sesión del servidor. El original no se muestra nunca.
- **Alcance de la galería.** En 947162c, E07_02 muestra las fotos de la inmobiliaria y la API rechaza una foto ajena a la oferta al guardar. En el PR 70 se especifica el filtro `ofertaId`. La aplicación del PR 69 lo utiliza y permite comprobar la recepción de una subida propia. Consultá el [recorrido de la candidata](../docs/actualizacion/carga.md).

La ficha pública muestra las fotos en ese orden, con la portada grande. Sin fotos, sigue siendo una ficha de texto. En el catálogo, cada tarjeta lleva la portada arriba, como en la maqueta de C-04; sin fotos queda solo el texto. El mapa no lleva fotos.

**Entrada propuesta para R y O en el teléfono:** la cartera, con buscador por referencia, porque la tarea central es responder.

La tabla conserva los sprints de R14-S6. El [registro de implementación](../CHANGES.md) muestra el orden efectivo de las entregas. El [inventario de pantallas](../docs/actualizacion/referencia.md#archivos-de-pantalla) vincula cada ruta con su archivo.

## Dispositivos y accesibilidad

- Se diseña y prueba primero en teléfono: Chrome en Android y Safari en iOS, en sus dos últimas versiones mayores.
- En escritorio: Chrome, Edge, Firefox y Safari actuales.
- Objetivo de accesibilidad: WCAG 2.2, nivel AA.

## Buscadores

El catálogo del piloto **no se indexa** (`noindex`). Se vuelve a decidir antes de producción.
