# Backlog del MVP · Coevo Inmobiliarias R3

[Índice](../LEEME.md) · [Presupuesto editable](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Coevo-MVP-R3.xlsx) · [101 trabajos en CSV](Backlog-MVP-Coevo.csv) · [Calendario](Sprints-R3.csv) · [Adiciones](Incrementos-R3.csv) · [Especificaciones](../Especificacion-funcional/LEEME.md)

**Resultado para Romero.** Responder sobre campo, casa o loteo desde una oferta verificada, sin reconstruir la ficha. Poder corregir o retirar la oferta bajo carga y recuperar el trabajo pendiente sin repetir una acción comercial. Primero se resuelven los ocho críticos. El piloto mide doce respuestas y deja una decisión de continuidad.

## Presupuesto de decisión

| Alcance | Sprints | Semanas | Trabajos | Horas | Equipo USD | Entorno USD | Total USD |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Preparación | S01–S22 | 44 | 80 | 1.825 | 55.390,00 | 1.144,60 | 56.534,60 |
| Piloto Romero | S23 | 2 | 2 | 43 | 1.220,00 | 57,23 | 1.277,23 |
| Acumulado con piloto | S01–S23 | 46 | 82 | 1.868 | 56.610,00 | 1.201,83 | 57.811,83 |
| Adicional distribuido | S24–S29 | 12 | 12 | 411 | 12.620,00 | 1.106,04 | 13.726,04 |
| Acumulado con salida | S01–S29 | 58 | 94 | 2.279 | 69.230,00 | 2.307,87 | 71.537,87 |
| Adicional video | S21–S23 | 0 extra | 3 | 45 | 1.360,00 | 0,00 | 1.360,00 |
| Cuatro opciones | S30–S31 | 4 extra | 4 | 143 | 4.370,00 | 368,68 | 4.738,68 |
| Todo activado | S01–S31 | 62 | 101 | 2.467 | 74.960,00 | 2.676,55 | 77.636,55 |

**Cómo leerlo.** Los acumulados ya incluyen las filas anteriores del mismo recorrido. El piloto está incluido en la base. La fase distribuida se suma sólo tras B64 y D11. El video es independiente y cabe en S21–S23 si D09 se aprueba. S30 y S31 son ventanas condicionales que pueden omitirse. El máximo de la tabla supone todas las opciones, sin precios adicionales de los proveedores. Las semanas son relativas al inicio y suponen decisiones disponibles a tiempo.

- **Tiempo y equipo.** Cada sprint dura dos semanas y admite hasta 60 h de desarrollo y operaciones, 20 h de calidad y 16 h de producto. Se presupuesta trabajo efectivo a USD 35, 20 y 25 por hora, respectivamente. La base consume 1.192, 402 y 274 h por perfil. Un sprint con margen no implica una reducción automática de plazo si el siguiente depende de pruebas, observación o autorización.
- **Servicios.** S01–S02 usan recursos locales. S03–S23 estiman USD 124 al mes para ensayo y transición (24 + 100). Desde S24, USD 399,40 al mes para el conjunto distribuido incluido el ensayo (304,40 + 95). Cada sprint suma el valor mensual por 12 dividido por 26, redondeado a centavos. Las opciones de la misma ventana comparten un solo cargo. Si se habilita sólo una ventana, agregar USD 184,34 una vez. Son asignaciones económicas, el pago real puede ser anual.
- **Operación posterior.** La referencia histórica para dos cuentas es USD 399,40 de servicios y USD 660 de operación y soporte por mes, total USD 1.059,40. Incluye 16 h de operación y dos de atención por cuenta. No incluye guardia permanente. El soporte posterior queda fuera de la inversión por proyecto. Tampoco se suma de nuevo el costo del entorno ya imputado a una ventana.
- **Alcance de la estimación.** Tarifas del backlog R2 y supuestos de las secciones 10 y 11 del anexo original de arquitectura, previos a R3. Las horas adicionales son estimaciones de planificación por tarea. Faltan cotizaciones de proveedor, consumos excedentes, mapas, servicios opcionales, impuestos, disponibilidad de Romero y costos por demoras. No se agregó una reserva general. Reestimar con horas reales tras S04 y S13 y contratar sólo con demanda y región confirmadas.
- **Cambio respecto de R2.** B01–B82 mantienen su esfuerzo. La base anterior comprendía 70 trabajos, 1.544 h y USD 46.695 de equipo en 38 semanas. B83–B94 agregan 324 h y USD 9.915 en cuatro sprints. La base pasa a 82 trabajos y 46 semanas. Si se prorratea el mismo entorno a la referencia anterior, las ocho semanas extra agregan USD 228,92 de entorno. B95–B97 agregan otras 89 h y USD 2.705 de equipo al tramo distribuido. B98–B101 son opciones por USD 4.370 de equipo.

## Ruta y prioridades

```mermaid
flowchart TB
    C["S01–02 · Resolver los ocho críticos y verificar B09"] --> T["S03–09 · Servicios separados, ZEN, objetos y trabajos"]
    T --> P["S10–18 · Publicación, PostGIS, cupos y seguimiento"]
    P --> R["S19–21 · Carga, recuperación y regresión"]
    R --> V["S22 · Aceptar B59 y autorizar el piloto con D17"]
    V --> A["S23 · Romero compara 12 respuestas y decide en B64"]
    A -->|Continuar con D11| L["S24–27 · Medición, distribución y conmutación"]
    L --> G["S28–29 · B72, permiso D18, grupos y observación B74"]
    G -.-> H["S30 · D13 PgBouncer o D14 CDN"]
    G -.-> I["S31 · D15 contadores o D16 caché Redis"]
```

[Fuente editable](../ZEN/diagramas/Plan.mmd) · [Diagrama vectorial](../ZEN/diagramas/Plan.svg)

**P0** bloquea la salida del tramo al que pertenece. **P1** identifica trabajo comprometido para completar el alcance de ese tramo. **P2** sólo se ejecuta tras decisión expresa. Un P0 de producción no impide el piloto. En el estudio técnico la distribución figura como prioridad posterior al piloto. Aquí sus controles obligatorios se clasifican P0 dentro de producción. La ficha y la búsqueda de S12 son funcionalidad P1. Verificar su vigencia y rendimiento en S13 es P0.

**Orden de ejecución.** Las dependencias B identifican trabajos previos y las D identifican decisiones humanas. El orden del sprint prevalece sobre la numeración. Una dependencia dentro del sprint se completa antes del trabajo que la requiere. Trabajos sin vínculo directo pueden avanzar en paralelo si hay capacidad. Cada tarea tiene un único titular de costo. Las referencias cruzadas a módulos, reglas y pruebas no se suman.

**Equivalencia.** R2 S01–03 conserva posición. R2 S04–07 pasa a S05–08, S08–10 a S10–12, S11–16 a S14–19 y S17–19 a S21–23. El antiguo S20 se divide entre S24 y S25 para medir antes de desplegar. S21–24 pasa a S26–29. Los bloques S04, S09, S13 y S20 agrupan las 12 adiciones anteriores al piloto.

## Ocho críticos antes de ampliar

| Hallazgo | Tarea | Sprint | Acción | Comprobación |
| --- | --- | --- | --- | --- |
| H33 | B01 | S01 | Decidir las once referencias | El campo de 188 ha y cualquier dato contradictorio quedan ocultos hasta confirmación, incluso tras una carga incompleta. |
| H29 | B02 | S01 | Aislar las muestras | El paquete público excluye la geometría de ejemplo. Sin conexión jamás reaparece el catálogo de prueba. |
| H01 | B03 | S01 | Interpretar importes argentinos | Se rechazan formatos ambiguos antes de escribir. Los históricos dudosos se listan para cotejo individual. |
| H07 | B04 | S01 | Impedir cierres incompatibles | Dos cambios simultáneos sobre la misma versión dejan un único cierre y un conflicto visible. |
| H02 | B05 | S02 | Distinguir total y precio por hectárea | Sin superficie o moneda confirmada, el total queda pendiente. Un precio a consultar no se convierte en cero. |
| H05 | B06 | S02 | Bloquear fichas ocultas | Abrir una selección previa exige revalidarla. Si continúa oculta, el sistema bloquea el mensaje y el enlace comercial. |
| H06 | B07 | S02 | Frenar ofertas cerradas | Una ficha histórica permitida indica el estado y omite el importe privado. Quedan deshabilitadas las acciones de oferta. |
| H25 | B08 | S02 | Proteger el destino de llegada | Si no se puede aislar la escritura, se deshabilita la función y se prueba su inaccesibilidad. Reactivarla exige repetir el ensayo. |

B09 exige evidencia de B01 a B08 antes de pasar a B10. Repetirlos en B57 y B72. [Detalle de hallazgos](../Hallazgos-Coevo.csv).

## Calendario y costo por sprint

S01–S23 forman el recorrido base. S24–S29 dependen de la decisión de continuar. S30–S31 muestran ambas ventanas completas si se activaran. La tabla excluye video, incluido su permiso D09. Los controles de capacidad en Excel incluyen también las horas de video.

| Sprint | Semanas | Objetivo | Tareas sin video | Prioridad | Sprints previos y decisiones | Horas | Equipo USD | Entorno USD | Total USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S01 | 1 a 2 | Inventario, demos y cierres | B01, B02, B03, B04 | P0 × 4 | D01, D02 | 71 | 2.125,00 | 0,00 | 2.125,00 |
| S02 | 3 a 4 | Precio rural y vigencia | B05, B06, B07, B08, B09 | P0 × 5 | S01, D02 | 91 | 2.755,00 | 0,00 | 2.755,00 |
| S03 | 5 a 6 | Base técnica reproducible | B10, B11, B12, B13 | P0 × 3 · P1 × 1 | S02, D02, D03 | 89 | 2.695,00 | 57,23 | 2.752,23 |
| S04 | 7 a 8 | Entrega y capacidad | B83, B84, B85 | P0 × 3 | S03, D02 | 82 | 2.520,00 | 57,23 | 2.577,23 |
| S05 | 9 a 10 | Agencias y acceso | B14, B15, B16, B17 | P0 × 3 · P1 × 1 | S03, S04, D03 | 87 | 2.640,00 | 57,23 | 2.697,23 |
| S06 | 11 a 12 | Borrador comercial | B18, B19, B20, B21 | P1 × 4 | S02, S03, S05, D04 | 90 | 2.735,00 | 57,23 | 2.792,23 |
| S07 | 13 a 14 | Geografía y lotes | B22, B23, B24, B25 | P0 × 1 · P1 × 3 | S02, S03, S06, D04 | 87 | 2.645,00 | 57,23 | 2.702,23 |
| S08 | 15 a 16 | ZEN y publicación | B75, B76, B77, B78 | P0 × 4 | S03, S04, S05, S06, S07, D02, D04 | 84 | 2.550,00 | 57,23 | 2.607,23 |
| S09 | 17 a 18 | Objetos y trabajadores | B86, B87, B88 | P0 × 2 · P1 × 1 | S03, S04, S05, S06, D02, D04 | 80 | 2.450,00 | 57,23 | 2.507,23 |
| S10 | 19 a 20 | Fotos y revisión | B26, B27, B28 | P0 × 1 · P1 × 2 | S05, S06, S07, S08, S09, D04 | 84 | 2.550,00 | 57,23 | 2.607,23 |
| S11 | 21 a 22 | Publicación y disponibilidad | B29, B30, B31, B32 | P0 × 4 | S01, S02, S08, S09, S10, D04, D05 | 91 | 2.760,00 | 57,23 | 2.817,23 |
| S12 | 23 a 24 | Catálogo desde el celular | B33, B34, B35, B36 | P1 × 4 | S02, S05, S06, S07, S11, D05 | 87 | 2.640,00 | 57,23 | 2.697,23 |
| S13 | 25 a 26 | Lecturas y presión de carga | B89, B90, B91 | P0 × 3 | S04, S05, S12 | 80 | 2.450,00 | 57,23 | 2.507,23 |
| S14 | 27 a 28 | Respuesta por WhatsApp | B37, B38, B39, B40 | P0 × 1 · P1 × 3 | S02, S03, S09, S11, S12, S13, D05, D06 | 87 | 2.625,00 | 57,23 | 2.682,23 |
| S15 | 29 a 30 | Consultas y responsables | B41, B42, B43, B44 | P0 × 1 · P1 × 3 | S05, S06, S14, D06 | 86 | 2.600,00 | 57,23 | 2.657,23 |
| S16 | 31 a 32 | Coincidencias y novedades | B79, B80, B81, B82 | P0 × 2 · P1 × 2 | S08, S12, S15, D04, D06 | 84 | 2.550,00 | 57,23 | 2.607,23 |
| S17 | 33 a 34 | Coincidencias y avisos | B45, B46, B47, B48 | P0 × 1 · P1 × 3 | S09, S12, S14, S15, S16, D06 | 89 | 2.710,00 | 57,23 | 2.767,23 |
| S18 | 35 a 36 | Jornada y portales | B49, B50, B51, B52 | P1 × 4 | S11, S14, S15, S17, D07 | 85 | 2.575,00 | 57,23 | 2.632,23 |
| S19 | 37 a 38 | Conciliación y recuperación | B53, B54, B55 | P0 × 2 · P1 × 1 | S03, S04, S05, S09, S10, S11, S12, S13, S14, S15, S16, S17, D06, D08 | 83 | 2.525,00 | 57,23 | 2.582,23 |
| S20 | 39 a 40 | Recuperación integral | B92, B93, B94 | P0 × 3 | S04, S08, S09, S13, S16, S17, S19, D08 | 82 | 2.495,00 | 57,23 | 2.552,23 |
| S21 | 41 a 42 | Ensayo integral | B56, B57 | P0 × 1 · P1 × 1 | S01, S05, S11, S14, S16, S17, S18, S19, S20 | 54 | 1.630,00 | 57,23 | 1.687,23 |
| S22 | 43 a 44 | Versión candidata | B59, B60, B61 | P0 × 1 · P1 × 2 | S14, S16, S18, S20, S21, D07, D08, D12, D17 | 72 | 2.165,00 | 57,23 | 2.222,23 |
| S23 | 45 a 46 | Piloto con Romero | B63, B64 | P1 × 2 | S22, D10 | 43 | 1.220,00 | 57,23 | 1.277,23 |
| S24 | 47 a 48 | Medición y registros | B66, B95, B96 | P1 × 3 | S04, S13, S20, S23, D11 | 87 | 2.640,00 | 184,34 | 2.824,34 |
| S25 | 49 a 50 | Distribución y capacidad | B67, B97 | P0 × 2 | S24, D11 | 76 | 2.360,00 | 184,34 | 2.544,34 |
| S26 | 51 a 52 | Continuidad de datos | B68, B69 | P0 × 2 | S19, S25, D11 | 74 | 2.295,00 | 184,34 | 2.479,34 |
| S27 | 53 a 54 | Fallas y reversión | B70, B71 | P0 × 2 | S19, S21, S24, S25, S26 | 74 | 2.295,00 | 184,34 | 2.479,34 |
| S28 | 55 a 56 | Salida por grupos | B72, B73 | P0 × 2 | S27, D11, D18 | 74 | 2.295,00 | 184,34 | 2.479,34 |
| S29 | 57 a 58 | Observación operativa | B74 | P0 × 1 | S28, D11, D18 | 26 | 735,00 | 184,34 | 919,34 |
| S30 | 59 a 60 | Opciones de conexión y CDN | B98, B99 | P2 × 2 | S09, S24, S25, S29, D13, D14 | 66 | 2.015,00 | 184,34 | 2.199,34 |
| S31 | 61 a 62 | Opciones de Redis | B100, B101 | P2 × 2 | S13, S24, S29, D15, D16 | 77 | 2.355,00 | 184,34 | 2.539,34 |

### Opciones y piloto de video

