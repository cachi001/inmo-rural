# Design

## Context

`oferta` ya tiene `disponibilidad`, `version_comercial`, `origen_id`, la restricción de cierre según operación y el índice de una sola oferta abierta por inmueble (migración `0001`). No existen `reserva`, `cierre` ni `importe_cierre`. La matriz de permisos ya incluye E05_01 a E05_08 y el contrato los define. Correspondencia: `Definitiva/anexos/modelo.dbml` y «Contrato funcional E05» de `Definitiva/04-API.md`.

## Goals / Non-Goals

**Goals:** las ocho operaciones E05, sus pantallas y la regla de no ofrecer lo comprometido.

**Non-Goals:** ocultar y retirar (C-13), superficie pública (C-16), preparaciones de respuesta (C-19), cambios al contrato.

## Decisions

### Confirmadas por el responsable de la ficha (2026-12-28)

1. **Una reservada se puede enviar y aprobar.** La API ya lo permite; la web lo frena porque la vista previa agrega `no_disponible`. La web pasa a no bloquear por ese faltante cuando la oferta está reservada; la vista previa sigue sin armar la ficha. Permite corregir un dato sin liberar la reserva. Alternativa: congelarla y que la API responda 422.
2. **Cerrar con una revisión sin resolver.** Se permite y la revisión queda como está: no admite decisiones y ya no aparece en «Por aprobar». Alternativa: exigir resolverla antes, lo que demora registrar una venta ya hecha.
3. **Contenido del borrador al reofertar.** Copia la última revisión aprobada (o la última, si nunca hubo), con precio pendiente y sin permiso. Alternativa: borrador vacío, que obliga a cargar todo otra vez.

### Técnicas

4. **Migración `0011`** con las tres tablas, seguridad por fila e índice único parcial de reserva activa. Permisos mínimos para la API: `reserva` consulta, alta y cambio solo de estado y resolución; `cierre` consulta, alta y cambio de versión; `importe_cierre` solo consulta y alta, para que el historial no se pueda reescribir.
5. **Un solo orden de bloqueo:** primero la oferta (`FOR UPDATE`) y se compara `X-Version-Esperada`, como en C-08. La reserva activa y el cierre único quedan además garantizados por la base.
6. **Versiones:** reservar, liberar y cerrar suben `oferta.version` y `version_comercial`, para que C-19 descarte preparaciones viejas. Corregir un importe sube solo `cierre.version`, que es la versión esperada de E05_07.
7. **Estados no admitidos:** 422 con códigos (`ReglaIncumplida`), según la tabla de E05. Lo que la tabla no enumera se rechaza.
8. **Comandos repetibles:** se usa `ejecutar`; en E05_02 el comando guarda la reserva. Los importes no entran en la actividad ni en los registros; la firma del comando guarda solo su huella. Repetir un pedido ya hecho devuelve su mismo recurso como está ahora, sin comparar la versión: `04-API.md` lo pide para E05_02 y se aplica igual a E05_03, E05_04 y E05_07, porque un 409 haría creer que no se hizo.
9. **Fecha no futura:** misma tolerancia de reloj de cinco minutos que el permiso de C-08. La fecha mínima es el 2000-01-01 en hora argentina: un cierre no se deshace y una fecha anterior es un año mal escrito.
10. **Retirada:** E05_08 la admite como origen desde ahora; se prueba sembrando el estado, porque retirar llega con C-13.

## Risks / Trade-offs

- Un cierre directo se respalda fuera del sistema → la pantalla pide confirmación y lo dice; el cuerpo no recibe comprobantes.
- Un cierre equivocado no tiene deshacer → confirmación explícita con tipo y fecha; corregirlo queda fuera del piloto.
- Se toca `apps/web/cartera/` y `apps/web/revision/`, fuera de la zona → cambios mínimos, declarados en el PR.

## Migration Plan

La `0009` y la `0010` están reservadas por trabajo que todavía no está en el repositorio remoto (indicado por Giuliano Espejo, 2026-12-28). Mientras falten, en esta rama la `0011` sigue a la `0008` para poder probarla. Cuando lleguen a `develop`, se actualiza la rama, la `0011` pasa a seguir a la `0010` y se repiten las pruebas. C-12 no se une antes que ellas.

Solo agrega tablas. La bajada las borra y es para bases de ensayo.

## UI Mockups

- Design system revision: 7 (la maqueta se aprobó con la 6; la 7 solo suma el color de vendida y alquilada que la maqueta proponía)
- Decision: yes (2026-12-28)
- Mockups: [mockups/](mockups/README.md)
- Approval: approved (2026-12-28, by user)
- Preview: rendered (2026-12-28, `mockups/previews/`)
- Visual verify: differences (2026-12-28, menores y a propósito; capturas en [mockups/verify/](mockups/verify/))

### Comparación con la maqueta

La web compilada para producción, con la API y PostgreSQL reales y sesiones de ensayo, a 390×844 y 1440×900. Sin errores de consola, pedidos fallidos ni desplazamiento horizontal.

Corregido al comparar: las ventanas quedaban arriba a la izquierda en escritorio (también «Devolver», de C-08); en el celular «Acciones» no ocupaba el ancho ni abría hacia arriba; el orden de los cuadros en el celular; el error de un campo seguía mientras se lo corregía.

Diferencias que quedan, todas menores:

1. El historial dice «Reserva liberada» con la fecha, sin quién ni el motivo: el contrato (`Reserva`) no los devuelve. El motivo se guarda.
2. El cierre muestra su fecha, sin hora.
3. «Sin precio» en lugar de «Pendiente», y los cuadros Publicación e Historial y los datos Financiación y Mejoras: ya eran así desde C-06 y C-08.
4. «Liberar» es rojo, como «Devolver» en C-08.
5. «El encargado» en lugar de «la encargada», como en el resto de la aplicación.
6. Al escribir un importe, la ventana muestra cómo se va a guardar.
