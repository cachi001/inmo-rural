# Acta del ensayo (AC3)

Hecho entero, con las salvedades de «Cómo se hizo».

| Dato | Valor |
|---|---|
| Fecha | 2026-12-30 |
| Quién operó (perfil, no hace falta el nombre) | Un asistente de IA, con la sesión de un encargado de ensayo |
| ¿Había escrito la guía? | No |
| Versión ensayada (commit) | `d73c02a` |
| D07 usada | 24 horas corridas; una reserva pide la baja. Propuesta, sin acordar |

## Cómo se hizo

- El sistema se operó por sus pantallas, en el entorno local.
- La planilla de control y el registro manual se completaron con un programa, no a mano: **no se probó si son cómodas de llenar**.
- Las filas de la baja de `ac3-01` se anotaron en la planilla con el sistema ya detenido, no en el momento.
- El corte duró 26 segundos: no se probó la espera de hasta 30 minutos.
- Falta que lo repita una persona, como pide el [ensayo](README.md).

## Conciliación inicial

| Diferencias entre el inventario y el sistema | Las once coinciden en estado y precio. Además hay `campo-1` (publicada) y `casa-1` (borrador), de los datos de ensayo, que no están en el inventario |
|---|---|
| ¿`ac3-11` fuera del catálogo? | Sí |

## Tiempos

Hora local del 2026-12-30, aproximada al minuto. No miden cuánto tarda una persona.

| Paso | Inicio | Fin | Resultado |
|---|---|---|---|
| 1. Alta | 11:31 | 11:31 | 20 avisos anotados |
| 2. Cambio | 11:31 | 11:32 | `ac3-06` aprobado en USD 440.000 y sus dos avisos anotados |
| 3. Baja | 11:32 | 11:32 | «Portal» confirmada; «Redes» pendiente |
| 4. Cae el sistema (¿planilla antes de 30 minutos?) | 11:32 | 11:32 | El sitio mostró «502 Bad Gateway»; se pasó a la planilla enseguida |
| 5. Sin sistema | 11:32 | 11:32 | Cinco anotaciones en el registro manual |
| 6. Vuelta | 11:33 | 11:35 | La sesión siguió abierta. Primero las cuatro bajas y sus siete constancias, después el precio de `ac3-07` |
| 7. Comparar | 11:35 | 11:36 | Coincide |

## Avisos y bajas

| Referencia | Portal de ensayo | Redes de ensayo | ¿En el catálogo al final? |
|---|---|---|---|
| ac3-01 | Bajado, con constancia | **Pendiente** | No (reservada) |
| ac3-02 | Bajado, con constancia | Bajado, con constancia | No (reservada) |
| ac3-03 | Bajado, con constancia | Bajado, con constancia | No (vendida) |
| ac3-04 | Bajado, con constancia | Bajado, con constancia | No (oculta) |
| ac3-05 | Bajado, con constancia | **Pendiente** | No (retirada) |
| ac3-06 | Puesto, precio corregido | Puesto, precio corregido | Sí, USD 440.000 |
| ac3-07 | Puesto, precio corregido | Puesto, precio corregido | Sí, USD 72.000 |
| ac3-08 | Puesto | Puesto | Sí |
| ac3-09 | Puesto | Puesto | Sí |
| ac3-10 | Puesto | Puesto | Sí |
| ac3-11 | No se anuncia | No se anuncia | No (borrador) |

Titular Lucía Ferreyra, suplente Martín Sosa y 24 horas en los dos canales (nombres inventados).

## Lo que no quedó claro o falló

| Qué pasó | Qué se hizo |
|---|---|
| La planilla no tenía dónde anotar que un aviso se corrigió; se usó «Constancia», que después pisa la de la baja | Columna «Corregido el» y paso en la guía |
| La guía no decía que un cambio pide confirmar otra vez el permiso del propietario | Agregado |
| Al volver, el sistema pide motivo, fecha y respaldo de la venta, y la guía no decía anotarlos sin sistema | Agregado |
| La guía no decía que con el sistema caído tampoco anda el sitio público | Agregado |
| El plazo que muestra «Canales» corrió desde la carga y no desde el hecho | La guía ya lo avisaba |
| Una reserva no quedó cargada al primer intento, por un clic del asistente fuera del botón | Se repitió; no es del sistema |
| Una oculta figura en «Canales» como «No se ve» y en la lista como «Oculta» | Sin cambio: queda anotado |
| El menú de la cuenta muestra el nombre de Clerk y «Canales» el de la persona cargada | Sin cambio: es del entorno de ensayo |

## Resultado

- [x] Las once referencias y los dos canales verificados
- [x] Cada baja con titular, suplente, plazo y constancia, o pendiente
- [x] La vuelta no reactivó ninguna oferta