| ID | Sprint | Decisión | Trabajo | Horas | Equipo USD | Requisitos B |
| --- | --- | --- | --- | --- | --- | --- |
| B58 | S21 | D09 | Ensayar un video vertical | 27 | 830,00 | B08, B27, B33, B38 |
| B62 | S22 | D09 | Verificar el ensayo opcional | 10 | 300,00 | B58, B59 |
| B65 | S23 | D09 | Medir la pieza de prueba | 8 | 230,00 | B61, B62 |
| B98 | S30 | D13 | Evaluar y habilitar PgBouncer si hay presión | 36 | 1.100,00 | B74, B95, B97 |
| B99 | S30 | D14 | Distribuir recursos públicos inmutables por CDN | 30 | 915,00 | B74, B86 |
| B100 | S31 | D15 | Coordinar límites de carga con Redis | 33 | 1.005,00 | B74, B91, B95 |
| B101 | S31 | D16 | Activar una caché sólo en el caso aprobado | 44 | 1.350,00 | B74, B95 |

B98 y B99 son independientes. También lo son B100 y B101. Si S30 se omite, S31 puede comenzar tras S29 y las decisiones aplicables. La planilla permite comparar combinaciones de ambas ventanas. La activación del video incorpora los tres trabajos de la prueba.

## Épicas y alcance por módulo

| Épica | Objetivo | Terminado cuando | Base h | Equipo base USD | Distribuida h | Video h | Opciones h |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [ET](../Especificacion-funcional/modulos/ET.md) · Plataforma y validación | Conseguir un entorno recuperable y una decisión de lanzamiento respaldada por pruebas. | Se demuestra recuperación y se documenta la autorización del tramo correspondiente. Validar la versión de políticas y la reversión. | 564 | 17.170,00 | 411 | 0 | 113 |
| [E01](../Especificacion-funcional/modulos/E01.md) · Acceso por inmobiliaria | Permitir que cada equipo trabaje sólo con su cartera y su marca. | Revocar acceso y repetir el caso con una referencia igual en otra agencia. | 99 | 2.950,00 | 0 | 0 | 0 |
| [E02](../Especificacion-funcional/modulos/E02.md) · Inventario y publicación | Mantener una fuente confirmada para cada negocio. | Modificar un borrador mientras la ficha autorizada sigue intacta y retirarla sin dejar una oferta activa. RN08 explica faltantes por tipo. | 263 | 7.925,00 | 0 | 0 | 0 |
| [E03](../Especificacion-funcional/modulos/E03.md) · Ubicación y loteos | Ubicar campo, casa y lote con el nivel de detalle permitido. | Diferenciar parcela, acceso y área ofrecida sin revelar el punto privado. | 104 | 3.175,00 | 0 | 0 | 0 |
| [E04](../Especificacion-funcional/modulos/E04.md) · Catálogo y respuesta comercial | Resolver una consulta móvil sin reconstruir la ficha. | Buscar, abrir, preparar texto y frenar un envío obsoleto al cambiar el estado desde otro dispositivo. | 265 | 7.980,00 | 0 | 0 | 0 |
| [E05](../Especificacion-funcional/modulos/E05.md) · Disponibilidad y operaciones | Impedir negocios incompatibles y conservar el historial. | Resolver dos reservas simultáneas y reofertar tras un cierre sin alterar sus cifras. | 94 | 2.875,00 | 0 | 0 | 0 |
| [E06](../Especificacion-funcional/modulos/E06.md) · Interesados y seguimiento | Asignar cada pedido y ofrecer sólo opciones explicables. | Justificar una sugerencia, confirmar un aviso y respetar la baja sin nuevas notificaciones. RN31 y RN33 explican cada opción sin repetir avisos. | 210 | 6.370,00 | 0 | 0 | 0 |
| [E07](../Especificacion-funcional/modulos/E07.md) · Contenido y archivos | Difundir material autorizado sin arrastrar precios anteriores. | Revocar fotos y cortar el acceso. La plantilla optativa tiene aceptación separada. | 106 | 3.255,00 | 0 | 45 | 30 |
| [E08](../Especificacion-funcional/modulos/E08.md) · Panel de control | Ver qué falta atender y entender qué se cerró en el período. | Navegar a pedidos y cierres incompletos y conservar el registro de una venta tras reofertar. | 49 | 1.495,00 | 0 | 0 | 0 |
| [E09](../Especificacion-funcional/modulos/E09.md) · Operación e integraciones | Trasladar búsquedas y controlar los avisos de cada portal con asistencia. | Repetir la conciliación sin duplicados y acreditar por separado las bajas externas. | 114 | 3.415,00 | 0 | 0 | 0 |

ET concentra costos transversales. Las [50 reglas](../ZEN/Matriz-reglas.md) indican responsable y casos de prueba. Se conservan las [44 historias de origen](../Especificacion-funcional/Historias.csv), incluidos los diferidos. Los habilitadores técnicos son propuestas de ingeniería y no se atribuyen a entrevistas.

## Decisiones y dependencias externas

| ID | Primera necesidad | Responsable | Confirmar | Si falta | Afecta directamente |
| --- | --- | --- | --- | --- | --- |
| D01 | S01 | Producto y Romero | Vigencia de cada referencia, formato monetario, reservas, permisos de cierre y cambio de operación. | Ocultar referencias dudosas. Detener la regla sin acuerdo. | B01, B03, B04 |
| D02 | S01 | Responsable técnico | Entorno aislado, copia sintética, muestra geográfica, restauración y autorización técnica de cambios sensibles. | Trabajar sólo con pruebas locales permitidas. | B02, B08, B10, B12, B83, B84, B85, B75, B86 |
| D03 | S03 | Romero y Coevo | Roles y permisos aprobados, marca, canal, agencia de ensayo, configuración de Clerk y autorización de implementación de acceso. | No abrir el panel sin atribuciones verificadas. | B13, B14, B15, B16 |
| D04 | S06 | Romero y producto | Campos mínimos por tipo, superficie comparable, moneda, límites, derechos de fotos, precisión pública y quién aprueba. | Mantener el borrador privado. | B18, B20, B22, B23, B24, B25, B77, B86, B88, B28, B29, B79 |
| D05 | S11 | Responsable comercial | Qué se ve al reservar, cuándo liberar, cierres directos admitidos, impresión y texto de respuesta por estado. | Suspender las acciones dudosas. No exponer montos. | B30, B31, B32, B33, B36, B37 |
| D06 | S14 | Romero y Coevo | Muestra anonimizada, permisos, conservación, duplicados, reingresos y rebajas que justifican revisión. | No cargar contactos reales ni activar avisos. | B40, B41, B42, B44, B79, B80, B47, B53 |
| D07 | S18 | Operación de Coevo | Canales utilizados, acceso autorizado, responsable, comprobante y plazo de revisión por portal. | Dejar la tarea pendiente por canal. | B51, B52, B60 |
| D08 | S19 | Responsable del servicio | Acordar recuperación de base y objetos, política de copias, retención, soporte y criterio de reversión para el ensayo. La autorización final se registra en D17. | No restaurar datos fuera del entorno autorizado ni dar por cumplidas las metas. | B54, B55, B94, B59, B61 |
| D09 | S21 | Agencia y editor | Derechos y autorización para ensayar una plantilla vertical. | Quitar las tres tareas P2 sin mover la fecha base. | B58, B62, B65 |
| D10 | S23 | Producto y Romero | Doce casos, disponibilidad del equipo, comparación, costo de asistencia y condiciones de pago. | Extender el piloto si faltan observaciones. | B63, B64 |
| D11 | S24 | Titular del servicio | Autorizar el estudio y definir demanda, validación con otras agencias, presupuesto, proveedor y guardia por etapa. Registrar el permiso de tráfico por separado en D18. | Sin alcance aprobado, no contratar ni iniciar la fase distribuida. | B66, B95, B96, B67, B97, B68, B69, B72, B73, B74 |
| D12 | S22 | Producto, Romero y técnica | Designar responsables y aprobar el lote de políticas, la evidencia exigida por agencia, el paso a modo activo y la reversión. | Evaluación de ensayo sin efectos. No activar el lote ni iniciar el piloto sin conformidad documentada. | B59 |
| D13 | S30 | Plataforma y datos | B95 y B70 demuestran presión persistente del pool. Aprobar costo, compatibilidad y prueba por agencia. | Mantener límites del cliente y acceso directo al líder. | B98 |
| D14 | S30 | Plataforma y producto | Acreditar presión de transferencia, costos y lista de recursos públicos inmutables. | Conservar el origen. No distribuir fichas ni archivos revocables por caché pública. | B99 |
| D15 | S31 | Plataforma y producto | Acreditar necesidad de coordinación entre réplicas, funciones elegibles, presupuesto y política de caída. | Mantener cupos locales conservadores o pausar la tarea costosa. | B100 |
| D16 | S31 | Plataforma, datos y producto | Exigir evidencia comparativa del caso elegido y costo neto favorable. Propuesta de al menos 20 % de mejora en p95 o CPU por consulta sin regresión material del otro indicador. | Conservar SQL directo. El ensayo sintético actual de mapa no habilita esta opción. | B101 |
| D17 | S22 | Romero y titular del servicio | Después de B59, adjuntar aceptación de versión, evidencias de D08 y D12 y permiso escrito para el piloto acotado. | No iniciar la prueba real. Mantener sólo ensayos controlados. | B61 |
| D18 | S28 | Titular del servicio y operaciones | Después de B72, registrar conformidad con recuperación, costos, guardia, grupo inicial y plan de retorno. | No trasladar tráfico ni ampliar el grupo. | B73, B74 |

D08 fija las condiciones de recuperación. D17 aprueba la ejecución con Romero una vez obtenidas las evidencias. D11 habilita el trabajo distribuido y D18 el tráfico. D04, D06 y D12 siguen abiertos. D13 a D16 son independientes. Registrar la resolución y su soporte en [Decisiones-R3.csv](Decisiones-R3.csv).

## Requisitos de aceptación del producto

| Requisito | Alcance | Aceptación | Tareas |
| --- | --- | --- | --- |
| A01 · Aislar las inmobiliarias | Invitar a un miembro, resolver la agencia y permitir únicamente las acciones autorizadas. El visitante sólo accede a la vista pública. | Usar la misma referencia en dos agencias de ensayo. Una cuenta revocada pierde el acceso. Ninguna consulta, descarga o cambio cruza agencias. | B13, B14, B15, B16, B17, B76, B91, B54, B55, B94, B57, B98 |
| A02 · Validar la cartera inicial | Conciliar las once referencias del proyecto con Romero. Confirmar propietario o fuente, vigencia, permiso de difusión y datos aptos para publicar. | Toda referencia queda validada u oculta. Las rutas y los datos de demostración quedan fuera de la publicación real, también ante un error de conexión. | B01, B02, B18, B29, B56, B57, B61 |
| A03 · Cargar y revisar una oferta | Ingresar datos a mano o aprovechar un texto. Separar lo detectado de lo confirmado. Registrar tipo, operación, zona, precio, moneda, unidad, medidas y financiación informada. | Un precio ambiguo queda pendiente. Si se marca «a consultar», la ficha lo indica. Dos operadores que editan la misma versión reciben un aviso de conflicto. | B05, B18, B19, B20, B21, B25, B77, B28, B57 |
| A04 · Ubicar sin revelar el acceso | Guardar por separado zona pública, punto privado, entrada confirmada y contorno. Permitir corrección manual si falla la búsqueda geográfica. | Al elegir zona aproximada, la web, las descargas y el mensaje omiten el punto privado. Confirmar el contorno no modifica la entrada. Sin acceso confirmado no se ofrece navegación exacta. | B08, B22, B23, B24, B25, B57 |
| A05 · Preparar material autorizado | Seleccionar fotos, ordenar la portada y revisar qué se mostrará. Vincular cada pieza con la oferta publicada que le dio origen. | Un archivo privado queda fuera de la ficha y sus descargas públicas. Un cambio de precio invalida el borrador de una pieza con el precio anterior. | B08, B86, B88, B26, B27, B54, B94, B57, B99 |
| A06 · Autorizar la publicación | Mostrar una vista previa y registrar fecha, persona y versión aprobada. La agencia define quién puede aprobar. Un borrador nunca reemplaza al contenido vigente. | El visitante ve sólo la versión confirmada. Una edición pendiente no modifica lo compartido. Al retirar la oferta, el enlace viejo deja de ofrecerla. | B06, B21, B77, B78, B28, B29, B32, B82, B57 |
| A07 · Encontrar desde el mapa o la lista | Buscar por zona, tipo, operación, superficie y presupuesto. Aplicar la misma comparación en la web y en los avisos a interesados. Mantener la lista si falla el mapa. | Un campo de 50 ha a USD 2.000/ha queda fuera de un tope total de USD 5.000. Con USD 100.000 entra si los demás filtros coinciden. | B05, B20, B34, B35, B90, B91, B39, B79, B45, B55, B57, B63, B95, B101 |
| A08 · Abrir una ficha de marca | Compartir una dirección estable por oferta. Mostrar estado, precio y unidad, medidas, fotos, financiación comunicada y ubicación permitida. El comprador consulta con la referencia incluida. | La dirección abre desde un teléfono sin cuenta. Una baja no redirige a otra oferta. Si ya hay material impreso con QR, apunta a la misma referencia y respeta el retiro. | B32, B33, B36, B89, B39, B57, B63, B95 |
| A09 · Preparar la respuesta en WhatsApp | Armar texto y enlace con la versión vigente. Antes de abrir el canal, volver a consultar disponibilidad. Revisar destinatario y texto. Permitir copiar para otros canales. | Reservar desde otro dispositivo mientras se redacta. El sistema frena la oferta anterior antes de salir a WhatsApp. Cancelar en el canal no marca entrega ni aviso realizado. | B06, B07, B37, B38, B39, B55, B57, B61, B63 |
| A10 · Reservar, cerrar y volver a ofrecer | Guardar reserva, liberación, venta o alquiler con autor y fecha. Mantener el importe de cierre privado y separado del precio público. Reabrir con historial. | Dos cambios simultáneos no se pisan. Al cerrar por USD 12.500,00 se conserva ese monto exacto. El nuevo alquiler no borra la venta ni cambia el enlace anterior a una oferta distinta. | B03, B04, B30, B31, B54, B57 |
| A11 · Registrar un pedido y su responsable | Anotar persona, canal de entrada, operación pedida, tipo, zona, tamaño, presupuesto con base y autorización para volver a contactar. Asignar responsable y próxima acción. | Un pedido de alquiler no se interpreta como compra. La baja excluye a la persona de la lista activa y detiene los avisos. Acordar el tratamiento de su historial. El equipo puede identificar qué sigue pendiente y quién debe actuar. | B41, B42, B43, B44, B57, B64 |
| A12 · Explicar coincidencias y evitar repeticiones | Ofrecer sólo inmuebles elegibles. Mostrar el motivo de la sugerencia, cuándo se avisó y quién lo marcó. Separar las opciones sin precio comparable. | Una ficha oculta no se sugiere. La misma versión marcada no vuelve a aparecer. Una rebaja queda para revisión humana según el criterio acordado con Romero. | B05, B06, B79, B80, B81, B82, B45, B46, B47, B48, B93, B57, B64 |
| A13 · Revisar la jornada | Mostrar pedidos pendientes, actividad reciente y cierres sin importe. Distinguir actividad, estado actual y hechos históricos. Cada cifra permite volver a su registro. | Al reofrecer un inmueble, la operación anterior permanece en su período. Una venta sin monto sigue identificada como incompleta y jamás se interpreta como venta por cero. | B31, B49, B50, B57, B64 |
| A14 · Controlar la planilla y los portales | Realizar una única conciliación asistida de la planilla. Registrar por portal la referencia externa, el enlace, el encargado y si debe actualizarse o retirarse. | Repetir la carga de prueba sin duplicar pedidos. Una baja queda pendiente por canal hasta verificar la URL. Si no hay confirmación, se informa la tarea abierta. | B40, B51, B52, B53, B93, B56, B57, B60, B61, B64 |
| A15 · Probar un video con datos de la ficha | En el piloto, generar un formato vertical con fotos permitidas, precio con unidad y referencia. Previsualizar y descargar para revisión humana. Desactivar el ensayo si compromete la operación. | Comparar el tiempo y las correcciones contra la tarea habitual. Cambiar precio o estado exige revisar la pieza antes de exportar. La prueba no mueve el punto de llegada. | B58, B62, B65 |

## Detalle de los 101 trabajos

