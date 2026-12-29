# Maqueta C-13: ocultar, mostrar, proteger la ubicación y retirar

Approval: approved (2026-12-29, by user)
Design system revision: 7

Parte de las [maquetas de C-12](../../archive/2026-12-29-c-12-reserve-and-close/mockups/README.md): `index.html`, `c06.js`, `c08.js` y `c12.js` son copias, y todo lo nuevo está en `c13.js`. Abrir `index.html` en un navegador; el botón «Pantallas» lista las 25 del panel. [publica.html](publica.html) tiene lo que ve el visitante, sobre las maquetas de C-16. Necesita internet para la tipografía. Datos inventados.

## Pantallas

| Perfil | Pantalla | Qué muestra |
|---|---|---|
| Encargado | Publicada, Ocultar, Oculta | Las tres acciones nuevas en «Acciones» y el aviso de que no se ve |
| Encargado | Mostrar, con un permiso faltante y sin servicio | Qué falta; sigue oculta |
| Encargado | Proteger, Protegida, Lista para mostrar | El recorrido hasta volver a mostrarla |
| Encargado | Permiso vencido, Exacta sin servicio | No se ve aunque nadie la haya ocultado; qué pasa si no se puede comprobar |
| Encargado | Retirar, Retirada | Confirmación y salida con «Volver a ofrecer» |
| Encargado | La reservaron antes | Conflicto (409): no se retiró |
| Encargado | Borrador, Descartar, Descartada | Lo mismo para algo que nunca se publicó |
| Encargado | Reservada y oculta, Vendida, Ocultar una vendida, Vendida y oculta | Qué se puede en cada caso |
| Vendedor | Oculta, Permiso vencido, Retirada | Que no la ofrezca, sin las acciones |
| Visitante | Ubicación exacta, con y sin la entrada | El texto deja de decir «zona aproximada» |
| Visitante | Retirada, No encontrada | Iguales a C-16 |

## Decisiones de diseño

- Todo entra en el menú «Acciones» de C-12, separado por una línea de lo comercial.
- Todas piden motivo. Solo «Retirar» pide además una confirmación.
- «Retirar» en un borrador se dice «Descartar».
- Una acción que no se puede hacer por ahora queda a la vista, apagada y con el motivo.
- La entrada se muestra en el mapa y con coordenadas para copiar, sin abrir un servicio externo.
- El dibujo del mapa público es provisorio (TBD), como en C-16.

## Capturas

`previews/`, a 390×844 (`-movil`) y 1440×900 (`-escritorio`). Revisadas, sin desplazamiento horizontal ni errores de consola.
