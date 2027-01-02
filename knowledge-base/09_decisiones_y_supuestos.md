# Decisiones y supuestos

## Vigencia de las decisiones

Se conservan las decisiones firmadas y sus fechas. D02 y D03 constan aprobadas y D08 fija objetivos. El dominio propio por inmobiliaria continúa como propuesta. Las revisiones de pantalla y la revisión técnica del código tienen alcance distinto de la aprobación humana de un PR o de la salida a producción.

Las mejoras de presentación de los PR 69 y 71 no cambian por sí solas las decisiones sobre precisión, aprobación o difusión. Consultá el [estado de las versiones](../docs/actualizacion/versiones.md).

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

Todas las decisiones de esta tabla las aprobó el usuario el 26 de diciembre de 2026.

| ID | Decisión | Motivo | Qué se resigna |
|---|---|---|---|
| DD-01 | API y trabajador en Python con structlog | Elección del equipo | El ensayo de ZEN se hizo en Node |
| DD-02 | Web en Next.js con pino | Elección del equipo | — |
| DD-03 | ZEN fuera solo del piloto; vuelve después | En el piloto resuelve una regla con tres entradas | Editar la regla sin publicar la aplicación |
| DD-04 | Recorrido mínimo temprano | La primera respuesta copiable aparecía en R10 | Reordenar el backlog |
| DD-05 | Compartir desde el teléfono sin destinatario | Es el primer criterio que marcó la auditoría | Cambia RN24 |
| DD-06 | Seguridad P0 y observabilidad al alcance | Proteger la plataforma y poder operarla | Horas sin estimar |
| DD-07 | Alojar en un hosting | Elección del equipo | (TBD) según plan |
| DD-08 | Una sola instalación multiagencia | Operar una sola vez | Un error de aislamiento afecta a todas |
| DD-09 | El sistema es la base del producto, no un descartable | Dirección del proyecto | Más exigencia desde el inicio |
| DD-10 | Se reestima el plan | Los cambios no tienen horas | El tope de 1.514 h queda abierto |
| DD-11 | Construir de nuevo, aprovechando pantallas y casos | La aplicación actual tiene otra arquitectura | No reutilizar código |
| DD-12 | Clerk se mantiene | Identidad resuelta | Depender de un tercero |
| DD-13 | Antes de cargar datos de personas reales se cierran seguridad y datos personales | Proteger a las personas | — |
| DD-14 | Versiones, mapas, Sentry, seguridad por fila y recuperación según [02](02_descripcion_general.md), [13](13_infraestructura_y_operacion.md) y [14](14_seguridad_y_datos_personales.md) | Cerrar lo técnico | Ver cada ficha |

## Supuestos

| ID | Supuesto | Riesgo si es falso | Cómo validar |
|---|---|---|---|
| SU-01 | El proveedor elegido permite Docker y almacenamiento externo | No se puede desplegar o recuperar | Confirmar proveedor y plan |
| SU-02 | La función RN08 respeta el contrato de ZEN | Rehacer al reincorporarlo | Correr los 18 casos |
| SU-04 | Las 54 opciones provisionales de `Definitiva` | Cambia reglas o alcance | [09 Decisiones](../Definitiva/09-Decisiones-pendientes.md) |

## Valores iniciales aceptados

El 26 de diciembre de 2026 se pidió documentar: invitaciones por Clerk ([07](07_flujos_principales.md)), dispositivos, accesibilidad y no indexación ([12](12_pantallas_y_navegacion.md)), dominio, costos y objetivos de carga ([13](13_infraestructura_y_operacion.md)) y conservación de registros ([14](14_seguridad_y_datos_personales.md)). Se revisan al medir.

## Segundo factor: apagado

Emiliano, 2026-12-27. El ingreso es con correo y contraseña. El segundo factor no se activa en Clerk ni se exige en la API, porque no está decidido ni validado pagar el plan de Clerk que pide en producción. La API tiene el control hecho y probado, apagado por configuración (`INMORURAL_EXIGIR_SEGUNDO_FACTOR`). Deja en suspenso M8 y S01 en lo que toca al segundo factor; se activa antes de cargar datos de personas reales (decidido el 2026-12-28).

## D02 y D03 aprobadas

Emiliano las aprobó el 2026-12-27.

| Decisión | Qué queda definido |
|---|---|
| D02 | Las pruebas usan datos inventados; la privacidad de la ubicación se prueba con puntos ficticios separados de cualquier propiedad real; antes de cambiar servicios o datos se verifica y ensaya; cada versión se entrega con vuelta atrás y mediciones |
| D03 | La agencia de ensayo usa una marca autorizada y un canal de prueba; un invitado entra al activarse su vínculo; el asesor prepara y el responsable decide; el soporte se asigna con límites |

Los tiempos y la cantidad de intentos de la cola (C-05) quedan en los valores propuestos hasta medirlos.