Las horas por perfil aparecen en el orden desarrollo, calidad y producto. Cada importe de tarea es sólo equipo. La línea de sprint agrega el entorno una vez. Los códigos HU, RN, A, H y PR refieren a historias, reglas, requisitos de aceptación, hallazgos y pruebas. La referencia API identifica operaciones que permiten observar el comportamiento. Un trabajo de plataforma puede probarse sin crear un endpoint.

### S01 · Inventario, demos y cierres

**MVP · Semanas 1 a 2** · 71 h (42 / 14 / 15) · USD 2.125,00 de equipo y USD 0,00 de entorno · **USD 2.125,00**.

**Objetivo.** Cuatro críticos probados. Ninguna referencia dudosa sale al público. **Infraestructura y verificación.** Validar cartera, entorno de muestras, importes y transiciones críticas.

**Sprints previos directos** — · **Decisiones** D01, D02 · **Prioridad** P0 × 4.

#### B01 · Decidir las once referencias

**P0 · E02 · Asistida · MVP** · 17 h (6 / 2 / 9) · USD 475,00.

Como responsable de Romero quiero revisar la cartera inicial para publicar sólo ofertas autorizadas.

- **Requiere** D01.
- **Aceptación 1.** Las once referencias tienen fuente, fecha, responsable, vigencia, precio y permiso o motivo de bloqueo.
- **Aceptación 2.** El campo de 188 ha y cualquier dato contradictorio quedan ocultos hasta confirmación, incluso tras una carga incompleta.
- **Trazabilidad** RN03, RN15, RN16 · A02 · H33, H34, H35 · API E02_09, E02_10, E02_12.
- **Origen** R2 S01 con el esfuerzo original.

#### B02 · Aislar las muestras

**P0 · E04 · Técnica · MVP** · 10 h (6 / 3 / 1) · USD 295,00.

Como agencia quiero separar la demostración para que nadie consulte inventario ficticio.

- **Requiere** D02.
- **Aceptación 1.** En una compilación pública, /romero/lote y /romero/muestra responden 404 con y sin base.
- **Aceptación 2.** El paquete público excluye la geometría de ejemplo. Sin conexión jamás reaparece el catálogo de prueba.
- **Trazabilidad** RN06, RN16, RN37 · A02 · H29, H32 · API E04_01, E04_02.
- **Origen** R2 S01 con el esfuerzo original.

#### B03 · Interpretar importes argentinos

**P0 · E05 · Historia · MVP** · 18 h (12 / 4 / 2) · USD 550,00.

Como vendedor quiero ver el importe interpretado antes de guardar para evitar alterar el valor de una venta.

- **Requiere** D01.
- **Aceptación 1.** USD 12.500,00 se lee igual en el detalle y en el resumen autorizado después de recargar.
- **Aceptación 2.** Se rechazan formatos ambiguos antes de escribir. Los históricos dudosos se listan para cotejo individual.
- **Trazabilidad** HU25 · RN26, RN27 · A10 · H01 · API E05_04, E05_07.
- **Origen** R2 S01 con el esfuerzo original.

#### B04 · Impedir cierres incompatibles

**P0 · E05 · Historia · MVP** · 26 h (18 / 5 / 3) · USD 805,00.

Como operador quiero que la operación limite los cambios de estado para preservar cada negocio.

- **Requiere** D01.
- **Aceptación 1.** Una venta cerrada rechaza el cambio directo a alquiler. Una oferta nueva no hereda reservas.
- **Aceptación 2.** Dos cambios simultáneos sobre la misma versión dejan un único cierre y un conflicto visible.
- **Trazabilidad** HU24, HU26 · RN25, RN26 · A10 · H07, H19 · API E05_02, E05_04, E05_08.
- **Origen** R2 S01 con el esfuerzo original.

### S02 · Precio rural y vigencia

**MVP · Semanas 3 a 4** · 91 h (58 / 20 / 13) · USD 2.755,00 de equipo y USD 0,00 de entorno · **USD 2.755,00**.

**Objetivo.** Ocho críticos con evidencia o contención demostrada. Autorizar el siguiente tramo. **Infraestructura y verificación.** Cerrar ocho críticos con B09 antes de ampliar el sistema.

**Sprints previos directos** S01 · **Decisiones** D02 · **Prioridad** P0 × 5.

#### B05 · Distinguir total y precio por hectárea

**P0 · E02 · Historia · MVP** · 24 h (16 / 5 / 3) · USD 735,00.

Como asesor quiero comparar el presupuesto en la unidad pedida para descartar ofertas fuera de rango.

- **Requiere** B03.
- **Aceptación 1.** 50 ha a USD 2.000/ha equivalen a USD 100.000. Tanto el buscador como el cruce rechazan un tope total de USD 5.000.
- **Aceptación 2.** Sin superficie o moneda confirmada, el total queda pendiente. Un precio a consultar no se convierte en cero.
- **Trazabilidad** HU20, HU31 · RN19, RN32 · A03, A07, A12 · H02, H03 · API E02_08, E04_01, E06_09.
- **Origen** R2 S02 con el esfuerzo original.

#### B06 · Bloquear fichas ocultas

**P0 · E02 · Historia · MVP** · 16 h (10 / 4 / 2) · USD 480,00.

Como editor quiero que ocultar una oferta corte su difusión desde cualquier pantalla.

- **Requiere** B01, B04.
- **Aceptación 1.** Tras ocultarla, desaparece de Propiedades para envío, Mandar y sugerencias a interesados. Sigue en administración.
- **Aceptación 2.** Abrir una selección previa exige revalidarla. Si continúa oculta, el sistema bloquea el mensaje y el enlace comercial.
- **Trazabilidad** HU12, HU22 · RN15, RN16, RN22, RN23 · A06, A09, A12 · H05 · API E02_13, E04_06.
- **Origen** R2 S02 con el esfuerzo original.

#### B07 · Frenar ofertas cerradas

**P0 · E04 · Historia · MVP** · 16 h (10 / 4 / 2) · USD 480,00.

Como vendedor quiero conocer el estado antes de enviar para evitar ofrecer algo ya cerrado.

- **Requiere** B06.
- **Aceptación 1.** La reserva, venta o alquiler interrumpe la preparación comercial en mapa, lista y vista previa.
- **Aceptación 2.** Una ficha histórica permitida indica el estado y omite el importe privado. Quedan deshabilitadas las acciones de oferta.
- **Trazabilidad** HU21, HU22 · RN22, RN23 · A09 · H06 · API E04_02, E04_06.
- **Origen** R2 S02 con el esfuerzo original.

#### B08 · Proteger el destino de llegada

**P0 · E03 · Historia · MVP** · 17 h (12 / 3 / 2) · USD 530,00.

Como editor quiero trabajar sobre un contorno sin desplazar el acceso que recibe el comprador.

- **Requiere** D02.
- **Aceptación 1.** Con puntos distintos, editar el contorno deja intactos el destino y su enlace público.
- **Aceptación 2.** Si no se puede aislar la escritura, se deshabilita la función y se prueba su inaccesibilidad. Reactivarla exige repetir el ensayo.
- **Trazabilidad** HU37, HU38 · RN38, RN39 · A04, A05 · H25 · API E03_02, E03_03, E07_08.
- **Origen** R2 S02 con el esfuerzo original.

#### B09 · Aceptar la contención inicial

**P0 · ET · Validación · MVP** · 18 h (10 / 4 / 4) · USD 530,00.

Como responsable de calidad quiero evidencias de los ocho críticos antes de ampliar el sistema.

- **Requiere** B01, B02, B03, B04, B05, B06, B07, B08.
- **Aceptación 1.** La matriz contiene versión, entrada, resultado y evidencia por hallazgo. Se repiten los ocho escenarios sobre datos de prueba.
- **Aceptación 2.** Un fallo abierto bloquea el avance a la versión siguiente. La contención sólo vale si la ruta afectada queda inaccesible.
- **Trazabilidad** RN47 · H47 · API Validación transversal u operación.
- **Origen** R2 S02 con el esfuerzo original.

### S03 · Base técnica reproducible

**MVP · Semanas 5 a 6** · 89 h (56 / 18 / 15) · USD 2.695,00 de equipo y USD 57,23 de entorno · **USD 2.752,23**.

**Objetivo.** Una lectura atraviesa el proxy y la API en un entorno Docker reconstruible. **Infraestructura y verificación.** Separar proxy, web, API y datos. Comprobar PostgreSQL y PostGIS.

**Sprints previos directos** S02 · **Decisiones** D02, D03 · **Prioridad** P0 × 3 · P1 × 1.

#### B10 · Arrancar los servicios en Docker

**P0 · ET · Técnica · MVP** · 27 h (20 / 5 / 2) · USD 850,00.

Como desarrollador quiero levantar la aplicación desde cero para reproducir un fallo de forma aislada.

- **Requiere** B09, D02.
- **Aceptación 1.** En un entorno limpio arrancan NGINX, web, API y PostgreSQL con PostGIS. La guía explica cómo preparar datos sintéticos.
- **Aceptación 2.** Al reiniciar la API los datos persisten. Las pruebas distinguen servicio iniciado de servicio listo y no exponen la base al navegador.
- **Trazabilidad** RN46 · H45, H46 · API Validación transversal u operación.
- **Origen** R2 S03 con el esfuerzo original.

#### B11 · Separar la API del frontend

**P0 · ET · Técnica · MVP** · 26 h (18 / 6 / 2) · USD 800,00.

Como equipo técnico quiero un contrato versionado para evolucionar web y backend de forma independiente.

- **Requiere** B10.
- **Aceptación 1.** Una lectura de prueba recorre NGINX, Next.js y la API por rutas diferenciadas. Se comprueban respuesta válida y error conocido.
- **Aceptación 2.** La web no requiere acceso directo a la base. Si la API no responde, muestra indisponibilidad sin datos simulados.
- **Trazabilidad** RN46, RN47 · H42 · API Validación transversal u operación.
- **Origen** R2 S03 con el esfuerzo original.

#### B12 · Ensayar el esquema de datos

**P0 · ET · Técnica · MVP** · 24 h (16 / 5 / 3) · USD 735,00.

Como operador técnico quiero migraciones repetibles para poder reconstruir una instalación de prueba.

- **Requiere** B10, D02.
- **Aceptación 1.** Sobre una base limpia se verifican la extensión espacial, referencias por agencia, versiones y relación inmueble-oferta.
- **Aceptación 2.** Una segunda ejecución no duplica registros. Ante una migración interrumpida se recupera el estado comprobado y se concilian recuentos.
- **Trazabilidad** RN46, RN48 · H41 · API Validación transversal u operación.
- **Origen** R2 S03 con el esfuerzo original.

#### B13 · Acordar roles y casos de referencia

**P1 · E01 · Validación · MVP** · 12 h (2 / 2 / 8) · USD 310,00.

Como responsable de agencia quiero distribuir atribuciones para saber quién prepara, autoriza, cierra y retira.

- **Requiere** B09, D03.
- **Aceptación 1.** Romero y Coevo revisan una matriz de acciones por rol. Las decisiones sin resolver siguen denegadas.
- **Aceptación 2.** Quedan tres ejemplos anonimizados de campo, casa y lote, el circuito actual y las personas que validarán las pruebas.
- **Trazabilidad** HU03, HU05 · RN03, RN04, RN05, RN06 · A01 · H44 · API E01_01, E01_13.
- **Origen** R2 S03 con el esfuerzo original.

### S04 · Entrega y capacidad

**MVP · Semanas 7 a 8** · 82 h (56 / 18 / 8) · USD 2.520,00 de equipo y USD 57,23 de entorno · **USD 2.577,23**.

**Objetivo.** Imágenes con retorno probado, conexiones acotadas y trazas de ensayo. **Infraestructura y verificación.** CI/CD, telemetría OpenTelemetry y cupos de conexión por servicio.

**Sprints previos directos** S03 · **Decisiones** D02 · **Prioridad** P0 × 3.

#### B83 · Automatizar entregas y reversión

**P0 · ET · Habilitador · MVP** · 28 h (20 / 6 / 2) · USD 870,00.

Como responsable de entrega quiero promover la misma imagen comprobada entre entornos.

- **Requiere** B10, B11, B12, D02.
- **Aceptación 1.** En CI/CD validar contrato, migración compatible, pruebas y versión de imagen de web, API y trabajador. Tras B75, comprobar también el lote JDM.
- **Aceptación 2.** Una versión deliberadamente defectuosa no recibe tráfico. Volver a la versión sana y comprobar una lectura y una escritura de ensayo.
- **Trazabilidad** RN46, RN47, RN48 · PR33 · API ET_01.
- **Incremento R3.** B10 arranca Docker. Aquí se automatizan la promoción, las pruebas y el retorno.

#### B84 · Limitar conexiones y separar capacidad

**P0 · ET · Habilitador · MVP** · 27 h (18 / 6 / 3) · USD 825,00.

Como operador quiero preservar bajas y escrituras cuando se saturan las búsquedas.

- **Requiere** B11, B12, D02.
- **Aceptación 1.** Documentar conexiones máximas al pico de réplicas, incluidas las de transición, reserva de administración y cupos de lectura, escrituras y trabajos.
- **Aceptación 2.** Agotar el cupo de lectura. La cola tiene límite y plazo. Rechazar exceso sin agotar la reserva de escritura. Medir la espera de conexión.
- **Trazabilidad** RN46, RN47, RN48 · PR34, PR43 · API E04_01, ET_01.
- **Incremento R3.** Amplía la separación de API de B11 con presupuesto de conexiones. No instala PgBouncer.

#### B85 · Instrumentar rutas y estado de las réplicas

**P0 · ET · Habilitador · MVP** · 27 h (18 / 6 / 3) · USD 825,00.

Como equipo de soporte quiero localizar la etapa que origina una demora o un error.

- **Requiere** B11, B83, D02.
- **Aceptación 1.** OpenTelemetry correlaciona petición, SQL y trabajo por identificador opaco sin registrar teléfono, token, mensaje o coordenada privada. Separar vida y disponibilidad.
- **Aceptación 2.** Desconectar el exportador. Las operaciones independientes continúan, los búferes tienen límite y una réplica incapaz de usar SQL sale del tráfico que lo requiera.
- **Trazabilidad** RN46, RN47 · PR35 · API ET_01, E04_02.
- **Incremento R3.** B55 ensaya fallas. Aquí se implementa la instrumentación que permite observarlas.

### S05 · Agencias y acceso

**MVP · Semanas 9 a 10** · 87 h (56 / 19 / 12) · USD 2.640,00 de equipo y USD 57,23 de entorno · **USD 2.697,23**.

**Objetivo.** Dos agencias ensayan la misma referencia sin compartir datos. **Infraestructura y verificación.** Probar Clerk, membresía y aislamiento al reutilizar conexiones.

**Sprints previos directos** S03, S04 · **Decisiones** D03 · **Prioridad** P0 × 3 · P1 × 1.

#### B14 · Configurar dos agencias de ensayo

**P1 · E01 · Asistida · MVP** · 20 h (12 / 4 / 4) · USD 600,00.

Como operador de Coevo quiero dar de alta agencias y sus marcas para preparar el piloto.

- **Requiere** B12, B13, B84, D03.
- **Aceptación 1.** Cada agencia tiene identificador, dirección propia, nombre y canal de contacto confirmados. Se acepta igual referencia en agencias diferentes.
- **Aceptación 2.** Una dirección de agencia repetida se rechaza. Repetir la carga no mezcla cartera, contacto ni identidad visual.
- **Trazabilidad** HU05 · RN04, RN06 · A01 · H43 · API E01_02, E01_04, E01_05.
- **Origen** R2 S04 con el esfuerzo original.

#### B15 · Entrar al panel con Clerk

**P0 · E01 · Historia · MVP** · 29 h (20 / 6 / 3) · USD 895,00.

Como miembro invitado quiero iniciar sesión para trabajar únicamente con una membresía vigente.

- **Requiere** B11, B14, D03.
- **Aceptación 1.** Con sesión verificable y membresía activa se abre el panel de la agencia asignada. El catálogo público sigue sin pedir cuenta.
- **Aceptación 2.** Una invitación sola, una sesión inválida o la imposibilidad de verificarla impiden el acceso privado.
- **Trazabilidad** HU03 · RN04, RN05, RN06 · A01 · API E01_01, E01_07, E01_10, E01_13, E01_06, E01_08, E01_09.
- **Origen** R2 S04 con el esfuerzo original.

