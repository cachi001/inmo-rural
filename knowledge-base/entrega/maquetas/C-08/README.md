# Maqueta C-08: por aprobar y revisión

Approval: approved (2026-12-28, by user)
Design system revision: 6
Visual verify: differences (2026-12-28), intencionales; ver [C-08](../../C-08.md)

Parte de las [maquetas de C-06](../../../../openspec/changes/archive/2026-12-28-c-06-offer-draft/mockups/README.md): `index.html` y `c06.js` son copias, y todo lo nuevo está en `c08.js`. Abrir `index.html` con un servidor local; el botón «Pantallas» lista las de C-08, separadas por perfil. Necesita internet para la tipografía. Datos inventados.

## Pantallas

| Perfil | Pantalla | Qué muestra |
|---|---|---|
| Encargada | Por aprobar (y vacía) | Lo enviado a revisión, con su estado: lista para aprobar o falta el permiso |
| Encargada | Detalle en revisión | El detalle de C-06 con «Revisar» y el estado de la publicación |
| Encargada | Revisar y decidir | Datos a publicar, lo que falta, el permiso, el historial y «Decidir»: aprobar y publicar, o devolver |
| Encargada | Devolver con motivo | Hoja con el motivo obligatorio |
| Encargada | Recién publicada | El detalle publicado, con aviso y el historial |
| Encargada | Enviada sin permiso | Aprobar está apagado; explica que hay que devolverla y dar el permiso en el borrador |
| Encargada | Borrador: dar el permiso | Formulario del permiso del propietario, y «Acciones»: enviar a revisión o tomar el borrador |
| Encargada | Tomar el borrador | Hoja con el motivo del relevo |
| Encargada | Otra persona decidió / No se pudo comprobar | Conflicto (409) y regla no disponible (503) |
| Vendedor | Borrador sin permiso | Avisa antes de enviar que falta el permiso de la encargada |
| Vendedor | Faltan datos | Enviar apagado y qué completar |
| Vendedor | Enviada / Devuelta | Congelada mientras se revisa; el motivo de la devolución a la vista |

## Decisiones de diseño

- Dos o más acciones van en un botón con desplegable, como en C-06. En el celular el desplegable abre hacia arriba desde la barra inferior.
- En el celular, «Antes de publicar» va primero: es lo que la encargada mira para decidir.
- «Por aprobar» va en el menú del encargado, debajo de Propiedades (mapa de navegación del sistema de diseño).
- Sin fotos ni ubicación: llegan con C-11 y C-10.

## Capturas

`previews/`, a 1440×900 (`-escritorio`) y 390×844 (`-movil`). Revisadas sin desplazamiento horizontal ni errores en la consola. Los botones chicos que quedan son del marco de C-04 (logo y menú de la cuenta).