## Cuentas y registro

El usuario, 2026-12-28. La cuenta de administración se crea sola (M14). El registro público de Clerk queda abierto, para que una persona interesada pueda tener cuenta: esa cuenta no ve ni toca datos de ninguna inmobiliaria. Las consultas sobre una propiedad no piden cuenta.

## Reparto en paralelo

Aprobado el 2026-12-29 (confirmado por Emiliano). El detalle está en [CHANGES.md](../CHANGES.md).

- Lo pendiente pasa a 20 entregas: C-11 en dos, C-18 en tres, C-19, C-22 y C-24 en dos o tres.
- Algunas comprobaciones pasan a una entrega posterior, para que nadie espere solo para probar un caso.
- No hay revisor fijo: toma el PR el primero libre, nunca su autor, y corrige lo que encuentra.
- «Unida» destraba a las siguientes; a `main` pasa solo lo «cerrado».
- El consumo de tokens se registra y ya no frena el cierre ni el archivado.

## D07: canales y responsables

Acordado el 2026-12-30 entre `m2` y `m4`, en el [PR 52](https://github.com/cachi001/inmo-rural/pull/52). Un canal es un sitio externo donde también se anuncia una propiedad. La pantalla es [M27](11_cambios_sobre_r14s6.md) y los pasos están en la [guía](../docs/operacion/canales.md).

| Punto | Queda así |
|---|---|
| Diferencias (D07-01) | Si la planilla y el sistema no coinciden, la propiedad no se ofrece hasta aclararlo. Ante la duda vale la baja |
| Responsables (D07-02) | Cada canal tiene un titular y un suplente distintos. Si falta uno, el canal queda bloqueado: no se anuncia nada nuevo y sus bajas siguen pendientes |
| Plazo (D07-02) | 24 horas corridas desde que la propiedad deja de ofrecerse, también fuera del horario de atención. Se puede cambiar por canal |
| Si no responden (D07-02) | Vencido el plazo se ocupa también el suplente. Si no responde ninguno de los dos, se avisa al encargado. El sistema no manda avisos: las vencidas solo se ven en «Canales» |
| Qué obliga a bajar el aviso | Una reserva, una venta, un alquiler, ocultar o retirar. Mientras está reservada no se ofrece |
| Horario de atención | De lunes a viernes, de 9 a 18. Es para avisar y responder: el plazo de 24 horas corre igual fuera de él. Lo fijó `m2` y cada inmobiliaria lo puede cambiar |
| Prueba de una baja (D07-03) | Una constancia escrita por canal: qué se comprobó, quién y cuándo. Bajarla en el sistema no cuenta como baja en el canal. Sin constancia, sigue pendiente |
| Canales | Por ahora dos de ensayo, «Portal de ensayo» y «Redes de ensayo». Los reales, con sus responsables, los define cada inmobiliaria |
| Planilla (D07-04) | La guarda el encargado en una carpeta compartida a la que también llega el suplente y que no depende de nuestro servidor |

**Pasar a la planilla y volver (D07-04):**

1. Si el sistema no se recupera, se pasa a la planilla antes de los [30 minutos](13_infraestructura_y_operacion.md#límites-de-recuperación) y se anota la hora.
2. Se deja de ofrecer todo lo que no se pueda confirmar.
3. Las altas, los cambios y las bajas se anotan en la planilla, con quién y cuándo.
4. El administrador de la plataforma avisa que el sistema se recuperó. Al volver, primero se cargan las bajas y después lo demás.
5. Se reabre cuando la planilla y el sistema coinciden. Nada dado de baja vuelve a ofrecerse.

No espera la conformidad de Romero: por [M15](11_cambios_sobre_r14s6.md), el proyecto no depende de aprobaciones de terceros. Si una inmobiliaria pide otra cosa, se revisa.

## D08: pérdida y caída aceptables

Decidida por `m1` el 2026-12-30, con los valores propuestos. Figuraba a cargo de `m4`, que no participó.

| Punto | Qué queda definido |
|---|---|
| Pérdida de datos (D08-01) | Hasta 15 minutos. Siempre se concilian las bajas y los resultados inciertos |
| Paso a manual (D08-02) | Dentro de los 30 minutos desde que se detecta la falla |
| Recuperación integral (D08-02) | Dentro de las 4 horas en horario de atención |
| Qué vuelve junto (D08-03) | Base, fotos, permisos, cola y la regla RN08 |
| Corte al confirmar (D08-04) | Se consulta y concilia el intento; no se crea uno nuevo |

Falta medir los tres tiempos en el servidor definitivo y fijar el horario de atención.

## Alcance de la aceptación (C-25)

Decidido por `m1` el 2026-12-30: se comprueban los riesgos que causan daño (separación entre inmobiliarias, datos privados, bajas, reservas y precios). El resto de los 43 casos no condiciona la versión.