#### B16 · Autorizar en la API por agencia

**P0 · E01 · Historia · MVP** · 27 h (18 / 6 / 3) · USD 825,00.

Como administrador quiero limitar cada acción y revocar permisos para proteger la cartera.

- **Requiere** B15, D03.
- **Aceptación 1.** Con la misma referencia en dos agencias, sólo se lee o modifica lo permitido. El soporte requiere asignación explícita.
- **Aceptación 2.** Tras la baja local, la siguiente petición privada se deniega aun con sesión previa. El cambio conserva autor y fecha.
- **Trazabilidad** HU04 · RN04, RN05 · A01 · API E01_11, E01_12, E01_13.
- **Origen** R2 S04 con el esfuerzo original.

#### B17 · Probar el aislamiento de forma continua

**P0 · E01 · Técnica · MVP** · 11 h (6 / 3 / 2) · USD 320,00.

Como responsable de calidad quiero probar las dos agencias con cada entrega para detectar cruces de datos.

- **Requiere** B16, B84, B85.
- **Aceptación 1.** La prueba automática compara lectura, escritura y sesión revocada con identidades de ensayo.
- **Aceptación 2.** Cada recurso nuevo amplía la prueba antes de aceptarse. Una respuesta con contenido ajeno bloquea el despliegue.
- **Trazabilidad** RN05, RN47 · A01 · API E01_01, E01_03, E01_13.
- **Origen** R2 S04 con el esfuerzo original.

### S06 · Borrador comercial

**MVP · Semanas 11 a 12** · 90 h (58 / 19 / 13) · USD 2.735,00 de equipo y USD 57,23 de entorno · **USD 2.792,23**.

**Objetivo.** Una ficha puede iniciarse a mano o desde texto y corregirse sin pisar otra edición. **Infraestructura y verificación.** Verificar referencia única por agencia, revisiones y escritura concurrente.

**Sprints previos directos** S02, S03, S05 · **Decisiones** D04 · **Prioridad** P1 × 4.

#### B18 · Crear un inmueble y su primera oferta

**P1 · E02 · Historia · MVP** · 30 h (20 / 6 / 4) · USD 920,00.

Como operador quiero iniciar una ficha manual para registrar un inmueble aunque falten datos.

- **Requiere** B12, B17, D04.
- **Aceptación 1.** Se guarda un borrador con agencia, referencia única, tipo y operación explícitos. Al reabrir se distinguen inmueble y oferta.
- **Aceptación 2.** Una referencia ya usada en la agencia produce una alternativa o un error identificable. El borrador no figura en el catálogo.
- **Trazabilidad** HU07, HU02 · RN01, RN03, RN08, RN09, RN13 · A02, A03 · API E02_01, E02_02, E02_03, E02_04, E02_05, E02_06.
- **Origen** R2 S05 con el esfuerzo original.

#### B19 · Revisar un aviso pegado

**P1 · E02 · Historia · MVP** · 21 h (14 / 4 / 3) · USD 645,00.

Como operador quiero aprovechar un texto existente para completar sólo los datos que reconozco.

- **Requiere** B18.
- **Aceptación 1.** El sistema separa texto, sugerencias y campos confirmados. «Gastronomía» no confirma gas y «no se alquila» no define alquiler.
- **Aceptación 2.** Con texto vacío o ambiguo queda disponible la edición manual. Nada inferido se aprueba por defecto.
- **Trazabilidad** HU06, HU08 · RN07, RN08 · A03 · H13, H14 · API E02_07, E02_08.
- **Origen** R2 S05 con el esfuerzo original.

#### B20 · Normalizar precios y medidas

**P1 · E02 · Historia · MVP** · 25 h (16 / 5 / 4) · USD 760,00.

Como asesor quiero capturar moneda, base, medidas y financiación para comunicar el mismo valor en todos los canales.

- **Requiere** B05, B18, D04.
- **Aceptación 1.** 28,5 ha equivalen a 285.000 m². Se distinguen superficie cubierta, terreno y superficie ofrecida. Las cifras ambiguas requieren confirmación.
- **Aceptación 2.** El vendedor elige precio informado o a consultar. Sólo se guarda financiación declarada. Faltantes críticos bloquean aprobación.
- **Trazabilidad** HU08, HU20, HU31 · RN07, RN08, RN19, RN32 · A03, A07 · H03, H04, H15 · API E02_08, E02_09.
- **Origen** R2 S05 con el esfuerzo original.

#### B21 · Detectar ediciones simultáneas

**P1 · E02 · Historia · MVP** · 14 h (8 / 4 / 2) · USD 410,00.

Como editor quiero comparar mi versión con la guardada para no pisar el trabajo del equipo.

- **Requiere** B18.
- **Aceptación 1.** Al guardar dos ediciones de la misma versión sólo la primera modifica la ficha. La otra muestra el conflicto.
- **Aceptación 2.** El segundo editor puede recargar y revisar sus cambios sin publicarlos. La versión confirmada sigue identificable.
- **Trazabilidad** HU13 · RN13 · A03, A06 · H17 · API E02_06, E02_08.
- **Origen** R2 S05 con el esfuerzo original.

### S07 · Geografía y lotes

**MVP · Semanas 13 a 14** · 87 h (56 / 18 / 13) · USD 2.645,00 de equipo y USD 57,23 de entorno · **USD 2.702,23**.

**Objetivo.** El acceso privado no se confunde con la zona pública ni con el contorno. **Infraestructura y verificación.** Separar geometría pública de privada y comprobar la superficie comercial.

**Sprints previos directos** S02, S03, S06 · **Decisiones** D04 · **Prioridad** P0 × 1 · P1 × 3.

#### B22 · Separar punto privado y zona pública

**P1 · E03 · Historia · MVP** · 27 h (18 / 5 / 4) · USD 830,00.

Como operador quiero ubicar el inmueble por paraje o manualmente para mantenerlo localizable aun sin buscador geográfico.

- **Requiere** B12, B18, D04.
- **Aceptación 1.** Se persisten en PostGIS punto privado y representación pública diferenciados. Al fallar la búsqueda se admite corrección manual.
- **Aceptación 2.** Una zona aproximada sólo entrega la representación autorizada. El centro de localidad nunca habilita por sí solo la llegada exacta.
- **Trazabilidad** HU09, HU11 · RN10, RN11 · A04 · H36 · API E03_01, E03_02.
- **Origen** R2 S06 con el esfuerzo original.

#### B23 · Verificar la entrada real

**P0 · E03 · Historia · MVP** · 19 h (12 / 5 / 2) · USD 570,00.

Como visitante quiero distinguir una referencia aproximada de un acceso válido para organizar la visita.

- **Requiere** B22, B08, D04.
- **Aceptación 1.** Sólo un acceso confirmado y autorizado como exacto genera indicaciones. Un cambio de contorno no cambia la entrada.
- **Aceptación 2.** Al reducir la precisión desaparecen el destino exacto, el enlace de navegación y sus coordenadas de la respuesta pública.
- **Trazabilidad** HU10, HU37 · RN12, RN38 · A04 · H25, H36 · API E03_02, E04_02.
- **Origen** R2 S06 con el esfuerzo original.

#### B24 · Revisar el terreno

**P1 · E03 · Historia · MVP** · 25 h (16 / 5 / 4) · USD 760,00.

Como operador quiero confirmar el contorno para diferenciar el predio de la fracción ofrecida.

- **Requiere** B20, B22, D04.
- **Aceptación 1.** Se conserva la fuente del dibujo y su condición tentativa hasta revisión. El cálculo geométrico no reemplaza la medida comercial.
- **Aceptación 2.** Un polígono dudoso o repetido no duplica el área publicada. Un dibujo en píxeles no se usa como parcela georreferenciada.
- **Trazabilidad** HU38 · RN11, RN39 · A04 · H26, H27, H28 · API E03_03.
- **Origen** R2 S06 con el esfuerzo original.

#### B25 · Cargar un lote individual

**P1 · E03 · Historia · MVP** · 16 h (10 / 3 / 3) · USD 485,00.

Como vendedor quiero identificar el lote y su superficie dentro de un conjunto para evitar anunciar todo el predio.

- **Requiere** B20, B22, D04.
- **Aceptación 1.** Dos lotes de un conjunto conservan referencias, medidas y ofertas separadas. Una reserva posterior sólo afectará al lote elegido.
- **Aceptación 2.** Si falta confirmar qué fracción se vende, se bloquea la publicación. No se calcula stock global del loteo.
- **Trazabilidad** HU02, HU38 · RN01, RN03, RN09, RN39 · A03, A04 · H35 · API E02_02, E03_03.
- **Origen** R2 S06 con el esfuerzo original.

### S08 · ZEN y publicación

**MVP · Semanas 15 a 16** · 84 h (54 / 18 / 12) · USD 2.550,00 de equipo y USD 57,23 de entorno · **USD 2.607,23**.

**Objetivo.** Adaptador, paquete y mínimos por tipo probados en aislamiento. **Infraestructura y verificación.** Precargar ZEN en API y trabajador. Versionar y revertir el lote.

**Sprints previos directos** S03, S04, S05, S06, S07 · **Decisiones** D02, D04 · **Prioridad** P0 × 4.

#### B75 · Empaquetar ZEN en la API y el trabajador

**P0 · ET · Habilitador · MVP** · 23 h (16 / 5 / 2) · USD 710,00.

Como responsable técnico quiero validar las tablas en cada imagen para evitar diferencias entre réplicas.

- **Requiere** B10, B11, B17, B83, D02.
- **Aceptación 1.** En la imagen Linux objetivo, API y trabajador cargan el mismo paquete y superan casos conocidos sin red. Se fijan SDK, arquitectura y versiones.
- **Aceptación 2.** Un archivo alterado, nodo no admitido o dependencia nativa ausente frena la nueva versión. Sigue disponible la última versión sana.
- **Trazabilidad** RN46, RN47 · API E02_11, E06_09.
- **Origen** R2 S07 con el esfuerzo original.

#### B76 · Aislar y versionar las decisiones

**P0 · ET · Habilitador · MVP** · 23 h (14 / 5 / 4) · USD 690,00.

Como operador de Coevo quiero identificar la política aplicada por agencia para poder explicar y revertir un resultado.

- **Requiere** B75, B12.
- **Aceptación 1.** Dos agencias con el mismo identificador de oferta usan sus políticas asignadas. Falta de asignación, tipo inválido o salida inesperada bloquean la decisión.
- **Aceptación 2.** Persistir sólo versión, huella y códigos en el comando o aviso. Un reintento confirmado devuelve el mismo resultado sin ejecutar la regla otra vez.
- **Trazabilidad** RN05, RN47, RN48 · A01 · API E02_12, E06_12.
- **Origen** R2 S07 con el esfuerzo original.

#### B77 · Modelar mínimos por tipo en RN08

**P0 · E02 · Historia · MVP** · 22 h (14 / 4 / 4) · USD 670,00.

Como responsable quiero saber qué falta según el tipo antes de aprobar una ficha.

- **Requiere** B20, B24, B76, D04.
- **Aceptación 1.** Con ejemplos acordados de campo, casa y lote, la tabla informa el faltante preciso. Un borrador incompleto sigue editable y privado.
- **Aceptación 2.** Los permisos, la zona, la referencia y el precio se verifican por separado. Un resultado conforme jamás publica ni autoriza por sí solo.
- **Trazabilidad** HU08, HU14 · RN08, RN15, RN19 · A03, A06 · API E02_11, E02_12, E02_13.
- **Origen** R2 S07 con el esfuerzo original.

#### B78 · Ensayar fallas y reversión del paquete

**P0 · ET · Habilitador · MVP** · 16 h (10 / 4 / 2) · USD 480,00.

Como responsable de calidad quiero demostrar que una falla de decisión no impide retirar una oferta.

- **Requiere** B77.
- **Aceptación 1.** En el adaptador, forzar error, demora y paquete inválido. Las acciones obligatorias se detienen. La ruta de ocultación queda independiente.
- **Aceptación 2.** Restaurar el paquete aprobado anterior, comprobar huellas y repetir casos. Registrar divergencias en modo sombra sin efectos ni entradas privadas.
- **Trazabilidad** RN08, RN47, RN48 · A06 · API E02_11, E02_13.
- **Origen** R2 S07 con el esfuerzo original.

### S09 · Objetos y trabajadores

**MVP · Semanas 17 a 18** · 80 h (54 / 18 / 8) · USD 2.450,00 de equipo y USD 57,23 de entorno · **USD 2.507,23**.

**Objetivo.** Copia autorizable, cola transaccional y recuperación de una tarea vencida. **Infraestructura y verificación.** Usar objetos privados compatibles con S3 y la tabla trabajo como bandeja transaccional.

**Sprints previos directos** S03, S04, S05, S06 · **Decisiones** D02, D04 · **Prioridad** P0 × 2 · P1 × 1.

#### B86 · Preparar almacenamiento privado de objetos

**P0 · E07 · Historia · MVP** · 29 h (20 / 6 / 3) · USD 895,00.

Como agencia quiero conservar originales separados de las copias aptas para difusión.

- **Requiere** B17, B18, B83, D02, D04.
- **Aceptación 1.** Probar el adaptador compatible con S3 en ensayo, claves por agencia y revisión, control de tamaño y conciliación de cargas interrumpidas.
- **Aceptación 2.** Un original no se sirve por la ruta pública. Si falta el objeto se informa la falla. Identificar huérfanos y conservar evidencia antes de retirarlos.
- **Trazabilidad** RN14, RN49 · A05 · PR36 · API E07_01, E07_04, E04_03.
- **Incremento R3.** B26 y B27 cubren la experiencia y autorización. El incremento es el adaptador y la conciliación de objetos.

#### B87 · Reclamar trabajos pendientes en forma atómica

**P0 · ET · Habilitador · MVP** · 30 h (20 / 7 / 3) · USD 915,00.

Como operador quiero que dos trabajadores no confirmen la misma tarea.

- **Requiere** B12, B84, B85.
- **Aceptación 1.** Usar trabajo como bandeja transaccional. Probar reversión de negocio y tarea juntos. Reclamar con vencimiento y un número de intento creciente.
- **Aceptación 2.** Al vencer la concesión otro trabajador reclama. El anterior no puede confirmar después. Probar reintento acotado y paso a revisión ante efecto incierto.
- **Trazabilidad** RN47, RN48 · PR37, PR38 · API ET_01, E02_12.
- **Incremento R3.** B48 prueba una marca comercial. Se construye una sola infraestructura reutilizable, sin segundo intermediario de mensajes.

#### B88 · Preparar derivados en segundo plano

**P1 · E07 · Historia · MVP** · 21 h (14 / 5 / 2) · USD 640,00.

Como asesor quiero seguir trabajando mientras se prepara una imagen.

- **Requiere** B86, B87, D04.
- **Aceptación 1.** Procesar la copia autorizada fuera de la petición, con límite de concurrencia y una sola salida por revisión y encargo. El estado pendiente no cuenta como foto apta.
- **Aceptación 2.** Revocar entre lectura y confirmación. Revalidar, impedir difusión de la copia, controlar reintentos y mantener disponible el texto permitido.
- **Trazabilidad** RN14, RN34, RN48, RN49 · A05 · PR39 · API E07_03, E07_04, E07_05.
- **Incremento R3.** Amplía el trabajo asincrónico de archivos. No incluye generación de video.

### S10 · Fotos y revisión

**MVP · Semanas 19 a 20** · 84 h (54 / 18 / 12) · USD 2.550,00 de equipo y USD 57,23 de entorno · **USD 2.607,23**.

**Objetivo.** La vista previa usa únicamente material autorizado y distingue cada versión. **Infraestructura y verificación.** Revalidar archivos revocados y no contar derivados pendientes como fotos aptas.

**Sprints previos directos** S05, S06, S07, S08, S09 · **Decisiones** D04 · **Prioridad** P0 × 1 · P1 × 2.

#### B26 · Preparar fotos y portada

**P1 · E07 · Historia · MVP** · 26 h (18 / 5 / 3) · USD 805,00.

