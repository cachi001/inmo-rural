# Recorrido del circuito

2026-12-30, de 11:18 a 11:44 (hora argentina), sobre `d73c02a`. Inmobiliaria, personas, fotos y permisos inventados; ingreso real con Clerk de desarrollo. Entorno en la red local, con HTTPS.

**No se hizo en dos teléfonos.** Se hizo en el navegador de la computadora, en ventanas angostas, con dos pestañas de la misma sesión del encargado. Sirve como anticipo: el recorrido que pide la ficha sigue pendiente.

| Paso | Campo | Casa | Lote |
|---|---|---|---|
| Cargar, subir y autorizar una foto, enviar y aprobar | Publicada | Publicada | Publicada, con la fracción confirmada |
| Precio, superficie y zona en los dos catálogos | Coinciden | Coinciden | Coinciden |
| Preparar la respuesta y reservar desde la otra pestaña | 11:40 | 11:41 | 11:42 |
| Copiar la respuesta preparada antes | Rechazada (409) | Rechazada (409) | Rechazada (409) |
| Baja pendiente en «Canales» | Sí | Sí | Sí |

| Además | Resultado |
|---|---|
| Ficha y catálogo del campo reservado | Dice «Reservada», sin datos, y sale del catálogo |
| Confirmar la baja del campo, con constancia | Confirmada a las 11:42 |
| Liberar y retirar el lote | Vuelve a pedir la baja, con la hora nueva |
| Enlace, foto y API del lote retirado | Ningún dato; 410 en la foto y en la API |
| Constancias, correos y zona en los registros | No aparecen |

## Hallazgo, corregido

Las páginas públicas se trababan hasta 5 segundos y a veces respondían «no disponible». Antes de armar cada página, la web consulta la API y descartaba la respuesta sin leerla: la conexión quedaba tomada hasta que la API la cerraba y el pedido siguiente esperaba ahí. Ahora la lee entera.

| 30 pedidos a cada una | Más de 1 s, antes | Más de 1 s, después |
|---|---|---|
| Ficha | 10 | 0 |
| QR | 7 | 0 |
| Catálogo de la inmobiliaria | 8 | 0 |
| Catálogo general | 13 | 0 |

## Sin comprobar

- Dos teléfonos reales, la cámara del teléfono y dos personas a la vez.
- El ingreso del vendedor y de la segunda inmobiliaria. La separación entre inmobiliarias la cubren las pruebas automáticas con base real.
- Que otra persona siga la guía sin ayuda.
