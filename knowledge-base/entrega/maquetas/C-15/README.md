# Maqueta C-15: contorno, fracción y loteo

Approval: approved (`m4`, 2026-12-29)
Design system revision: 7
Preview: rendered (2026-12-29)

`index.html`, `c06.js`, `c08.js` y `c10.js` son copias de las [maquetas de C-10](../../../../openspec/changes/archive/2026-12-29-c-10-location-privacy/mockups/README.md); todo lo nuevo está en `c15.js`. Abrir `index.html` en un navegador: el botón «Pantallas» lista las de C-15. Necesita internet para la tipografía y el mapa. Datos y coordenadas inventados.

Se puede probar: dibujar el contorno tocando el mapa, cerrarlo, arrastrar una esquina, borrarlo, confirmar la fracción y elegir o cargar un loteo.

## Pantallas

| Perfil | Pantalla | Qué muestra |
|---|---|---|
| Encargada | Lote de un loteo, loteo nuevo, número repetido | Al elegir el tipo Lote: suelto o parte de un loteo, y su número |
| Encargada | Editar un lote confirmado | Loteo y número fijos; avisa que cambiar la superficie anula la confirmación |
| Encargada | Cartera y detalle | A qué loteo pertenece cada lote |
| Encargada | Sin dibujar, dibujando, dibujado | El contorno como cuarto elemento de Ubicación |
| Encargada | Confirmada, confirmada sin dibujo | La fracción confirmada; el dibujo es opcional |
| Encargada | Contorno que se cruza | Por qué no se guarda y cómo corregirlo |
| Encargada | Cambió la superficie, editar una publicada | Por qué hay que confirmar de nuevo |
| Encargada | Mapa no disponible, en revisión | Confirma sin mapa; solo lectura |
| Encargada | Contorno de un campo | Se dibuja igual, pero no pide confirmar la fracción |
| Encargada | Revisión: falta la fracción, dar el permiso, lista | El orden: primero la fracción, después el permiso |
| Vendedor y colaborador | Proponer el contorno, falta la fracción | Dibujan; no confirman |

## Decisiones de diseño

- El contorno va dentro de Ubicación, no en una sección aparte. Los botones de dibujo están sobre el mapa.
- La superficie ofrecida y la medida del dibujo se muestran juntas, y se aclara que se publica la ofrecida.
- El formulario del permiso aparece recién cuando la fracción está confirmada, porque confirmarla después lo anula.
- La superficie de un lote se carga en m². Hoy el formulario la pide en hectáreas.
- El loteo es solo un nombre que agrupa. No se publica ni cuenta lotes disponibles.

## Para tener en cuenta al construir

- La API acepta contornos de varias partes; la maqueta dibuja una sola.
- La lista de la cartera (E02_05) no devuelve el loteo ni el número: mostrarlos ahí pide agregarlos a esa respuesta.
- El conflicto entre dos personas se resuelve como en la maqueta de C-10 y no se repite acá.

## Capturas

`previews/`, en computadora (1440 de ancho, `-escritorio`) y celular (390 de ancho, `-movil`), con el alto completo de cada pantalla. Sin errores de consola ni desplazamiento horizontal.
