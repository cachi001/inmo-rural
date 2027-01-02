# Cambios aprobados sobre R14-S6

## Alcance de los cambios ya acordados

Este registro conserva la precedencia de las decisiones aprobadas sobre la especificación original. Las propuestas P20 se describen en una sección aparte de la documentación vigente. Su presencia en una rama abierta no modifica por sí sola las decisiones que figuran aquí.

Para distinguir lo documentado en las actas de lo que se propone ahora, consultá [qué incluye cada versión](../docs/actualizacion/versiones.md). El catálogo se identifica por 5468e25.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

Aprobados por el usuario el 26 de diciembre de 2026. **Donde difieran de `Definitiva`, mandan estos.** Horas sin estimar.

| ID | Cambio | Alcance | Estado |
|---|---|---|---|
| M1 | Recorrido mínimo temprano: cargar, aprobar, copiar | Reordenar el backlog respetando dependencias | Aprobado |
| M2 | En R01 medir el método actual y la señal; mostrar maquetas | R01 y diseño | Aprobado |
| M3 | Señal débil: solo medir y decidir después | R01 | Aprobado |
| M4 | Compartir texto y enlace a WhatsApp u otra app, sin destinatario | RN24, D05-06, E04_06 y P08 | Aprobado |
| M5 | Decidir qué se reutiliza de la aplicación actual | Antes del roadmap | Decidido: construir de nuevo ([15](15_desarrollo_y_pruebas.md)) |
| M6 | RN08 como función en Python; ZEN fuera solo del piloto | Ver abajo | Aprobado |
| M7 | Probar ZEN con su librería de Python | Al reincorporar ZEN | Pospuesto |
| M8 | Seguridad P0 | S01, S03, S04, S06, S09 | Aprobado |
| M9 | Observabilidad propuesta | B85, B92 y envío de logs | Aprobado |
| M10 | Difundir campos, lotes y casas; departamento y local quedan en registro privado. Hasta el 28 de diciembre eran solo campos y lotes | RN09 y visión | Revisado y aprobado el 28 de diciembre de 2026 |
| M11 | La plataforma registra cada inmobiliaria con su primer usuario; los usuarios entran con una contraseña temporal que cambian en el primer ingreso, sin invitación por correo. En ese primer ingreso confirman su correo con un código antes de elegir la contraseña (aprobado el 28 de diciembre de 2026) | Alta y equipo (C-14); reemplaza el envío de invitación de [07](07_flujos_principales.md) | Aprobado el 27 de diciembre de 2026 |
| M12 | La inmobiliaria envía una solicitud de alta sin elegir contraseña; la plataforma la aprueba o la rechaza con motivo. Al aprobar se genera la contraseña temporal. Estados: pendiente, habilitada, suspendida y rechazada | Alta (C-14); necesita migración: las solicitudes van en su propia tabla y la agencia sigue con activa y suspendida; la pantalla muestra los cuatro estados (C-14, 2026-12-28). La plataforma también puede registrarla a mano (M11) | Aprobado el 27 de diciembre de 2026 |
| M13 | Perfiles de agencia dueño, vendedor y colaborador (asistente); reemplazan responsable, operador y soporte | [03](03_actores_y_roles.md), migración 0004 | Aprobado el 28 de diciembre de 2026 |
| M14 | La cuenta de administración se crea sola al arrancar | [infra](../infra/README.md) | Aprobado el 28 de diciembre de 2026 |
| M15 | Es un software para usar con inmobiliarias y datos reales: no depende de una autorización externa de piloto. Reemplaza lo que `Definitiva` diga sobre ensayo, autorización y aprobaciones de terceros | Todo el proyecto | Aprobado el 28 de diciembre de 2026 |
| M16 | El perfil que administra la inmobiliaria se llama encargado, no dueño (corrige el nombre de M13) | [03](03_actores_y_roles.md), migración 0005 | Aprobado el 28 de diciembre de 2026 |
| M17 | Mínimos para publicar: un campo exige hectáreas ofrecidas, una casa exige superficie cubierta y cada lote es una oferta con su fracción. Cierra D04-01, D04-03 y el mínimo de D04-02; el resto, en M18 | [RN08](05_reglas_de_negocio.md), C-07 | Aprobado el 28 de diciembre de 2026 |
| M18 | Cierra el resto de D04: ver abajo | RN19, ubicación, fotos, filtros y revisión; C-06, C-08, C-10, C-11 y C-15 | Aprobado el 28 de diciembre de 2026 |
| M19 | La edición suma uso actual, acceso, agua y mejoras, y cada oferta listada trae un resumen (tipo, nombre, zona, medida y precio), para mostrar las maquetas | Contrato de la API, migración 0006 | Aprobado el 28 de diciembre de 2026 |
| M20 | Aprueba las seis recomendaciones de D05: un enlace ya compartido de algo reservado dice «Reservada» sin ofrecerlo; liberar o retirar una reserva pide confirmación del responsable; se puede cerrar una venta o alquiler sin reserva, documentado; el QR no cambia y muestra la baja; la respuesta se revisa y se vuelve a consultar antes de copiar; el ensayo termina en preparar, copiar o cancelar | [D05](../Definitiva/09-Decisiones-pendientes.md); C-08, C-12, C-13, C-16 y C-19 | Aprobado el 28 de diciembre de 2026 |
| M21 | La ficha pública suma uso actual, acceso, agua, mejoras, WhatsApp y correo de la inmobiliaria, todos opcionales | Contrato de la API; C-16 | Aprobado el 29 de diciembre de 2026 |
| M22 | El resumen de cada oferta de la cartera suma el loteo y el número de lote, para distinguir lotes con el mismo número. La superficie de un lote se carga y se muestra en m² | Contrato de la API; C-15 | Aprobado el 29 de diciembre de 2026 |
| M23 | Cada tarea en segundo plano tiene su propio límite de intentos (`trabajo.tope`), que un reintento manual amplía sin reiniciar el contador. La revalidación del acceso empieza en modo sombra. La comparación de RN08 en sombra (B82) espera a que vuelva ZEN | Modelo de datos, migración 0016; C-20 | Aprobado el 29 de diciembre de 2026 por `m6` |
| M24 | Hay un catálogo público de todas las inmobiliarias (`E04_07`, `/propiedades` y la portada): excepción a separar por agencia, limitada a lo publicado y disponible de agencias activas, con las mismas columnas que el catálogo de cada una. Los nombres de las páginas propias no sirven como identificador de inmobiliaria | Contrato de la API, migración 0020; C-19b | Aprobado el 29 de diciembre de 2026 por `m1` |
| M25 | Cambia RN11: la ficha tiene un recorrido 3D (`E04_08`) que muestra el contorno de la revisión publicada solo si es exacta y tiene permiso vigente del propietario, y los lotes del mismo loteo con su estado y el precio de los disponibles. Nunca el punto privado; los lados se muestran como aproximados según el dibujo. Desde una ubicación aproximada no se difunde ningún contorno ni se nombran otros lotes | RN11, contrato de la API, migración 0021; C-19b | Aprobado el 30 de diciembre de 2026 |
| M26 | Cierra D12 sin motor externo: ver abajo | [RN08](05_reglas_de_negocio.md), C-07 y C-25; no cambia código | Aprobado el 29 de diciembre de 2026 por `m2` |
| M27 | El control de avisos en sitios externos pasa a tener pantalla: hasta dos canales por inmobiliaria con titular, suplente y plazo, y una baja con constancia escrita por canal. Antes era solo una planilla fuera del sistema (B60a, RN43). Sigue sin conectarse a portales. La guía y la planilla se conservan | E09_02, E09_04, E09_05 y E09_06, migración 0022; C-24a | Aprobado el 30 de diciembre de 2026 por `m2`; las horas de la pantalla no están en el plan |

