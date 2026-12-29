# Design

## Context

`oferta.visibilidad` ya admite `oculta` y `retirada`, y `publicacion` ya admite los eventos `ocultar`, `mostrar`, `proteger_ubicacion` y `retirar` (migraciones `0001` y `0008`). El contrato define E02_13 y la matriz la reserva al encargado. La ficha pública ya responde 404 y 410, y la respuesta preparada ya caduca al cambiar `version_comercial` (C-09). Falta quien produzca esos estados y todo lo que depende del permiso de ubicación (C-10).

Fuentes: E02_13, OP-P, S5-A03, N02 a N04 y la tabla de E05 en `Definitiva/04-API.md`; RN15 en la base de conocimiento.

## Goals / Non-Goals

**Goals:** E02_13 completa, barrera de ubicación, exacta publicable con permiso, una sola regla pública y sus pantallas.

**Non-Goals:** fotos (C-11b), QR de una baja (C-18a), catálogo (C-17), registro externo OP-D, cambios al contrato.

## Decisions

### Confirmadas por el responsable de la ficha (2026-12-29)

1. **Un borrador sin ningún dato no se puede descartar.** El contrato pide un respaldo en un registro externo (OP-D) que no existe: sin él, 422. Con datos cargados sí se descarta, y el motivo queda en el historial. Alternativa: permitirlo sin guardar el motivo, que contradice el contrato.
2. **La exacta se habilita en la API, pero la pantalla de ubicación sigue sin ofrecerla.** El permiso se carga hoy con un comando interno, así que la opción en pantalla sola no alcanza; necesita su ficha y su maqueta. Alternativa: sumarla acá, con otra pantalla para aprobar.
3. **Una vendida o alquilada oculta no se vuelve a mostrar.** Se puede ocultar y retirar. El contrato no lo define; se elige lo que no reexhibe nada. Alternativa: mostrarla y que el enlace diga «ya se vendió».
4. **Al vencer el permiso, el enlace da 404 y la propiedad cuenta como protegida.** Vuelve al aprobar una ubicación aproximada y mostrarla. Alternativa descartada por el contrato: seguir mostrándola sin mapa.
5. **La entrada se muestra al visitante** si el encargado permitió la llegada: en el mapa y con coordenadas para copiar.

### Técnicas

6. **La barrera no es una columna.** Rige si hay un `proteger_ubicacion` sin un `mostrar` posterior, o si lo publicado es exacto sin permiso vigente. Mostrar exige además que lo publicado sea otra revisión que la protegida. Entre aprobar la aproximada y mostrarla, una exacta sigue dando 422. Sale del historial, así que no se levanta al liberar una reserva y viaja en una restauración (`05-Datos.md`, «última barrera»).
7. **Regla pública única.** La función `situacion_publica` resuelve una oferta en visible, antecedente, retirada o nada, y comprueba el permiso de una exacta. La ficha pasa a leerla. El catálogo de C-17 lista muchas y no puede usarla, así que la migración le suma la misma condición sobre el permiso, escrita una sola vez.
8. **Función nueva y no la misma con otras columnas**, como en C-10 y C-16: la API anterior sigue funcionando durante la entrega.
9. **Permisos de base mínimos.** `inmorural_funciones` recibe la entrada, la llegada y las fechas del permiso. No recibe el punto privado, la constancia ni el motivo de baja. De una exacta con permiso vigente, la función devuelve el punto público, y la entrada solo si se permitió la llegada (N08 de `04-API.md`).
10. **Orden de comprobación:** perfil, cuerpo, clave, oferta tomada (`FOR UPDATE`) y versión. Mostrar evalúa RN08 al final; las otras tres no la llaman.
11. **Versiones:** cada cambio sube `oferta.version` una vez. `version_comercial` también, salvo al descartar un borrador que nunca fue público.
12. **Repetir un pedido ya hecho** devuelve la oferta como está ahora, igual que en C-12.
13. **Aprobar:** con barrera, una exacta da 422. Si la publicada estaba vencida, aprobar una aproximada deja la oferta oculta y anota antes la protección de la anterior.
14. **Baja del permiso:** si la revisión es la publicada y es exacta, el mismo comando oculta y anota la protección. El motivo del propietario no se copia al historial, que lee todo el equipo: se anota «Baja del permiso del propietario.». Una retirada sigue retirada.
15. **Permiso vencido en pantalla:** el contrato de `Oferta` no lo informa. Si lo publicado es exacto, el detalle consulta la vista previa (E02_11), que devuelve `permiso_precision` entre los faltantes. Si responde 503, avisa que no pudo comprobarlo.
16. **Una revisión enviada al retirar una publicada** queda como está y ya no admite decisiones, como al cerrar (C-12).

## Risks / Trade-offs

- Ocultar no recupera lo ya copiado ni publicado en otros sitios → la ventana lo recuerda.
- La base pasa a poder entregar un punto exacto al público → permiso comprobado en la misma consulta y pruebas de que el privado no sale.
- La cartera sigue diciendo «Disponible» cuando venció el permiso, porque `Oferta` no lo informa → lo avisa el detalle y no se puede preparar la respuesta. Corregirlo pide cambiar el contrato.
- Retirar no se deshace → confirmación explícita; se puede volver a ofrecer con otra referencia (C-12).
- Se toca código fuera de la zona, pedido por la ficha → cambios mínimos, declarados en el PR.

## Migration Plan

Es la `0016`, después de la `0015` de C-17. Agrega `situacion_publica` y rehace `catalogo_publico` con una condición más y las mismas columnas, en una sola transacción. La bajada es para bases de ensayo.

La rama tiene adentro `develop` con C-15, C-16 y C-17 (`a5c4c85`).

## UI Mockups

- Design system revision: 7
- Decision: yes (2026-12-29)
- Mockups: [mockups/](mockups/README.md)
- Approval: approved (2026-12-29, by user)
- Preview: rendered (2026-12-29, `mockups/previews/`)
- Visual verify: differences (2026-12-29, `mockups/verify/`)

Se compararon lado a lado las 28 pantallas de la maqueta, a 390×844 y 1440×900, con C-15 y C-16 adentro (el recorrido se repitió con C-17), la API y PostgreSQL reales y una identidad de ensayo. Sin bloqueantes, errores de consola ni desbordes. Coinciden, salvo estas diferencias menores:

1. Los errores dentro de una ventana van en rojo y sin barra al costado, como en las ventanas de C-12.
2. Una reservada oculta también ofrece «Editar», por la decisión 1 de C-12.
3. «Historial comercial» y los cuadros de la reserva o el cierre van antes de «Publicación», como los dejó C-12.
4. «Retirar» apagado se ve en rojo atenuado y no en gris.
5. Las coordenadas llevan punto decimal y no coma, para que otros mapas las puedan leer.

También se abrieron, sin maqueta propia, «Revisión» y «Ubicación» de una exacta, «Revisión» con el permiso vencido y la ficha aproximada. «No encontrada» se comprobó solo por su respuesta 404: es la pantalla de C-16 sin cambios.

«Cerrar sesión», del menú de la cuenta, mide menos de 40 px de alto en el celular. Ya estaba así y no es de esta ficha.