Como editor quiero ordenar las imágenes autorizadas para elegir la portada de cada oferta.

- **Requiere** B17, B18, B86, B88.
- **Aceptación 1.** Se registra autorización, orden y portada. El panel vuelve a abrir sin fotos y muestra qué falta.
- **Aceptación 2.** Una carga interrumpida identifica los archivos pendientes. Reintentar no duplica imágenes ni sustituye la portada aceptada.
- **Trazabilidad** HU34 · RN14, RN19, RN34 · A05 · H21 · API E07_01, E07_02, E07_03, E02_08.
- **Origen** R2 S08 con el esfuerzo original.

#### B27 · Restringir la descarga de archivos

**P0 · E07 · Técnica · MVP** · 30 h (20 / 7 / 3) · USD 915,00.

Como responsable de agencia quiero controlar cada descarga para preservar fotos privadas y ubicaciones.

- **Requiere** B23, B26, B86.
- **Aceptación 1.** Sólo se entrega la copia pública autorizada sin metadatos de ubicación. El original y los archivos de otra agencia quedan restringidos.
- **Aceptación 2.** Revocar permiso corta nuevas descargas por enlace anterior. Se comprueba el tratamiento de cachés y se registra el resultado.
- **Trazabilidad** RN14, RN38, RN49 · A05 · H30, H31 · API E07_04, E07_05, E04_03.
- **Origen** R2 S08 con el esfuerzo original.

#### B28 · Revisar la vista previa

**P1 · E02 · Historia · MVP** · 28 h (16 / 6 / 6) · USD 830,00.

Como aprobador quiero ver exactamente lo que se difundirá para decidir la publicación.

- **Requiere** B19, B20, B21, B23, B24, B25, B27, B78, D04.
- **Aceptación 1.** La vista previa incluye estado, zona, importe y base, medidas, permisos y fotos. Resalta las sugerencias sin confirmar.
- **Aceptación 2.** Una falta obligatoria o un cambio posterior invalida el visto bueno de esa versión. El contenido vigente no se altera. La previa presenta los faltantes de RN08.
- **Trazabilidad** HU08, HU14 · RN07, RN08, RN15 · A03, A06 · H39 · API E02_10, E02_11, E02_12.
- **Origen** R2 S08 con el esfuerzo original.

### S11 · Publicación y disponibilidad

**MVP · Semanas 21 a 22** · 91 h (58 / 19 / 14) · USD 2.760,00 de equipo y USD 57,23 de entorno · **USD 2.817,23**.

**Objetivo.** Aprobar, reservar, liberar, cerrar y retirar producen estados coherentes. **Infraestructura y verificación.** Asegurar transición atómica, precedencia del retiro y evento en la misma transacción.

**Sprints previos directos** S01, S02, S08, S09, S10 · **Decisiones** D04, D05 · **Prioridad** P0 × 4.

#### B29 · Publicar una versión aprobada

**P0 · E02 · Historia · MVP** · 28 h (18 / 6 / 4) · USD 850,00.

Como responsable quiero dejar constancia de qué autoricé para poder explicar cada publicación.

- **Requiere** B01, B28, B77, B87, D04.
- **Aceptación 1.** Con permiso y versión vigente se registra aprobador, fecha y versión. Se presenta sólo esa instantánea en la consulta pública.
- **Aceptación 2.** Un borrador posterior o una aprobación concurrente obsoleta no reemplaza lo ya publicado. Una referencia sin confirmar sigue oculta. Reevaluar RN08 al aprobar o mostrar. Rechazar u ocultar sigue posible ante fallo del motor.
- **Trazabilidad** HU12, HU13, HU14 · RN13, RN15, RN08 · A02, A06 · H33, H39 · API E02_10, E02_12, E02_14.
- **Origen** R2 S09 con el esfuerzo original.

#### B30 · Reservar y liberar

**P0 · E05 · Historia · MVP** · 25 h (16 / 5 / 4) · USD 760,00.

Como vendedor quiero reservar o liberar una oferta para mantener al equipo actualizado.

- **Requiere** B04, B29, D05.
- **Aceptación 1.** La reserva confirmada la retira de disponibles y mantiene el estado en su enlace. La liberación exige permiso y confirmación.
- **Aceptación 2.** Dos reservas simultáneas dejan un solo cambio. Liberar una oferta oculta no habilita su publicación.
- **Trazabilidad** HU24 · RN25 · A10 · H07, H19 · API E05_01, E05_02, E05_03.
- **Origen** R2 S09 con el esfuerzo original.

#### B31 · Cerrar y reofertar

**P0 · E05 · Historia · MVP** · 25 h (16 / 5 / 4) · USD 760,00.

Como responsable quiero registrar venta o alquiler y conservar su historial si el inmueble vuelve al mercado.

- **Requiere** B03, B04, B30, D05.
- **Aceptación 1.** La operación admite sólo su cierre compatible. El importe de venta es privado y opcional. La ausencia de monto sigue identificada.
- **Aceptación 2.** Un nuevo alquiler tiene otra referencia y enlace. La venta, importe y fecha permanecen en el registro anterior.
- **Trazabilidad** HU25, HU26 · RN25, RN26, RN27 · A10, A13 · H01, H07, H18 · API E05_04, E05_05, E05_06, E05_07, E05_08.
- **Origen** R2 S09 con el esfuerzo original.

#### B32 · Retirar la publicación

**P0 · E02 · Historia · MVP** · 13 h (8 / 3 / 2) · USD 390,00.

Como editor autorizado quiero retirar una oferta para detener la difusión en los canales propios.

- **Requiere** B06, B27, B29, D05.
- **Aceptación 1.** Retirar conserva el historial, bloquea enlaces de oferta y descargas nuevas y deja una respuesta neutra en la dirección anterior.
- **Aceptación 2.** Si el guardado es incierto se informa pendiente, se bloquea el reenvío y se consulta el estado antes de repetir.
- **Trazabilidad** HU12 · RN15, RN16 · A06, A08 · H05, H30 · API E02_13, E04_02, E04_03.
- **Origen** R2 S09 con el esfuerzo original.

### S12 · Catálogo desde el celular

**MVP · Semanas 23 a 24** · 87 h (56 / 19 / 12) · USD 2.640,00 de equipo y USD 57,23 de entorno · **USD 2.697,23**.

**Objetivo.** La ficha, el mapa y la lista concuerdan. Un QR antiguo respeta el retiro. **Infraestructura y verificación.** Aplicar filtros y ventana en SQL con límite y cursor. Mantener QR y antecedente mínimo.

**Sprints previos directos** S02, S05, S06, S07, S11 · **Decisiones** D05 · **Prioridad** P1 × 4.

#### B33 · Abrir una ficha con marca propia

**P1 · E04 · Historia · MVP** · 28 h (18 / 6 / 4) · USD 850,00.

Como comprador quiero abrir el enlace sin cuenta para consultar el inmueble correcto desde mi teléfono.

- **Requiere** B14, B29, B30, B31, B32, D05.
- **Aceptación 1.** Muestra marca, estado, precio con unidad, medidas, financiación informada, fotos y zona permitida. Consultar incluye la referencia y el contacto de la agencia.
- **Aceptación 2.** Un enlace reservado informa la reserva y uno retirado sólo la baja. Ninguno expone precio de cierre, coordenadas privadas ni otra oferta.
- **Trazabilidad** HU01, HU18, HU20 · RN01, RN19, RN20, RN22 · A08 · H06 · API E04_02, E04_03.
- **Origen** R2 S10 con el esfuerzo original.

#### B34 · Filtrar el catálogo

**P1 · E04 · Historia · MVP** · 28 h (18 / 6 / 4) · USD 850,00.

Como comprador quiero buscar por tipo, operación, zona, superficie y presupuesto para encontrar opciones comparables.

- **Requiere** B05, B20, B29, B30, B31, B32.
- **Aceptación 1.** «Más de 30 ha» excluye 30 y «hasta 30 ha» lo incluye. USD 100.000 incluye el campo de 50 ha a USD 2.000/ha.
- **Aceptación 2.** Un máximo numérico excluye precios incomparables. Si la selección desaparece al filtrar, no se puede compartir desde la selección anterior.
- **Trazabilidad** HU02, HU15, HU17, HU31 · RN01, RN03, RN16, RN17, RN32 · A07 · H02, H08, H16 · API E04_01.
- **Origen** R2 S10 con el esfuerzo original.

#### B35 · Alternar entre mapa y lista

**P1 · E04 · Historia · MVP** · 20 h (14 / 4 / 2) · USD 620,00.

Como visitante quiero ver el mismo conjunto en mapa y lista para continuar la búsqueda si falla el mapa.

- **Requiere** B22, B23, B34.
- **Aceptación 1.** Cambiar de vista conserva filtros y referencias. El mapa sólo sitúa resultados con geometría pública y explica cualquier omisión.
- **Aceptación 2.** Si falla el proveedor cartográfico, la lista confirmada y la ficha siguen accesibles. Si los datos fallan se informa indisponibilidad.
- **Trazabilidad** HU02, HU15 · RN01, RN03, RN10, RN12, RN17 · A07 · H08, H36 · API E04_01, E04_02.
- **Origen** R2 S10 con el esfuerzo original.

#### B36 · Conservar QR e impresión existentes

**P1 · E04 · Historia · MVP** · 11 h (6 / 3 / 2) · USD 320,00.

Como interesado quiero abrir una referencia impresa para comprobar si sigue disponible.

- **Requiere** B33, D05.
- **Aceptación 1.** El QR de ficha existente abre su oferta. La impresión desde el navegador sólo usa información pública autorizada.
- **Aceptación 2.** Tras un retiro, el QR antiguo informa la baja y se impide generar una nueva impresión comercial. No se genera un PDF nuevo.
- **Trazabilidad** HU19 · RN21 · A08 · API E04_02.
- **Origen** R2 S10 con el esfuerzo original.

### S13 · Lecturas y presión de carga

**MVP · Semanas 25 a 26** · 80 h (54 / 18 / 8) · USD 2.450,00 de equipo y USD 57,23 de entorno · **USD 2.507,23**.

**Objetivo.** Consulta puntual, mapa paginado y capacidad de retiro comprobados. **Infraestructura y verificación.** Comprobar consulta puntual, índice espacial, cancelación y límites por agencia.

**Sprints previos directos** S04, S05, S12 · **Decisiones** — · **Prioridad** P0 × 3.

#### B89 · Demostrar acceso puntual y vigencia del QR

**P0 · E04 · Historia · MVP** · 21 h (14 / 5 / 2) · USD 640,00.

Como visitante quiero abrir una ficha sin descargar la cartera completa.

- **Requiere** B33, B36, B84, B85.
- **Aceptación 1.** Obtener agencia y referencia por clave existente. Comparar planes, bytes y filas con dos tamaños de inventario. La lectura no agrega otras ofertas.
- **Aceptación 2.** Repetir con oculta, retirada, reservada y cerrada. Comprobar 404, 410 neutro o antecedente mínimo según corresponda. No devolver fotos revocadas.
- **Trazabilidad** RN13, RN15, RN16, RN23 · A08 · PR40 · API E04_02, E04_03.
- **Incremento R3.** B33 ya estima la ficha. Se agrega la optimización de ruta y la prueba de crecimiento.

#### B90 · Validar índices, paginado y costo espacial

**P0 · E04 · Historia · MVP** · 32 h (22 / 7 / 3) · USD 985,00.

Como asesor quiero navegar por zonas sin descargar todos los inmuebles.

- **Requiere** B34, B35, B84.
- **Aceptación 1.** Probar GiST sobre geometría pública y consulta de ventana con ST_Intersects. Registrar planes y tiempos con agencias desiguales y filtros rurales.
- **Aceptación 2.** Con datos estables, página de 25 y límite de 100 sin huecos ni repetidos. Cursor ajeno o filtros alterados dan 400. Descartar respuestas de movimientos anteriores.
- **Trazabilidad** RN10, RN16, RN17, RN32 · A07 · PR41, PR42 · API E04_01.
- **Incremento R3.** B34 y B35 implementan filtros y mapa. Este trabajo mide consultas, índices, cursor y cancelación.

#### B91 · Controlar presión por agencia y ruta

**P0 · ET · Habilitador · MVP** · 27 h (18 / 6 / 3) · USD 825,00.

Como responsable quiero que la actividad de otra agencia no impida retirar una oferta.

- **Requiere** B17, B84, B89, B90.
- **Aceptación 1.** Limitar solicitudes y tareas caras por agencia y operación en la API. Usar NGINX para control grueso. Una cuota superada produce 429 y referencia de reintento.
- **Aceptación 2.** Saturar mapas y cargas en A. Probar consultas y baja en B y retiro en A con capacidad separada. Una dependencia obligatoria caída da 503.
- **Trazabilidad** RN05, RN16, RN46, RN47 · A01, A07 · PR43 · API E04_01, E02_13, E06_04.
- **Incremento R3.** Se agregan límites locales y prueba de convivencia. Los contadores compartidos de Redis son otra opción.

### S14 · Respuesta por WhatsApp

**MVP · Semanas 27 a 28** · 87 h (54 / 18 / 15) · USD 2.625,00 de equipo y USD 57,23 de entorno · **USD 2.682,23**.

**Objetivo.** Demostrar el recorrido completo y detener un envío obsoleto desde otro teléfono. **Infraestructura y verificación.** Releer al compartir y registrar origen. Mantener no-store en fichas susceptibles de retiro.

**Sprints previos directos** S02, S03, S09, S11, S12, S13 · **Decisiones** D05, D06 · **Prioridad** P0 × 1 · P1 × 3.

#### B37 · Armar la respuesta

**P1 · E04 · Historia · MVP** · 27 h (18 / 5 / 4) · USD 830,00.

Como vendedor quiero revisar texto, enlace y destinatario para contestar sin reunir la ficha otra vez.

- **Requiere** B07, B33, B34, D05.
- **Aceptación 1.** La vista previa incluye referencia, operación, estado, precio con unidad, zona permitida y enlace estable. Permite editar el saludo o copiar.
- **Aceptación 2.** Si el teléfono no se reconoce queda vacío. Cancelar conserva el control del usuario y nunca registra una entrega.
- **Trazabilidad** HU01, HU21, HU23 · RN01, RN22, RN24 · A09 · API E04_04, E04_05, E04_06.
- **Origen** R2 S11 con el esfuerzo original.

#### B38 · Comprobar vigencia al salir

**P0 · E04 · Historia · MVP** · 25 h (16 / 6 / 3) · USD 755,00.

Como vendedor quiero una última verificación para evitar enviar una oferta que acaba de cambiar.

- **Requiere** B30, B31, B32, B37, B89, B91.
- **Aceptación 1.** Desde otro teléfono se reserva, retira o cambia el precio. Antes de copiar o abrir WhatsApp se bloquea la versión vieja.
- **Aceptación 2.** Sin conexión verificable se detiene la acción. Una nueva versión exige revisión. Abrir el canal no equivale a contactar.
- **Trazabilidad** HU22, HU23 · RN22, RN23, RN24 · A09 · H05, H06 · API E04_06.
- **Origen** R2 S11 con el esfuerzo original.

#### B39 · Demostrar el circuito comercial

**P1 · E04 · Validación · MVP** · 22 h (12 / 5 / 5) · USD 645,00.

Como responsable de Romero quiero probar un campo, una casa y un lote para revisar el flujo de punta a punta.

- **Requiere** B35, B36, B38, B90.
- **Aceptación 1.** En dos teléfonos de ensayo se recorre alta, aprobación, búsqueda, respuesta y reserva con tres casos anónimos y dos agencias.
- **Aceptación 2.** Tras retirar, se reabre el enlace y se prueba la descarga anterior. Cualquier filtración o estado incorrecto bloquea la aceptación.
- **Trazabilidad** HU01, HU02 · RN01, RN03, RN16 · A07, A08, A09 · H47 · API E04_01, E04_02, E04_06.
- **Origen** R2 S11 con el esfuerzo original.

#### B40 · Preparar la conciliación

**P1 · E09 · Asistida · MVP** · 13 h (8 / 2 / 3) · USD 395,00.

Como operador de Coevo quiero acordar columnas y canales para saber qué datos trasladar.