## M18 en detalle

| Punto | Queda así |
|---|---|
| Casas (D04-02) | El terreno es un dato aparte y opcional. La casa se publica con precio total o «a consultar», nunca por hectárea |
| Precio (D04-04) | Un precio confirmado, con moneda y base, o «a consultar» elegido a propósito. Un precio vacío no vale como «a consultar» |
| Filtros (D04-05) | «Desde» y «hasta» incluyen el valor escrito, sin redondear. El mapa y la lista muestran lo mismo |
| Ubicación (D04-06) | El visitante ve una ubicación aproximada. La exacta necesita permiso del propietario, que registra el encargado y se puede retirar. Mostrar el punto exacto no incluye indicar cómo llegar |
| Fotos (D04-07) | Se puede publicar solo con texto. Si se revoca la portada, la foto deja de verse y la publicación sigue |
| Quién aprueba (D04-08) | El encargado aprueba cada versión. Mientras revisa un cambio, el enlace muestra la última aprobada; si hay un riesgo, se corta |

## M26 en detalle

| Punto | Queda así |
|---|---|
| Qué decide (D12-01) | RN08 solo dice si faltan los datos mínimos de un campo, una casa o un lote. No aprueba ni publica: lo hace el encargado |
| Con qué se prueba (D12-02) | Con los [18 casos](../Definitiva/laboratorio-zen/vigente-S6/). Son 9 (Z01 a Z09) repetidos para dos inmobiliarias. No se pide confirmación de terceros antes de cerrar C-25, por M15 (`m1`, 2026-12-30) |
| Resultados distintos (D12-03) | En el piloto hay una sola regla para todas las inmobiliarias. Un resultado distinto con los mismos datos es un error y frena el cambio |
| Si falla (D12-04) | No se puede enviar, aprobar, volver a mostrar ni abrir la vista previa hasta que se arregle. Ocultar, proteger, retirar y rechazar siguen disponibles. Se arregla volviendo a la versión anterior de la API |

No hay lotes de reglas por inmobiliaria: se acepta la versión de la API que lleva la función. Cuando vuelva ZEN, D12 se revisa.

## M6 en detalle

La función recibe `tipo`, `medidaApta` y `fraccionConfirmada`, y devuelve `decision` y `faltantes` como hoy: [esquemas y 18 casos](../Definitiva/laboratorio-zen/vigente-S6/). Si falla o devuelve algo incoherente, la acción dependiente responde 503.

Los laboratorios se conservan. Falta revisar, tarea por tarea, qué se posterga y qué igual hace falta:

| Afectado | A revisar |
|---|---|
| B75, B76, B77, B78 | Empaquetado, versiones por agencia, modelado y reversión |
| B81, B82 | Revalidación ante cambios de versión y modo sombra |
| PR20, PR30, PR32, PR33 | Pruebas que dependen del motor |
| D12 | Resuelto en M26 |
