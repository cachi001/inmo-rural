# Design

## Context

C-09 entregó E04_02, la ruta `/<inmobiliaria>/<referencia>` y el 503 sin servicio desde `proxy.ts`. C-10 sumó la zona pública con `ficha_publica_ubicada`, que no lee el punto privado. C-12 entregó reservar, cerrar y volver a ofrecer. C-14 agregó WhatsApp y correo a cada inmobiliaria, pero no un logo.

## Goals / Non-Goals

**Goals:** ficha completa sin fotos, QR estable, impresión y avisos de reservada y cerrada.

**Non-Goals:** fotos, ocultar y retirar, catálogo, portada, 3D, fracciones, logo propio y PDF del sistema.

## Decisions

### Aprobadas (2026-12-29, por m2)

1. **Marca de la inmobiliaria: su nombre con un monograma.** No hay dónde cargar un logo; sumarlo queda para otra ficha.
2. **«Consultar» abre WhatsApp, y si no hay, el correo.** El mensaje ya lleva la propiedad y la referencia. No se piden ni guardan datos del visitante.
3. **Un WhatsApp cargado sin `+` se toma como celular argentino.** Se quitan el `0`, el `15` y el `54` o `54 9` si están, y se antepone 549 a los diez dígitos que quedan. Uno del exterior tiene que llevar `+` y el código de país. Si el número no se entiende, no se arma el enlace y se usa el correo. Un fijo escrito solo con código de área no se distingue de un celular. Corregida el 2026-12-29 por la revisión del PR 34.
4. **Se muestran uso actual, acceso, agua y mejoras.** Se cargan desde C-06, pero el contrato público no los trae.
5. **La zona se marca con un punto, no con un círculo.** C-10 la ubica a 1 km o más del lugar real: un círculo haría creer que el campo está adentro.
6. **El mapa del IGN se carga al abrir la ficha.** El IGN recibe la dirección de internet del visitante y la zona que mira, no la página. Falta su respuesta escrita sobre el uso comercial, necesaria antes de producción.
7. **El QR y la impresión son públicos**, como en las maquetas de C-04: no hace falta ingresar.

### Técnicas

8. **Una función nueva, `ficha_publica_completa`**, con las columnas de `ficha_publica_ubicada` más las seis nuevas. Cambiar la que está en uso haría fallar a la API anterior durante una entrega. La anterior se quita después. `CHANGES.md` pide usar solo `ficha_publica_ubicada`: la nueva conserva su garantía, tampoco lee el punto privado ni la entrada.
9. **El QR se dibuja en el servidor como SVG** desde `Ficha.url` y no se guarda.
10. **La impresión usa estilos de impresión**, sin PDF.
11. **La página del QR vuelve a consultar E04_02**, igual que la ficha, con `no-store`. `proxy.ts` también la cubre cuando no hay servicio.
12. **El dominio del mapa se habilita solo en la ficha.** De la ficha a su página del QR se pasa recargando, así que el QR no lo necesita.
13. **El aviso de retirada de C-09 se conserva** y toma el mismo diseño. Nadie puede retirar hasta C-13.

## Risks / Trade-offs

- **Un cartel impreso sigue mostrando el precio viejo** → la hoja lleva la fecha y pide escanear el QR.
- **C-11a, C-13 y C-15 también agregan migraciones** → el segundo en unir renumera. C-11a usó la `0012`; esta es la `0013`.
- **Baja del permiso del propietario** → la ficha no lo vuelve a comprobar. Hay que sumarlo cuando exista esa baja.
- **Dirección pública definitiva sin definir** → hay que fijarla antes de imprimir carteles reales: el QR la lleva adentro.

## UI Mockups

- Design system revision: 7
- Decision: yes (2026-12-28)
- Mockups: [mockups/](mockups/README.md)
- Approval: approved (2026-12-29, by user), incluida la sección «Destacados» sumada ese día
- Visual verify: passed (2026-12-29, [mockups/verify/](mockups/verify/README.md)), con diferencias menores
- Preview: rendered (2026-12-29, `mockups/previews/`, 390x844 y 1440x900)
- Referencia: [maquetas de C-04](../archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html), pantallas `ficha` y `qr`

## Open Questions

- Dirección pública definitiva del sitio.
- Respuesta del IGN sobre el uso comercial del mapa.