- **Requiere** B13, B87, D06.
- **Aceptación 1.** Se releva una muestra anonimizada, su identificador de origen, responsables, portales usados y autorización de contacto.
- **Aceptación 2.** Una columna dudosa queda mapeada como pendiente. Sin muestra válida se informa el bloqueo y no se supone una importación realizada.
- **Trazabilidad** HU42, HU44 · RN02, RN43, RN45 · A14 · H38 · API E09_07, E09_08.
- **Origen** R2 S11 con el esfuerzo original.

### S15 · Consultas y responsables

**MVP · Semanas 29 a 30** · 86 h (54 / 18 / 14) · USD 2.600,00 de equipo y USD 57,23 de entorno · **USD 2.657,23**.

**Objetivo.** Un pedido editable tiene origen, permiso y seguimiento. La baja corta los avisos. **Infraestructura y verificación.** Aplicar permisos y anular pendientes ante la baja del contacto.

**Sprints previos directos** S05, S06, S14 · **Decisiones** D06 · **Prioridad** P0 × 1 · P1 × 3.

#### B41 · Registrar una consulta

**P1 · E06 · Historia · MVP** · 21 h (14 / 4 / 3) · USD 645,00.

Como operador quiero anotar persona, canal y autorización para conservar el origen de la consulta.

- **Requiere** B17, B40, D06.
- **Aceptación 1.** Con nombre y origen válidos se guarda la persona. El teléfono puede faltar y la consulta puede venir de la oficina.
- **Aceptación 2.** Un posible duplicado se identifica para revisión. Sin permiso de contacto no se habilita un aviso.
- **Trazabilidad** HU27 · RN02, RN28 · A11 · API E06_01, E06_02, E06_03.
- **Origen** R2 S12 con el esfuerzo original.

#### B42 · Crear y corregir una búsqueda

**P1 · E06 · Historia · MVP** · 28 h (18 / 6 / 4) · USD 850,00.

Como asesor quiero registrar pedidos independientes para reflejar lo que cada persona busca.

- **Requiere** B20, B41, D06.
- **Aceptación 1.** Se edita tipo, zona, operación, superficie y presupuesto con moneda y base. Un alquiler de departamento sigue siendo alquiler al reabrir.
- **Aceptación 2.** Un mínimo superior al máximo se rechaza. Cambiar un pedido no altera otro ni mezcla presupuestos por hectárea con totales.
- **Trazabilidad** HU27, HU28, HU31 · RN28, RN29, RN30, RN32 · A11 · H04, H09, H10 · API E06_05, E06_06, E06_07, E06_08.
- **Origen** R2 S12 con el esfuerzo original.

#### B43 · Asignar el próximo paso

**P1 · E06 · Historia · MVP** · 16 h (10 / 3 / 3) · USD 485,00.

Como coordinador quiero que cada pedido tenga responsable y próxima acción para no perder consultas.

- **Requiere** B42.
- **Aceptación 1.** El pedido activo muestra responsable de la agencia, acción y fecha. Reasignarlo deja constancia del cambio.
- **Aceptación 2.** Si falta un dato de seguimiento figura como pendiente de completar. Un operador de otra agencia no es elegible.
- **Trazabilidad** HU27 · RN02, RN28, RN33 · A11 · API E06_08, E08_02.
- **Origen** R2 S12 con el esfuerzo original.

#### B44 · Respetar la baja de contacto

**P0 · E06 · Historia · MVP** · 21 h (12 / 5 / 4) · USD 620,00.

Como interesado quiero dejar de recibir avisos para que se respete mi decisión.

- **Requiere** B41, B42, D06.
- **Aceptación 1.** Al registrar la baja se excluyen todos sus pedidos activos y se cancelan avisos aún pendientes, incluidos los abiertos antes.
- **Aceptación 2.** Un reingreso requiere autorización documentada. Se aplica la política acordada para conservar o eliminar el historial.
- **Trazabilidad** HU29 · RN30, RN33 · A11 · API E06_04.
- **Origen** R2 S12 con el esfuerzo original.

### S16 · Coincidencias y novedades

**MVP · Semanas 31 a 32** · 84 h (54 / 18 / 12) · USD 2.550,00 de equipo y USD 57,23 de entorno · **USD 2.607,23**.

**Objetivo.** RN31 y RN33 pasan los casos sintéticos y se comparan sin efectos. **Infraestructura y verificación.** Validar RN31 y RN33, integración en sombra y datos vigentes.

**Sprints previos directos** S08, S12, S15 · **Decisiones** D04, D06 · **Prioridad** P0 × 2 · P1 × 2.

#### B79 · Clasificar coincidencias con RN31

**P1 · E06 · Historia · MVP** · 28 h (18 / 6 / 4) · USD 850,00.

Como asesor quiero distinguir una coincidencia válida de un precio incomparable y entender el motivo.

- **Requiere** B34, B42, B44, B76, D04, D06.
- **Aceptación 1.** Probar límites exactos, m² y ha, total y precio por ha. Con filtros equivalentes, las coincidencias aptas coinciden con el catálogo.
- **Aceptación 2.** Un tope excedido excluye. Con moneda incomparable se informa revisión. Una oferta oculta o contacto dado de baja se filtra antes de ZEN.
- **Trazabilidad** HU30, HU31 · RN17, RN31, RN32 · A07, A12 · API E06_09.
- **Origen** R2 S13 con el esfuerzo original.

#### B80 · Clasificar novedades con RN33

**P1 · E06 · Historia · MVP** · 23 h (14 / 5 / 4) · USD 690,00.

Como asesor quiero revisar una rebaja o reingreso sin repetir avisos por cambios de texto.

- **Requiere** B43, B44, B79, D06.
- **Aceptación 1.** Con decisiones aprobadas se separan primera opción, rebaja, reingreso y edición. La edición nunca genera un pendiente. No hay envío automático.
- **Aceptación 2.** Con dos trabajos y la misma clave comercial se conserva un único pendiente. La baja del contacto prevalece aun tras un reintento.
- **Trazabilidad** HU30, HU32 · RN30, RN31, RN33 · A12 · API E06_10, E06_11, E06_12.
- **Origen** R2 S13 con el esfuerzo original.

#### B81 · Revalidar trabajos y cambios de versión

**P0 · ET · Habilitador · MVP** · 18 h (12 / 4 / 2) · USD 550,00.

Como responsable técnico quiero evitar decisiones obsoletas cuando cambia una política o se recupera la cola.

- **Requiere** B78, B80.
- **Aceptación 1.** Congelar una tarea, cambiar la versión o reservar la oferta y reanudar. La API o el trabajador relee, reevalúa o anula antes del efecto.
- **Aceptación 2.** Con ZEN indisponible los trabajos afectados esperan con límite y alerta. Descartar, ocultar, dar de baja y reservar siguen disponibles.
- **Trazabilidad** RN23, RN31, RN33, RN48 · A12 · API E06_12, E02_13.
- **Origen** R2 S13 con el esfuerzo original.

#### B82 · Comparar resultados en modo sombra

**P0 · ET · Habilitador · MVP** · 15 h (10 / 3 / 2) · USD 460,00.

Como responsable de producto quiero revisar diferencias entre resultados esperados y calculados antes de habilitar una política.

- **Requiere** B81.
- **Aceptación 1.** Ejecutar una muestra sintética por agencia, modelo y versión en el adaptador. Registrar discrepancias, duración y errores sin crear efectos reales.
- **Aceptación 2.** Clasificar y resolver cada discrepancia bloqueante y entregar evidencia para D12. Las pruebas integradas se repiten en B55 y B57.
- **Trazabilidad** RN08, RN31, RN33, RN47 · A06, A12 · API E02_11, E06_09, E06_12.
- **Origen** R2 S13 con el esfuerzo original.

### S17 · Coincidencias y avisos

**MVP · Semanas 33 a 34** · 89 h (58 / 19 / 12) · USD 2.710,00 de equipo y USD 57,23 de entorno · **USD 2.767,23**.

**Objetivo.** Explicar cada coincidencia y evitar avisos repetidos incluso tras una interrupción. **Infraestructura y verificación.** Probar unicidad, vencimiento y conciliación de escrituras inciertas.

**Sprints previos directos** S09, S12, S14, S15, S16 · **Decisiones** D06 · **Prioridad** P0 × 1 · P1 × 3.

#### B45 · Explicar las coincidencias

**P1 · E06 · Historia · MVP** · 30 h (20 / 6 / 4) · USD 920,00.

Como asesor quiero saber qué coincide con el pedido para justificar mi recomendación.

- **Requiere** B34, B42, B44, B79.
- **Aceptación 1.** Sólo se sugieren ofertas publicadas y disponibles compatibles con zona, tipo, operación, superficie y ambas cotas económicas si existen.
- **Aceptación 2.** Un precio incierto se separa para revisión. El mismo pedido obtiene idéntico conjunto elegible en catálogo y CRM con filtros equivalentes. Aplicar RN31 sobre hechos calculados por la API.
- **Trazabilidad** HU30, HU31 · RN31, RN32, RN33 · A07, A12 · H02, H10, H15 · API E06_09.
- **Origen** R2 S14 con el esfuerzo original.

#### B46 · Confirmar un aviso manualmente

**P1 · E06 · Historia · MVP** · 24 h (16 / 5 / 3) · USD 735,00.

Como vendedor quiero marcar un aviso realizado para no repetirlo entre colegas.

- **Requiere** B38, B43, B45, B81.
- **Aceptación 1.** Una acción explícita registra pedido, oferta, versión, autor y fecha. Abrir WhatsApp o copiar no genera la marca.
- **Aceptación 2.** Dos confirmaciones sobre el mismo pedido y versión dejan una sola marca. La opción sale de la lista pendiente. Al marcar, revalidar RN31 y RN33. El descarte funciona sin ZEN.
- **Trazabilidad** HU30, HU32 · RN24, RN31, RN33 · A12 · H11 · API E06_10, E06_11, E06_12.
- **Origen** R2 S14 con el esfuerzo original.

#### B47 · Revisar una rebaja o reingreso

**P1 · E06 · Historia · MVP** · 19 h (12 / 4 / 3) · USD 575,00.

Como asesor quiero ver qué cambió desde el aviso anterior para decidir si vuelvo a llamar.

- **Requiere** B44, B46, B80, D06.
- **Aceptación 1.** Una rebaja válida muestra valor anterior y actual y pide revisión. Un cambio meramente editorial no genera aviso comercial.
- **Aceptación 2.** Una reserva, retiro o baja del contacto anula el pendiente. Un reingreso se revisa según la política acordada sin envío automático. Aplicar RN33 sin modificar la clave de unicidad.
- **Trazabilidad** HU30, HU32 · RN31, RN33 · A12 · H11 · API E06_09, E06_10.
- **Origen** R2 S14 con el esfuerzo original.

#### B48 · Reintentar sin duplicaciones

**P0 · ET · Técnica · MVP** · 16 h (10 / 4 / 2) · USD 480,00.

Como operador técnico quiero recuperar tareas interrumpidas sin duplicar efectos comerciales.

- **Requiere** B46, B87.
- **Aceptación 1.** Al interrumpir y reanudar el procesamiento de una marca sólo queda un efecto por clave. Se registra cada intento.
- **Aceptación 2.** Agotados los reintentos, la tarea queda visible para conciliación y no se informa éxito. No se envían mensajes automáticos.
- **Trazabilidad** RN47, RN48 · A12 · API ET_01, E06_12.
- **Origen** R2 S14 con el esfuerzo original.

### S18 · Jornada y portales

**MVP · Semanas 35 a 36** · 85 h (54 / 18 / 13) · USD 2.575,00 de equipo y USD 57,23 de entorno · **USD 2.632,23**.

**Objetivo.** El equipo identifica pendientes, cierres incompletos y bajas por comprobar. **Infraestructura y verificación.** Separar hechos históricos de pendientes y verificar cada canal externo.

**Sprints previos directos** S11, S14, S15, S17 · **Decisiones** D07 · **Prioridad** P1 × 4.

#### B49 · Consultar cambios y pendientes

**P1 · E08 · Historia · MVP** · 25 h (16 / 5 / 4) · USD 760,00.

Como coordinador quiero ver la actividad de mi agencia para ordenar el trabajo del día.

- **Requiere** B31, B43, B46.
- **Aceptación 1.** El panel lista pedidos sin próximo paso, avisos pendientes y cambios recientes con autor, fecha y enlace al registro.
- **Aceptación 2.** Se distingue una modificación de una consulta. Los clics y borradores de mensajes no cuentan como contactos realizados.
- **Trazabilidad** HU41 · RN42 · A13 · H20 · API E08_02, E08_03.
- **Origen** R2 S15 con el esfuerzo original.

#### B50 · Revisar cierres del período

**P1 · E08 · Historia · MVP** · 24 h (16 / 5 / 3) · USD 735,00.

Como responsable quiero distinguir operaciones históricas y ventas incompletas para corregir la información.

- **Requiere** B31, B49.
- **Aceptación 1.** Al elegir un período se cuentan cierres por fecha del hecho. Una nueva oferta no cambia las ventas del período anterior.
- **Aceptación 2.** Una venta sin importe se identifica y permite abrir el registro con permiso. No suma un valor cero ni revela importes a otro rol.
- **Trazabilidad** HU39 · RN26, RN40 · A13 · H18 · API E08_01, E08_04.
- **Origen** R2 S15 con el esfuerzo original.

#### B51 · Registrar presencia por portal

**P1 · E09 · Asistida · MVP** · 19 h (12 / 4 / 3) · USD 575,00.

Como operador de Coevo quiero asociar cada aviso con su URL y responsable para verificar su vigencia.

- **Requiere** B32, B40, D07.
- **Aceptación 1.** La lista operativa distingue agencia, oferta, canal, enlace, versión revisada, responsable y próxima acción.
- **Aceptación 2.** Se clasifican avisos sin enlace o sin respuesta como pendientes. Un cambio interno no se presenta como una actualización externa.
- **Trazabilidad** HU42 · RN43 · A14 · API E09_01, E09_02, E09_03, E09_04.
- **Origen** R2 S15 con el esfuerzo original.

#### B52 · Comprobar cada baja externa

**P1 · E09 · Asistida · MVP** · 17 h (10 / 4 / 3) · USD 505,00.

Como agencia quiero saber qué avisos siguen publicados para reclamar o completar la baja.

- **Requiere** B47, B51, D07.
- **Aceptación 1.** Al retirar una oferta en dos canales se abren dos verificaciones. Resolver una con fecha y evidencia deja la otra pendiente.
- **Aceptación 2.** Una URL inaccesible o ambigua no prueba la baja. La tarea conserva responsable y se vuelve a revisar.
- **Trazabilidad** HU42 · RN43 · A14 · H05 · API E09_05, E09_06.
- **Origen** R2 S15 con el esfuerzo original.

### S19 · Conciliación y recuperación

**MVP · Semanas 37 a 38** · 83 h (54 / 18 / 11) · USD 2.525,00 de equipo y USD 57,23 de entorno · **USD 2.582,23**.

**Objetivo.** Repetir una carga sin duplicar y recuperar base y archivos en aislamiento. **Infraestructura y verificación.** Cargar planilla sin duplicar, restaurar datos y archivos y simular fallas.

**Sprints previos directos** S03, S04, S05, S09, S10, S11, S12, S13, S14, S15, S16, S17 · **Decisiones** D06, D08 · **Prioridad** P0 × 2 · P1 × 1.

#### B53 · Ensayar la carga de la planilla

**P1 · E09 · Asistida · MVP** · 25 h (16 / 5 / 4) · USD 760,00.

Como operador quiero conciliar búsquedas de origen para conservar sólo datos autorizados.

- **Requiere** B40, B42, B44, B87, D06.
- **Aceptación 1.** Con una muestra anonimizada se separan altas, coincidencias y rechazos. La suma coincide con filas recibidas y se conserva la clave de origen.
- **Aceptación 2.** Repetir el lote no duplica personas ni pedidos. No se habilita contacto ante permisos ausentes y existe reversión ensayada.
- **Trazabilidad** HU44 · RN45 · A14 · API E09_07, E09_08, E09_09, E09_10, E09_11.
- **Origen** R2 S16 con el esfuerzo original.

