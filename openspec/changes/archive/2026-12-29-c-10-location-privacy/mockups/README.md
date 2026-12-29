# Maqueta C-10: ubicación y privacidad

Approval: approved (2026-12-28, by user)
Design system revision: 7
Preview: rendered (2026-12-28)

`index.html`, `c06.js` y `c08.js` son copias de las [maquetas de C-12](../../c-12-reserve-and-close/mockups/README.md); todo lo nuevo está en `c10.js`. Abrir `index.html` en un navegador: el botón «Pantallas» lista las de C-10. Necesita internet para la tipografía y el mapa. Datos y coordenadas inventados.

Se puede probar: elegir un punto y tocar el mapa lo mueve, y la zona avisa si queda a menos de 1 km.

## Pantallas

| Perfil | Pantalla | Qué muestra |
|---|---|---|
| Encargada | Sin marcar | Los tres puntos sin cargar; se puede publicar solo con el nombre |
| Encargada | Completa | Punto privado, zona y entrada, con el límite de 1 km y la confirmación de la entrada |
| Encargada | Zona demasiado cerca | Por qué no se guarda y qué hacer |
| Encargada | Mapa no disponible | Carga por coordenadas |
| Encargada | Cambios de otra persona | Conflicto (409), como en el editor |
| Encargada | Editar una publicada | Ubicación copiada y entrada sin confirmar |
| Encargada | En revisión | Solo lectura |
| Encargada | Revisión con zona y sin zona | Lo que va a ver el visitante, antes de aprobar |
| Vendedor y colaborador | Proponer la ubicación | Marca los puntos; no confirma la entrada |

## Decisiones de diseño

- Cada punto tiene letra además de color, para distinguirlos sin depender del color.
- «Qué ve el visitante» está siempre a la vista.
- No hay opción «exacta»: todavía no se puede publicar (C-13).
- El dibujo del contorno de la maqueta de C-04 queda para C-15.

## Capturas

`previews/`, a 1440×900 (`-escritorio`) y 390×844 (`-movil`).
