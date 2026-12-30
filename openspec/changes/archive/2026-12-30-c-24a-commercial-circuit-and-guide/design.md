# Design

## Context

Hoy el sistema sabe que una propiedad dejó de ofrecerse, por reserva o cierre (C-12) o por ocultarla, protegerla o retirarla (C-13), pero no desde cuándo ni dónde más estaba anunciada. RN43 pide registrar por referencia y canal el titular, el suplente, el plazo, el momento y la constancia.

**Los documentos no coinciden:**

| Fuente | Dice |
|---|---|
| `Definitiva/03`, `05` y `permisos.csv` | Control manual, fuera del producto. E09 sin API; la constancia no va en la base |
| `CHANGES.md`, C-24a | Pantalla de canales, con zona en la API y en la web |
| Maquetas de C-04 | Recuadro «Bajas por canal» en la propiedad |
| Sistema de diseño, mapa de navegación | Pestaña «Canales» para encargado y vendedor |
| B60a | 10 horas para guía y planilla, sin horas para una pantalla |

Definitiva manda salvo que [11](../../../knowledge-base/11_cambios_sobre_r14s6.md) diga otra cosa, y 11 no lo menciona. Lo resuelve la decisión 1.

## Goals / Non-Goals

**Goals:** saber qué avisos externos faltan bajar, quién los baja y con qué constancia; una guía que sirva sin el sistema; el circuito probado de punta a punta.

**Non-Goals:** integrarse con portales, enviar avisos, adjuntar capturas, estadísticas por canal, y todo lo de C-24b.

## Decisions

### Aprobadas (2026-12-30, por `m2`)

1. **Pantalla dentro del sistema, además de la guía.** Es lo que pide `CHANGES.md`. Requiere un cambio nuevo en 11 y sumar horas: las 32 no la incluyen. Alternativa: solo guía y planilla, como dice Definitiva, sin base, API ni pantalla.
2. **Una reserva también pide la baja.** Mientras está reservada no se ofrece, y el aviso externo la seguiría ofreciendo. Alternativa: pedirla solo al vender, alquilar o retirar.
3. **Solo confirma el titular o el suplente**, no el encargado por ser encargado. Pueden serlo un encargado o un vendedor activos, los dos perfiles que tienen la pestaña. Si hace falta, el encargado se asigna a sí mismo.
4. **La constancia es un texto** de hasta 500 caracteres, sin archivos. Una captura puede tener datos de terceros.
5. **Plazo provisional de 24 horas** corridas, editable por canal. El definitivo sale de D07.
6. **Hasta dos canales por inmobiliaria**, como pide el piloto.

### Técnicas

7. **Las pendientes se calculan, no se guardan.** Son las propiedades que dejaron de ofrecerse por los canales, menos las confirmadas. Así no dependen de un proceso que las cree ni se pierden si falla.
8. **`canal`**: nombre, titular, suplente y plazo en horas, con versión. Titular y suplente son membresías de la misma agencia. «Listo» o «bloqueado» se calcula al leer: una suspendida, dada de baja o pasada a colaborador lo bloquea.
9. **`baja_canal`**: solo se agrega. Guarda oferta, canal y el nombre que tenía, resultado, constancia, quién, cuándo y el momento desde el que no se ofrece. Es única por oferta, canal y ese momento: por eso liberar y volver a reservar pide otra baja.
10. **Ese momento lo mantiene la base**, en una columna nueva de `oferta`: un disparador la llena cuando deja de estar publicada y disponible, y la vacía cuando vuelve. Así vale para los cinco cambios sin tocar C-12 ni C-13, también con la API anterior en marcha. Deducirlo de los historiales pediría cruzar tres tablas en cada lectura. Las que ya no se ofrecen al migrar quedan sin fecha.
    - Reservar una oculta, o vender una reservada, no lo cambia: ya no se ofrecía.
    - Un borrador descartado nunca se ofreció: no pide bajas.
    - Si vence el permiso de la ubicación exacta, la ficha deja de verse, pero la oferta sigue publicada y disponible: no pide bajas.
11. **Solo cuentan los canales que ya existían** cuando la propiedad dejó de ofrecerse. Si no, cargar un canal traería todas las ventas anteriores.
12. **Operaciones:** E09_02 lista canales y pendientes, E09_04 guarda un canal, E09_05 confirma una baja y E09_06 muestra las de una oferta. Tienen menos alcance que en Definitiva. Las dos escrituras usan clave de intento; guardar también versión esperada, y confirmar el momento desde el que no se ofrece, para no confirmar otra baja. Confirmar usa la capacidad de bajas de C-18c.

## Risks / Trade-offs

- **D07 sin acordar** ([PR 52](https://github.com/cachi001/inmo-rural/pull/52)) → se programa con valores provisorios, pero C-24a no se cierra.
- **C-24a no tiene margen y la pantalla suma trabajo** → si no entra, la alternativa de la decisión 1 cumple RN43 con la planilla.
- **Una constancia puede llevar datos personales** → la pantalla lo advierte y el texto no sale en registros.
- **Confirmar no prueba que el aviso se haya bajado** → queda el nombre de quien lo afirma; no hay control automático.
- **Un canal cargado tarde no avisa de lo anterior** → la guía pide revisar a mano los avisos viejos al cargarlo.
- **Dos teléfonos reales no llegan a `inmorural.localhost`** → el recorrido necesita un entorno al que lleguen, con un certificado que acepten. No existe todavía.

## UI Mockups

- Design system revision: 7
- Decision: yes (2026-12-29)
- Mockups: [mockups/](mockups/README.md)
- Approval: approved (2026-12-30, by user)
- Visual verify: passed (2026-12-30, [mockups/verify/](mockups/verify/README.md)), con diferencias menores
- Preview: rendered (2026-12-30, `mockups/previews/`, 390x844 y 1440x900)
- Referencia: [maquetas de C-04](../archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html), pantalla `disponibilidad`

## Open Questions

- D07: nombres de los dos canales, titulares, suplentes, plazos y horario.
- Quién conserva la planilla y dónde (D07-01).
- Dónde se hace el recorrido con los dos teléfonos: una red local con certificado propio o un servidor de ensayo.