#### B54 · Restaurar base y archivos

**P0 · ET · Técnica · MVP** · 29 h (20 / 6 / 3) · USD 895,00.

Como operador técnico quiero recuperar una copia en aislamiento para medir la pérdida real antes del piloto.

- **Requiere** B12, B27, B31, B48, B86, B87, D08.
- **Aceptación 1.** Se restauran base, versiones de objetos y permisos. Se cotejan conteos, importes, referencias y archivos privados por agencia.
- **Aceptación 2.** Se anotan punto recuperado, duración y faltantes. Una diferencia sin explicar o una meta incumplida impide usar datos reales.
- **Trazabilidad** RN48, RN49 · A01, A05, A10 · API ET_01.
- **Origen** R2 S16 con el esfuerzo original.

#### B55 · Simular fallos parciales

**P0 · ET · Técnica · MVP** · 29 h (18 / 7 / 4) · USD 870,00.

Como operador quiero distinguir un fallo de un guardado incierto para no repetir una venta.

- **Requiere** B11, B15, B35, B38, B48, B82, B84, B85, B91, D08.
- **Aceptación 1.** En pruebas se interrumpe mapa, autenticación, API y respuesta de escritura. La lista sólo sigue si dispone de datos comprobables.
- **Aceptación 2.** Los registros correlacionan la petición sin datos privados. Se avisa al responsable y se concilia antes de reintentar un resultado incierto. Una falla de ZEN sólo detiene las decisiones que lo necesitan.
- **Trazabilidad** RN46, RN47, RN48 · A01, A07, A09 · API ET_01.
- **Origen** R2 S16 con el esfuerzo original.

### S20 · Recuperación integral

**MVP · Semanas 39 a 40** · 82 h (54 / 19 / 9) · USD 2.495,00 de equipo y USD 57,23 de entorno · **USD 2.552,23**.

**Objetivo.** Paneles y alertas probados. Restauración conjunta y control de tareas pendientes. **Infraestructura y verificación.** Medir con Prometheus y Grafana. Ensayar alertas, saturación y restauración de ZEN.

**Sprints previos directos** S04, S08, S09, S13, S16, S17, S19 · **Decisiones** D08 · **Prioridad** P0 × 3.

#### B92 · Crear paneles y alertas operativas

**P0 · ET · Habilitador · MVP** · 24 h (16 / 6 / 2) · USD 730,00.

Como guardia quiero detectar y diagnosticar demoras sin leer datos de clientes.

- **Requiere** B48, B55, B85, B87.
- **Aceptación 1.** Con Prometheus y Grafana visualizar p95, p99, errores, espera del pool, profundidad y edad de cola, intentos, retraso de réplica si existe y versión de ZEN.
- **Aceptación 2.** Provocar demora y fallo de exportación. Adjuntar alerta con responsable, procedimiento, tiempos y evidencia de normalización. Excluir datos personales y etiquetas ilimitadas.
- **Trazabilidad** RN47, RN48 · PR44 · API ET_01, E04_01.
- **Incremento R3.** Distingue la instalación de paneles y alertas de la captura inicial B85 y del ensayo B55.

#### B93 · Ensayar saturación y recuperación de colas

**P0 · ET · Habilitador · MVP** · 30 h (20 / 7 / 3) · USD 915,00.

Como soporte quiero recuperarme de una interrupción sin duplicar avisos ni cargas.

- **Requiere** B48, B53, B55, B87, B88, B91.
- **Aceptación 1.** Pausar un consumidor durante una importación, forzar vencimiento y repetir con dos agencias. Conservar un efecto por clave y el rechazo de confirmaciones tardías.
- **Aceptación 2.** Con respuesta externa incierta derivar a conciliación. Verificar que no se contacta tras una baja y que el lote pesado no consume toda la capacidad.
- **Trazabilidad** RN30, RN33, RN43, RN45, RN48 · A12, A14 · PR38, PR45 · API E06_12, E09_10, ET_01.
- **Incremento R3.** B48 trata el aviso individual. Aquí se comprueban competencia, recuperación y reparto entre clases de tarea.

#### B94 · Verificar una recuperación integral del piloto

**P0 · ET · Habilitador · MVP** · 28 h (18 / 6 / 4) · USD 850,00.

Como titular quiero comprobar que datos, objetos y decisiones pertenecen a la misma versión recuperada.

- **Requiere** B54, B78, B82, B92, B93, D08.
- **Aceptación 1.** Sobre la restauración de ensayo de B54, recuperar manifiesto JDM, conciliar trabajos y comprobar permisos, imágenes, referencias y versiones por agencia.
- **Aceptación 2.** Verificar ausencia de datos obsoletos sin caché, medir puntos y tiempos de recuperación y registrar faltantes. Cualquier diferencia sin explicar bloquea B57.
- **Trazabilidad** RN47, RN48, RN49 · A01, A05 · PR46 · API ET_01, E04_03, E06_09.
- **Incremento R3.** Se reutiliza la restauración B54 y se agrega la conciliación de políticas y efectos pendientes.

### S21 · Ensayo integral

**MVP · Semanas 41 a 42** · 54 h (34 / 12 / 8) · USD 1.630,00 de equipo y USD 57,23 de entorno · **USD 1.687,23**.

**Objetivo.** Repetir los ocho críticos y A01 a A14 con dos agencias. El video es opcional. **Infraestructura y verificación.** Repetir controles R3 y transición del inventario con la versión candidata.

**Sprints previos directos** S01, S05, S11, S14, S16, S17, S18, S19, S20 · **Decisiones** — · **Prioridad** P0 × 1 · P1 × 1.

Video bajo D09 añade 27 h y USD 830,00. El total de la ventana con video es USD 2.517,23.

#### B56 · Ensayar la transición del inventario

**P1 · E02 · Asistida · MVP** · 25 h (16 / 5 / 4) · USD 760,00.

Como responsable quiero cotejar un ensayo completo para decidir qué referencias migrar.

- **Requiere** B01, B29, B39, B53, B54.
- **Aceptación 1.** En un entorno aislado se concilian las once decisiones iniciales, estados, imágenes, ofertas y búsquedas anonimizadas con la planilla.
- **Aceptación 2.** Lo dudoso permanece oculto. El ensayo de vuelta recupera la fuente anterior sin duplicar pedidos ni reactivar retiradas.
- **Trazabilidad** HU02, HU14, HU44 · RN01, RN03, RN15, RN45 · A02, A14 · H33, H34, H35 · API E02_10, E09_10, E09_11.
- **Origen** R2 S17 con el esfuerzo original.

#### B57 · Repetir los controles del MVP

**P0 · ET · Validación · MVP** · 29 h (18 / 7 / 4) · USD 870,00.

Como responsable de calidad quiero verificar los nueve módulos juntos para impedir regresiones al integrar cambios.

- **Requiere** B17, B39, B47, B50, B52, B53, B54, B55, B82, B92, B93, B94.
- **Aceptación 1.** Se ejecutan los ocho críticos y A01 a A14 con dos agencias, dos teléfonos, reservas simultáneas y baja de permisos. Cada caso tiene evidencia.
- **Aceptación 2.** Se comprueban enlaces antiguos, cachés, QR, descargas, avisos y lista por canal. Se registran y bloquean fallos de importe, vigencia, privacidad o aislamiento. Repetir las pruebas R2 con ambas agencias y la versión candidata.
- **Trazabilidad** RN47, RN48, RN49 · A01, A02, A03, A04, A05, A06, A07, A08, A09, A10, A11, A12, A13, A14 · H47 · API Validación transversal u operación.
- **Origen** R2 S17 con el esfuerzo original.

#### B58 · Ensayar un video vertical

**P2 · E07 · Historia · Video** · 27 h (18 / 5 / 4) · USD 830,00.

Como editor quiero previsualizar una plantilla para decidir si ahorra tiempo sin alterar la ficha.

- **Requiere** B08, B27, B33, B38, D09.
- **Aceptación 1.** Con fotos permitidas y versión vigente se revisa precio, unidad, referencia y derechos. Guardar, descargar y publicar se distinguen. Un fallo de guardado queda visible.
- **Aceptación 2.** Una rebaja, retiro o cambio de fotos bloquea la exportación anterior. El punto no se mueve. Si falla la prueba se desactiva la plantilla.
- **Trazabilidad** HU33, HU34, HU35, HU37, HU38 · RN34, RN35, RN36, RN38, RN39 · A15 · H21, H22, H23, H24, H25, H31 · API E07_06, E07_07, E07_08.
- **Origen** R2 S17 con el esfuerzo original.

### S22 · Versión candidata

**MVP · Semanas 43 a 44** · 72 h (44 / 15 / 13) · USD 2.165,00 de equipo y USD 57,23 de entorno · **USD 2.222,23**.

**Objetivo.** Cerrar bloqueantes, probar la vuelta al circuito manual y decidir si iniciar el piloto. **Infraestructura y verificación.** Revisar evidencias de continuidad y aprobación del paquete. Autorizar sólo el piloto.

**Sprints previos directos** S14, S16, S18, S20, S21 · **Decisiones** D07, D08, D12, D17 · **Prioridad** P0 × 1 · P1 × 2.

Video bajo D09 añade 10 h y USD 300,00. El total de la ventana con video es USD 2.522,23.

#### B59 · Aceptar la versión candidata

**P0 · ET · Validación · MVP** · 31 h (20 / 7 / 4) · USD 940,00.

Como responsable de calidad quiero cerrar incidencias y repetir el ensayo para decidir si se habilita el piloto.

- **Requiere** B56, B57, B82, B94, D08, D12.
- **Aceptación 1.** Cada defecto bloqueante tiene prueba de corrección o aislamiento validado. Se cotejan versiones y se ejecuta la batería completa tras el último cambio.
- **Aceptación 2.** Si quedan fallos críticos, la versión no se habilita aunque finalice el sprint. Se identifica quién puede detenerla y cómo revertirla. Comprobar D12 y que cada réplica use el mismo lote. Ensayar la vuelta atrás.
- **Trazabilidad** RN47, RN48, RN49 · H47 · API Validación transversal u operación.
- **Origen** R2 S18 con el esfuerzo original.

#### B60 · Preparar la operación diaria

**P1 · E09 · Asistida · MVP** · 22 h (14 / 4 / 4) · USD 670,00.

Como operador de Coevo quiero una guía de alta, atención y baja para estimar el costo de asistir a Romero.

- **Requiere** B50, B52, B56, D07.
- **Aceptación 1.** Un operador sigue la guía en ensayo, concilia la planilla y asigna responsables por portal. Se registran minutos por tarea y por equipo.
- **Aceptación 2.** Quedan contactos de escalamiento, horario acordado y método de vuelta al circuito manual. Los canales sin responsable quedan bloqueados.
- **Trazabilidad** HU05, HU42, HU44 · RN03, RN06, RN43, RN45 · A14 · H40 · API E09_02, E09_06.
- **Origen** R2 S18 con el esfuerzo original.

#### B61 · Autorizar el ensayo con Romero

**P1 · ET · Validación · MVP** · 19 h (10 / 4 / 5) · USD 555,00.

Como responsable de producto quiero acordar las pruebas para comparar el nuevo flujo con el actual.

- **Requiere** B39, B56, B59, B60, D08, D17.
- **Aceptación 1.** Romero revisa doce casos anónimos, cuatro por tipo, criterios de exactitud, orden alternado y método de cronometraje. Se ensaya sin mensajes reales.
- **Aceptación 2.** Se documenta decisión de iniciar o aplazar, permisos de datos y soporte. Sin aprobación se sigue en entorno sintético.
- **Trazabilidad** HU01, HU02 · RN01, RN02, RN03 · A02, A09, A14 · API Validación transversal u operación.
- **Origen** R2 S18 con el esfuerzo original.

#### B62 · Verificar el ensayo opcional

**P2 · E07 · Validación · Video** · 10 h (6 / 2 / 2) · USD 300,00.

Como responsable quiero decidir si incluir una plantilla en el piloto para medir su utilidad.

- **Requiere** B58, B59, D09.
- **Aceptación 1.** Se prueba la pieza con datos ficticios, sin imágenes y con precio cambiado. Se verifica que exportar no publique ni cambie el mapa.
- **Aceptación 2.** Sin autorización o ante un defecto se mantiene desactivada y se repite la prueba del flujo principal. El piloto puede continuar sin video.
- **Trazabilidad** HU33, HU35 · RN34, RN35, RN36 · A15 · API E07_07, E07_08.
- **Origen** R2 S18 con el esfuerzo original.

### S23 · Piloto con Romero

**Piloto · Semanas 45 a 46** · 43 h (20 / 11 / 12) · USD 1.220,00 de equipo y USD 57,23 de entorno · **USD 1.277,23**.

**Objetivo.** Comparar doce casos en diez días hábiles y decidir si se justifica ampliar el servicio. **Infraestructura y verificación.** Medir 12 respuestas y registrar demoras observadas sin activar servicios opcionales.

**Sprints previos directos** S22 · **Decisiones** D10 · **Prioridad** P1 × 2.

Video bajo D09 añade 8 h y USD 230,00. El total de la ventana con video es USD 1.507,23.

#### B63 · Comparar doce respuestas

**P1 · E04 · Validación · Piloto** · 25 h (12 / 7 / 6) · USD 710,00.

Como responsable de Romero quiero comparar resultados equivalentes para comprobar el ahorro de tiempo.

- **Requiere** B61, D10.
- **Aceptación 1.** Durante diez días hábiles se miden desde lectura hasta respuesta correcta, repeticiones, fallos y minutos de asistencia en ambos métodos.
- **Aceptación 2.** Se informa la mediana de casos resueltos por ambos, sus exclusiones y los errores. Si faltan casos se amplía la muestra sin declarar éxito.
- **Trazabilidad** HU01, HU02 · RN01, RN02, RN03, RN47 · A07, A08, A09 · API E04_02, E04_06.
- **Origen** R2 S19 con el esfuerzo original.

#### B64 · Decidir la continuidad

**P1 · E09 · Validación · Piloto** · 18 h (8 / 4 / 6) · USD 510,00.

Como responsable de producto quiero conocer el costo y la disposición a pagar para decidir si conviene ampliar el servicio.

- **Requiere** B63, B60, D10.
- **Aceptación 1.** Se cotejan tiempos de ambos equipos, pendientes, demoras por canal y decisión de pago sobre alta, abono y soporte por separado.
- **Aceptación 2.** Se registra avanzar, ajustar o detener, con evidencia y responsable. Una opinión favorable sola no habilita producción.
- **Trazabilidad** HU42, HU44 · RN03, RN43, RN45 · A11, A12, A13, A14 · H40 · API E09_02, E08_01.
- **Origen** R2 S19 con el esfuerzo original.

#### B65 · Medir la pieza de prueba

**P2 · E07 · Validación · Video** · 8 h (4 / 2 / 2) · USD 230,00.

Como editor quiero comparar el trabajo manual y la plantilla para decidir si seguir invirtiendo.

- **Requiere** B61, B62, D09.
- **Aceptación 1.** Se registran minutos y correcciones por pieza aprobada, manteniendo idénticos material y versión comercial.
- **Aceptación 2.** La prueba se detiene ante exposición o precio incorrecto. Sin evidencia suficiente se mantiene fuera de la versión principal.
- **Trazabilidad** HU33, HU35 · RN34, RN35, RN36 · A15 · API E07_08.
- **Origen** R2 S19 con el esfuerzo original.

### S24 · Medición y registros

**Producción · Semanas 47 a 48** · 87 h (56 / 19 / 12) · USD 2.640,00 de equipo y USD 184,34 de entorno · **USD 2.824,34**.

**Objetivo.** Comparar con carga prevista, medir SQL frente a Redis y centralizar logs. **Infraestructura y verificación.** Medir una mezcla concurrente con y sin Redis y probar registros centralizados.

**Sprints previos directos** S04, S13, S20, S23 · **Decisiones** D11 · **Prioridad** P1 × 3.

#### B66 · Dimensionar la demanda

**P1 · ET · Validación · Producción** · 24 h (14 / 5 / 5) · USD 715,00.

Como responsable del servicio quiero acordar carga y objetivos para dimensionar la operación fuera del piloto.

