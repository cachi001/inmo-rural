# Maqueta C-12: reservar, cerrar y volver a ofrecer

Approval: approved (2026-12-28, by user)
Design system revision: 6

Parte de las [maquetas de C-08](../../../../knowledge-base/entrega/maquetas/C-08/README.md): `index.html`, `c06.js` y `c08.js` son copias, y todo lo nuevo está en `c12.js`. Abrir `index.html` en un navegador; el botón «Pantallas» lista las de C-12. Necesita internet para la tipografía. Datos inventados.

## Pantallas

| Perfil | Pantalla | Qué muestra |
|---|---|---|
| Encargada | Cartera | Filtros Reservadas y Vendidas, que ya existían |
| Encargada | Disponible, Reservar, Reservada | «Acciones» según el estado y quién reservó |
| Encargada | Liberar, Liberar una oculta | Motivo obligatorio; la oculta sigue oculta |
| Encargada | Aprobar cambios de una reservada | Se aprueba y sigue reservada |
| Encargada | Venta con y sin reserva, Alquiler | Fecha, importe opcional en la venta y confirmación del respaldo si no había reserva |
| Encargada | Venta con cambios sin aprobar | Avisa que ya no se van a poder publicar |
| Encargada | Datos incorrectos | Fecha futura e importe en cero |
| Encargada | Vendida, Cargar y Corregir importe | Importe privado con su historial |
| Encargada | Volver a ofrecer, Referencia repetida, Borrador nuevo | Otra referencia, sin precio ni permiso |
| Vendedor | Disponible, Reservar, Reservada, Vendida | Reserva, pero no libera ni cierra; no ve que existe un importe |
| Vendedor | Otra persona la reservó | Conflicto (409) |

## Decisiones de diseño

- Todo se hace desde el detalle de la propiedad. Se quita «Reservas y ventas» del menú: los filtros de la cartera cumplen esa función.
- «Reofertar» se dice «Volver a ofrecer», y «cerrar», «Registrar la venta» o «Registrar el alquiler».
- Reservada y vendida no comparten color (pedido por Giuliano Espejo, 2026-12-28): reservada sigue en naranja; para vendida y alquilada se propone un verde muy oscuro con letra blanca.
- En el celular, la reserva o la venta van antes que los datos.

## Capturas

`previews/`, a 390×844 (`-movil`) y 1440×900 (`-escritorio`). Revisadas sin desplazamiento horizontal ni errores de la página; la consola solo avisa que falta el ícono de la pestaña.