- **Requiere** B64, B92, D11.
- **Aceptación 1.** Se documenta demanda prevista, presupuesto, guardia, jurisdicción de datos y límites de interrupción. Se registra la validación adicional con otras dos agencias o la decisión de aplazar.
- **Aceptación 2.** Un ensayo repetible de búsquedas y escrituras registra latencias, errores y saturación. Se exige aprobación antes de contratar.
- **Trazabilidad** RN48, RN50 · API Validación transversal u operación.
- **Origen** R2 S20 con el esfuerzo original.

#### B95 · Comparar SQL directo y Redis con tráfico representativo

**P1 · ET · Habilitador · Producción** · 39 h (26 / 9 / 4) · USD 1.190,00.

Como responsable de plataforma quiero decidir con evidencia qué vale la pena acelerar.

- **Requiere** B66, B90, B91, B92, D11.
- **Aceptación 1.** Repetir la misma mezcla de búsquedas, ediciones y retiros en frío, caliente y sin Redis, con concurrencia prevista. Registrar p95, p99, CPU por solicitud, errores y costo.
- **Aceptación 2.** Verificar paridad, generación desactualizada y presión sobre SQL al perder la caché. Si no mejora, presentar evidencia para continuar con SQL directo.
- **Trazabilidad** RN16, RN23, RN47, RN50 · A07, A08 · PR47 · API E04_01, E04_02, E02_13.
- **Incremento R3.** B66 releva demanda. B95 compara alternativas con la aplicación y carga objetivo. El laboratorio sintético no reemplaza esta prueba.

#### B96 · Centralizar registros de operación

**P1 · ET · Habilitador · Producción** · 24 h (16 / 5 / 3) · USD 735,00.

Como guardia quiero correlacionar fallos entre réplicas sin copiar datos privados.

- **Requiere** B66, B85, B92, D11.
- **Aceptación 1.** Configurar Loki u otro destino equivalente bajo una política de acceso y retención aprobada. Vincular logs con trazas por ID técnico.
- **Aceptación 2.** Probar rotación, límite de tamaño y caída del destino. Evitar credenciales, teléfonos y textos comerciales en registros. Documentar consumo.
- **Trazabilidad** RN47, RN50 · PR35 · API ET_01.
- **Incremento R3.** Agrega búsqueda centralizada sobre las señales ya producidas en B85 y B92.

### S25 · Distribución y capacidad

**Producción · Semanas 49 a 50** · 76 h (54 / 16 / 6) · USD 2.360,00 de equipo y USD 184,34 de entorno · **USD 2.544,34**.

**Objetivo.** Verificar presupuesto, drenaje y atención con una réplica menos. **Infraestructura y verificación.** Distribuir réplicas, comprobar drenaje, cupos y capacidad tras perder un host.

**Sprints previos directos** S24 · **Decisiones** D11 · **Prioridad** P0 × 2.

#### B67 · Distribuir los servicios

**P0 · ET · Técnica · Producción** · 50 h (38 / 10 / 2) · USD 1.580,00.

Como responsable técnico quiero réplicas en máquinas distintas para sostener el servicio al perder una.

- **Requiere** B66, B95, B96, D11.
- **Aceptación 1.** La entrada y las réplicas de web y API conservan capacidad tras perder un host. Las pruebas de salud apartan las instancias no aptas.
- **Aceptación 2.** Se mide la vuelta a servicio normal con carga acordada. La referencia propuesta es menos de 60 segundos sin rutas a datos de prueba.
- **Trazabilidad** RN46, RN50 · API Validación transversal u operación.
- **Origen** R2 S20 con el esfuerzo original.

#### B97 · Validar el presupuesto al perder una réplica

**P0 · ET · Habilitador · Producción** · 26 h (16 / 6 / 4) · USD 780,00.

Como responsable técnico quiero saber si sobreviven las operaciones prioritarias después de una conmutación.

- **Requiere** B67, B95, B96, D11.
- **Aceptación 1.** Recalcular máximos de conexiones y cupos considerando réplicas simultáneas de una entrega y pérdida de un host. Probar apagado gradual y drenaje de tareas.
- **Aceptación 2.** Registrar saturación, demoras y recuperación. Si se agota la reserva necesaria, detener la promoción y ajustar antes de las pruebas de datos.
- **Trazabilidad** RN46, RN47, RN50 · PR48 · API E04_01, ET_01.
- **Incremento R3.** B67 distribuye servicios. Se agregan las comprobaciones de presupuesto y drenaje simultáneo.

### S26 · Continuidad de datos

**Producción · Semanas 51 a 52** · 74 h (52 / 15 / 7) · USD 2.295,00 de equipo y USD 184,34 de entorno · **USD 2.479,34**.

**Objetivo.** Ensayar conmutación y recuperación de objetos y datos en dominios distintos. **Infraestructura y verificación.** Conmutar el líder, aislar el nodo anterior y restaurar base y objetos.

**Sprints previos directos** S19, S25 · **Decisiones** D11 · **Prioridad** P0 × 2.

#### B68 · Conmutar PostgreSQL y PostGIS

**P0 · ET · Técnica · Producción** · 44 h (32 / 9 / 3) · USD 1.375,00.

Como operador quiero un único escritor tras una falla para proteger cierres y reservas confirmados.

- **Requiere** B67, B54, B97, D11.
- **Aceptación 1.** Se aísla el primario anterior y se comprueba un único escritor, extensión espacial y recuento de operaciones confirmadas.
- **Aceptación 2.** En la pérdida de un nodo se ensaya conmutación en hasta cinco minutos con cero confirmadas perdidas. Sin garantías se suspenden escrituras.
- **Trazabilidad** RN48, RN50 · PR48 · API Validación transversal u operación.
- **Origen** R2 S21 con el esfuerzo original.

#### B69 · Recuperar datos y objetos

**P0 · ET · Técnica · Producción** · 30 h (20 / 6 / 4) · USD 920,00.

Como operador quiero restaurar fuera del dominio afectado para recuperarme de corrupción o pérdida del clúster.

- **Requiere** B67, B54, B97, D11.
- **Aceptación 1.** Se ensaya recuperar la base hasta un punto con pérdida máxima propuesta de 15 minutos y reponer el servicio en hasta cuatro horas.
- **Aceptación 2.** Se cotejan fotos y permisos bajo la meta propia acordada para objetos. Una inconsistencia impide reabrir las descargas.
- **Trazabilidad** RN48, RN49, RN50 · API Validación transversal u operación.
- **Origen** R2 S21 con el esfuerzo original.

### S27 · Fallas y reversión

**Producción · Semanas 53 a 54** · 74 h (52 / 15 / 7) · USD 2.295,00 de equipo y USD 184,34 de entorno · **USD 2.479,34**.

**Objetivo.** Medir incidentes bajo carga y probar la vuelta a la ruta anterior. **Infraestructura y verificación.** Simular fallas bajo carga, operación incierta, migración y vuelta atrás.

**Sprints previos directos** S19, S21, S24, S25, S26 · **Decisiones** — · **Prioridad** P0 × 2.

#### B70 · Probar fallos bajo carga

**P0 · ET · Técnica · Producción** · 39 h (28 / 8 / 3) · USD 1.215,00.

Como operador quiero comprobar el comportamiento degradado antes de cambiar el tráfico real.

- **Requiere** B68, B69, B55, B95, B97.
- **Aceptación 1.** Con carga aceptada se retira un componente por vez y se comprueban conmutación, alertas, tiempos y conciliación de comandos inciertos.
- **Aceptación 2.** Se registran interrupciones y escrituras detenidas. Cualquier duplicación, acceso cruzado o pérdida de confirmadas bloquea el cambio.
- **Trazabilidad** RN47, RN48, RN50 · PR48 · API Validación transversal u operación.
- **Origen** R2 S22 con el esfuerzo original.

#### B71 · Ensayar migración y vuelta

**P0 · ET · Técnica · Producción** · 35 h (24 / 7 / 4) · USD 1.080,00.

Como responsable técnico quiero revertir el cambio de tráfico sin perder datos para limitar el impacto de errores.

- **Requiere** B68, B69, B56.
- **Aceptación 1.** Se ensaya con copia controlada, se detienen escrituras conflictivas, se comparan referencias y se revierte la ruta de entrada.
- **Aceptación 2.** Se reconcilian cambios recibidos durante la transición y se documentan punto de corte y autoridad de reversión.
- **Trazabilidad** RN46, RN48, RN50 · API Validación transversal u operación.
- **Origen** R2 S22 con el esfuerzo original.

### S28 · Salida por grupos

**Producción · Semanas 55 a 56** · 74 h (52 / 15 / 7) · USD 2.295,00 de equipo y USD 184,34 de entorno · **USD 2.479,34**.

**Objetivo.** Obtener autorización y habilitar sólo al grupo acordado. **Infraestructura y verificación.** Verificar guardia y permiso de tráfico antes de habilitar un grupo.

**Sprints previos directos** S27 · **Decisiones** D11, D18 · **Prioridad** P0 × 2.

#### B72 · Aceptar la salida restringida

**P0 · ET · Validación · Producción** · 39 h (26 / 9 / 4) · USD 1.190,00.

Como responsable de la entrega quiero evidencias de recuperación y negocio para autorizar el primer grupo.

- **Requiere** B70, B71, D11.
- **Aceptación 1.** Se reejecutan los controles de B57 con el entorno distribuido. Hay evidencia de tiempos, presupuesto, guardia y plan de vuelta.
- **Aceptación 2.** La decisión humana queda fechada. Un umbral incumplido o una revisión pendiente mantiene el tráfico anterior.
- **Trazabilidad** RN47, RN50 · API Validación transversal u operación.
- **Origen** R2 S23 con el esfuerzo original.

#### B73 · Habilitar por grupos

**P0 · ET · Técnica · Producción** · 35 h (26 / 6 / 3) · USD 1.105,00.

Como operador quiero activar primero un grupo autorizado para contener el impacto de un incidente.

- **Requiere** B72, D11, D18.
- **Aceptación 1.** Se habilita sólo el grupo aprobado y se reconcilian operaciones, latencia, descargas y consultas con la fuente de referencia.
- **Aceptación 2.** Ante un criterio de parada se interrumpe el despliegue y se ejecuta la vuelta ensayada antes de sumar agencias.
- **Trazabilidad** RN46, RN48, RN50 · API Validación transversal u operación.
- **Origen** R2 S23 con el esfuerzo original.

### S29 · Observación operativa

**Producción · Semanas 57 a 58** · 26 h (12 / 7 / 7) · USD 735,00 de equipo y USD 184,34 de entorno · **USD 919,34**.

**Objetivo.** Tras dos semanas observadas, decidir si expandir o volver atrás. **Infraestructura y verificación.** Medir incidentes y costos reales. Confirmar continuidad o revertir por grupo.

**Sprints previos directos** S28 · **Decisiones** D11, D18 · **Prioridad** P0 × 1.

#### B74 · Observar y decidir la expansión

**P0 · ET · Validación · Producción** · 26 h (12 / 7 / 7) · USD 735,00.

Como titular del servicio quiero revisar dos semanas de operación para decidir si incorporo más agencias.

- **Requiere** B73, D11, D18.
- **Aceptación 1.** Se revisan diez días hábiles de incidentes, tiempos de recuperación, costos y pendientes sin extrapolar a una caída regional.
- **Aceptación 2.** Se firma ampliar, mantener limitado o revertir. Una falla crítica reabre su control y pospone la expansión.
- **Trazabilidad** RN47, RN48, RN50 · API Validación transversal u operación.
- **Origen** R2 S24 con el esfuerzo original.

### S30 · Opciones de conexión y CDN

**Opciones · Semanas 59 a 60** · 66 h (44 / 15 / 7) · USD 2.015,00 de equipo y USD 184,34 de entorno · **USD 2.199,34**.

**Objetivo.** Sólo ejecutar opciones aprobadas. Medir PgBouncer y CDN por separado. **Infraestructura y verificación.** Habilitar sólo lo autorizado por D13 y D14. Mantener SQL y origen como alternativa.

**Sprints previos directos** S09, S24, S25, S29 · **Decisiones** D13, D14 · **Prioridad** P2 × 2.

#### B98 · Evaluar y habilitar PgBouncer si hay presión

**P2 · ET · Habilitador · Opciones** · 36 h (24 / 8 / 4) · USD 1.100,00.

Como operador quiero reducir conexiones físicas si el pool de la API ya no alcanza.

- **Requiere** B74, B95, B97, D13.
- **Aceptación 1.** Comparar los dos modos aceptables para el cliente. En agrupación transaccional comprobar contexto local, sentencias y cambio de agencia con conexiones reutilizadas.
- **Aceptación 2.** Retirar el intermediario y medir recuperación. Rechazar si hay acceso cruzado, esperas peores o pérdida de trazabilidad.
- **Trazabilidad** RN05, RN46, RN50 · A01 · PR34 · API ET_01, E01_01.
- **Incremento R3.** Condicionado a saturación demostrada. El pool local de B84 sigue siendo necesario.

#### B99 · Distribuir recursos públicos inmutables por CDN

**P2 · E07 · Historia · Opciones** · 30 h (20 / 7 / 3) · USD 915,00.

Como visitante quiero descargar recursos estáticos repetidos sin cargar el origen.

- **Requiere** B74, B86, D14.
- **Aceptación 1.** Servir sólo recursos públicos con versión, por ejemplo scripts y estilos. Excluir originales, fotos revocables, fichas, consultas y sesiones.
- **Aceptación 2.** Verificar versiones, caché fría, retiro del CDN y retorno al origen. Confirmar que una URL de foto revocada sigue cerrada.
- **Trazabilidad** RN14, RN49, RN50 · A05 · PR49 · API E04_03, E07_04.
- **Incremento R3.** Sólo si transferencia y latencia lo justifican. No reemplaza el almacenamiento privado.

### S31 · Opciones de Redis

**Opciones · Semanas 61 a 62** · 77 h (52 / 18 / 7) · USD 2.355,00 de equipo y USD 184,34 de entorno · **USD 2.539,34**.

**Objetivo.** Decisiones independientes sobre contadores y una caché demostrablemente útil. **Infraestructura y verificación.** D15 coordina cupos y D16 trata una caché. Ninguna condiciona el piloto.

**Sprints previos directos** S13, S24, S29 · **Decisiones** D15, D16 · **Prioridad** P2 × 2.

#### B100 · Coordinar límites de carga con Redis

**P2 · ET · Habilitador · Opciones** · 33 h (22 / 8 / 3) · USD 1.005,00.

Como operador quiero que las réplicas compartan un presupuesto de trabajo pesado por agencia.

- **Requiere** B74, B91, B95, D15.
- **Aceptación 1.** Probar contador atómico por agencia, función y ventana con vencimiento y límites. Separar de claves expulsables. No usar para pagos, permisos ni estado del inventario.
- **Aceptación 2.** Al desconectar Redis, aplicar límite local conservador cuando sea aproximado o suspender sólo la tarea estricta con 503. Comprobar continuidad de retiros.
- **Trazabilidad** RN46, RN47, RN50 · PR50 · API E07_01, E09_07.
- **Incremento R3.** Independiente de la caché. Se activa sólo cuando varias réplicas necesitan coordinar capacidad.

#### B101 · Activar una caché sólo en el caso aprobado

**P2 · ET · Habilitador · Opciones** · 44 h (30 / 10 / 4) · USD 1.350,00.

Como titular quiero habilitar un único caso medido sin afectar la vigencia de las ofertas.

- **Requiere** B74, B95, D16.
- **Aceptación 1.** Elegir un agregado histórico o una página de IDs. Aplicar clave por agencia y filtros, generación transaccional, TTL, presupuesto de memoria y capacidad de apagar por función.
- **Aceptación 2.** Probar cambio entre lectura y uso, pérdida de Redis, restauración y base caída. Mantener validación en SQL y desactivar si hay regresiones. El mapa queda directo por defecto.
- **Trazabilidad** RN16, RN23, RN47, RN50 · A07 · PR51, PR52 · API E04_01, E08_01.
- **Incremento R3.** Se estima una sola función elegida con evidencia. Una segunda función requiere otra estimación.

