# Coevo Inmobiliarias | Backlog del MVP para Romero

Propuesta de trabajo del 25 de diciembre de 2026 basada en la revisión [21a9866](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730). No acredita ejecución ni aprobación. Los casos de prueba usan datos ficticios o anonimizados.

## Decisión de alcance

Planificar **16 sprints de dos semanas para preparar el MVP y uno más para validarlo**. Son 60 trabajos antes del piloto y dos de validación con Romero. La base supone 34 semanas y 1.376 horas de equipo. B58, B62 y B65 son tres trabajos de video opcionales dentro de las mismas semanas. B66 a B74 sólo se inician si se aprueba pasar a producción distribuida.

| Tramo | Ventana | Trabajos | Desarrollo h | Calidad h | Producto h | Total h |
| --- | --- | --- | --- | --- | --- | --- |
| MVP | S01 a S16 | 60 | 846 | 282 | 205 | 1333 |
| Piloto | S17 | 2 | 20 | 11 | 12 | 43 |
| Base | S01 a S17 sin video | 62 | 866 | 293 | 217 | 1376 |
| Video | S15 a S17 opcional | 3 | 28 | 9 | 8 | 45 |
| Producción | S18 a S22 condicionada | 9 | 220 | 67 | 35 | 322 |
| Todo | S01 a S22 con video | 74 | 1114 | 369 | 260 | 1743 |

La base contiene **37 historias de entrega, 8 trabajos asistidos, 9 técnicos y 8 de validación**. Los 44 relatos de origen tienen otra granularidad. Se conservan 31 completos, 4 parciales, 3 asistidos, 2 de prueba y 4 diferidos. La estimación se asigna al trabajo B, una única vez.

## Estimación y criterio de entrega

### Cómo leer los códigos

E01 a E09 son las épicas de los nueve módulos. ET agrupa trabajo transversal. B identifica una unidad estimable. HU y RN remiten al análisis funcional. A01 a A15 son requisitos de producto. H identifica hallazgos de auditoría. D identifica decisiones a resolver.

### Cómo se prioriza

P0 bloquea el tramo en el que se encuentra. P1 es obligatorio dentro de ese tramo. P2 se puede retirar sin perder el circuito principal. Los ocho críticos originales ocupan B01 a B08. Los demás P0 son controles de entrega propuestos.

### Qué incluye el esfuerzo

Las horas son horas-persona. D/Q/P indica desarrollo y operaciones, calidad y producto. Incluye diseño funcional, implementación, revisión, pruebas y aceptación. Las tareas técnicas y asistidas también consumen capacidad. Las horas del cliente y esperas de proveedores quedan fuera.

### Cuánta capacidad se supone

El anexo de arquitectura supone 30, 10 y 8 horas semanales por rol. En diez días hábiles caben 60, 20 y 16 horas. Los roles trabajan en paralelo y no se compensan. Dependen de su disponibilidad real. La ventana supone aprobaciones a tiempo, sin fecha de inicio ni feriados definidos.

### Cómo se estimó

Se conservan las 144 h de F0 y las 322 h de F5. Se reestimó por trabajo el resto del MVP. B09 agrega la verificación conjunta. La base de 1.376 h reemplaza para este alcance las 1.235 h de F0 a F4 del anexo. La diferencia es 141 h, incluyendo el piloto. No sumar ambos planes.

### Cómo ajustar el plazo

Ajustar las horas al terminar S02 y S04 según el esfuerzo efectivo por rol. Con un 20 % más de desarrollo y el mismo equipo, el MVP requiere como mínimo 17 sprints por ese rol, frente a los 16 propuestos. Reordenar dependencias y añadir el piloto. La reserva monetaria del plan previo no es tiempo disponible.

### Antes de empezar

Acordar el responsable del trabajo, los datos de prueba y las decisiones D aplicables. Exigir autorización explícita antes de desarrollar cambios de autenticación, seguridad o auditoría y revisar planes de datos y recuperación antes de ejecutarlos.

### Orden dentro del sprint

Los prerrequisitos directos deben acreditarse antes de iniciar su dependiente. Los elementos independientes pueden avanzar en paralelo. Una demora mueve sus dependientes. La capacidad por rol es un límite, no una simulación diaria.

### Para aceptar un trabajo

Demostrar sus dos criterios y las reglas asociadas en entorno de ensayo. Guardar evidencia, versión, responsable y resultado. Para software, exigir revisión, pruebas de regresión e integración, aislamiento entre agencias y documentación de reversión si cambia datos.

### Qué bloquea el piloto

No admitir precios incorrectos, accesos cruzados, exposición de datos privados ni ofertas retiradas como vigentes. Verificar que el sistema se recupera, que las decisiones están resueltas y que Romero autorizó la prueba. Sin ello, continuar con datos sintéticos.

### Cómo medir valor

Durante diez días hábiles comparar doce pedidos anonimizados con planilla y WhatsApp, cuatro por tipo. Alternar el orden y medir hasta tener una respuesta correcta lista. Proponer 30 % menos de tiempo mediano en casos comparables sin más fallos. Si la base es cero, informar segundos.

### Cómo decidir

Medir el tiempo de ambas partes, las bajas externas pendientes y la decisión concreta de pago. Un caso incompleto se informa aparte. Si el beneficio depende de soporte no cubierto, ajustar el servicio. Sólo después considerar la validación con otras dos agencias y el despliegue gradual.

## Épicas y salida esperada

| Épica | Módulo | Nombre | Objetivo | Criterio de salida | Base h | Video h | Producción h |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ET | Transversal | Plataforma y validación | Conseguir un entorno recuperable y una decisión de lanzamiento respaldada por pruebas. | Se demuestra recuperación y se documenta la autorización del tramo correspondiente. | 248 | 0 | 322 |
| E01 | M01 | Acceso por inmobiliaria | Permitir que cada equipo trabaje sólo con su cartera y su marca. | Revocar acceso y repetir el caso con una referencia igual en otra agencia. | 99 | 0 | 0 |
| E02 | M02 | Inventario y publicación | Mantener una fuente confirmada para cada negocio. | Modificar un borrador mientras la ficha autorizada sigue intacta y retirarla sin dejar una oferta activa. | 241 | 0 | 0 |
| E03 | M03 | Ubicación y loteos | Ubicar campo, casa y lote con el nivel de detalle permitido. | Diferenciar parcela, acceso y área ofrecida sin revelar el punto privado. | 104 | 0 | 0 |
| E04 | M04 | Catálogo y respuesta comercial | Resolver una consulta móvil sin reconstruir la ficha. | Buscar, abrir, preparar texto y frenar un envío obsoleto al cambiar el estado desde otro dispositivo. | 212 | 0 | 0 |
| E05 | M05 | Disponibilidad y operaciones | Impedir negocios incompatibles y conservar el historial. | Resolver dos reservas simultáneas y reofertar tras un cierre sin alterar sus cifras. | 94 | 0 | 0 |
| E06 | M06 | Interesados y seguimiento | Asignar cada pedido y ofrecer sólo opciones explicables. | Justificar una sugerencia, confirmar un aviso y respetar la baja sin nuevas notificaciones. | 159 | 0 | 0 |
| E07 | M07 | Contenido y archivos | Difundir material autorizado sin arrastrar precios anteriores. | Revocar fotos y cortar el acceso. La plantilla optativa tiene aceptación separada. | 56 | 45 | 0 |
| E08 | M08 | Panel de control | Ver qué falta atender y entender qué se cerró en el período. | Navegar a pedidos y cierres incompletos y conservar el registro de una venta tras reofertar. | 49 | 0 | 0 |
| E09 | M09 | Operación e integraciones | Trasladar búsquedas y controlar los avisos de cada portal con asistencia. | Repetir la conciliación sin duplicados y acreditar por separado las bajas externas. | 114 | 0 | 0 |

## Dependencias principales

Los enlaces del diagrama sintetizan hitos. El detalle de cada trabajo y la hoja Previas son la referencia para ejecutar.

```mermaid
flowchart TD
  A["S01 y S02 · Contener ocho críticos"] --> B["S03 y S04 · API y permisos por agencia"]
  B --> C["S05 y S06 · Oferta y ubicación"]
  C --> D["S07 y S08 · Fotos, autorización y estados"]
  D --> E["S09 y S10 · Consultar y responder"]
  E --> F["S11 y S12 · Pedidos y avisos"]
  F --> G["S13 · Resumen y portales"]
  F --> H["S14 · Conciliación y recuperación"]
  G --> I["S15 y S16 · Aceptar la versión"]
  H --> I
  I --> J["S17 · Piloto de diez días"]
  E -.-> K["S15 a S17 · Video opcional"]
  J --> L{"¿Hay evidencia y autorización?"}
  L -->|Sí| M["S18 a S22 · Producción distribuida"]
  L -->|Pendiente| N["Revisar alcance y repetir validación"]
```

## Capacidad por sprint

Las tres columnas de rol y el total máximo incluyen el ensayo opcional si corresponde. El total sin video excluye P2. Las semanas son relativas al inicio y suponen tramos consecutivos. La producción se muestra por separado.

| Sprint | Semanas | Objetivo | D h | Q h | P h | Sin video h | Video h | Máximo h |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S01 | 1 a 2 | Inventario, demos y cierres | 42 | 14 | 15 | 71 | 0 | 71 |
| S02 | 3 a 4 | Precio rural y vigencia | 58 | 20 | 13 | 91 | 0 | 91 |
| S03 | 5 a 6 | Base técnica reproducible | 56 | 18 | 15 | 89 | 0 | 89 |
| S04 | 7 a 8 | Agencias y acceso | 56 | 19 | 12 | 87 | 0 | 87 |
| S05 | 9 a 10 | Borrador comercial | 58 | 19 | 13 | 90 | 0 | 90 |
| S06 | 11 a 12 | Geografía y lotes | 56 | 18 | 13 | 87 | 0 | 87 |
| S07 | 13 a 14 | Fotos y revisión | 54 | 18 | 12 | 84 | 0 | 84 |
| S08 | 15 a 16 | Publicación y disponibilidad | 58 | 19 | 14 | 91 | 0 | 91 |
| S09 | 17 a 18 | Catálogo desde el celular | 56 | 19 | 12 | 87 | 0 | 87 |
| S10 | 19 a 20 | Respuesta por WhatsApp | 54 | 18 | 15 | 87 | 0 | 87 |
| S11 | 21 a 22 | Consultas y responsables | 54 | 18 | 14 | 86 | 0 | 86 |
| S12 | 23 a 24 | Coincidencias y avisos | 58 | 19 | 12 | 89 | 0 | 89 |
| S13 | 25 a 26 | Jornada y portales | 54 | 18 | 13 | 85 | 0 | 85 |
| S14 | 27 a 28 | Conciliación y recuperación | 54 | 18 | 11 | 83 | 0 | 83 |
| S15 | 29 a 30 | Ensayo integral | 52 | 17 | 12 | 54 | 27 | 81 |
| S16 | 31 a 32 | Versión candidata | 50 | 17 | 15 | 72 | 10 | 82 |
| S17 | 33 a 34 | Piloto con Romero | 24 | 13 | 14 | 43 | 8 | 51 |
| S18 | 35 a 36 | Carga y distribución | 52 | 15 | 7 | 74 | 0 | 74 |
| S19 | 37 a 38 | Continuidad de datos | 52 | 15 | 7 | 74 | 0 | 74 |
| S20 | 39 a 40 | Fallas y reversión | 52 | 15 | 7 | 74 | 0 | 74 |
| S21 | 41 a 42 | Salida por grupos | 52 | 15 | 7 | 74 | 0 | 74 |
| S22 | 43 a 44 | Observación operativa | 12 | 7 | 7 | 26 | 0 | 26 |

## Insumos y decisiones

Son propuestas para validar. Si una decisión involucra resultados del propio trabajo, acordar al inicio la política, la persona autorizada y la fuente. La evidencia del resultado se registra al finalizar.

| ID | Quién valida | Qué resolver | Trabajo afectado | Si falta acuerdo |
| --- | --- | --- | --- | --- |
| D01 | Producto y Romero | Vigencia de cada referencia, formato monetario, reservas, permisos de cierre y cambio de operación. | B01, B03, B04 | Ocultar referencias dudosas. Detener la regla sin acuerdo. |
| D02 | Responsable técnico | Entorno aislado, copia sintética, muestra geográfica, restauración y autorización técnica de cambios sensibles. | B02, B08, B10, B12 | Trabajar sólo con pruebas locales permitidas. |
| D03 | Romero y Coevo | Roles y permisos aprobados, marca, canal, agencia de ensayo, configuración de Clerk y autorización de implementación de acceso. | B13, B14, B15, B16 | No abrir el panel sin atribuciones verificadas. |
| D04 | Romero y producto | Campos mínimos por tipo, superficie comparable, moneda, límites, derechos de fotos, precisión pública y quién aprueba. | B18, B20, B22, B23, B24, B25, B28, B29 | Mantener el borrador privado. |
| D05 | Responsable comercial | Qué se ve al reservar, cuándo liberar, cierres directos admitidos, impresión y texto de respuesta por estado. | B30, B31, B32, B33, B36, B37 | Suspender las acciones dudosas. No exponer montos. |
| D06 | Romero y Coevo | Muestra anonimizada, permisos, conservación, duplicados, reingresos y rebajas que justifican revisión. | B40, B41, B42, B44, B47, B53 | No cargar contactos reales ni activar avisos. |
| D07 | Operación de Coevo | Canales utilizados, acceso autorizado, responsable, comprobante y plazo de revisión por portal. | B51, B52, B60 | Dejar la tarea pendiente por canal. |
| D08 | Responsable del servicio | Aceptar metas de recuperación, política de copias y datos, soporte, reversión y autorización escrita del piloto. | B54, B55, B59, B61 | Continuar con simulaciones y sin tráfico real. |
| D09 | Agencia y editor | Derechos y autorización para ensayar una plantilla vertical. | B58, B62, B65 | Quitar las tres tareas P2 sin mover la fecha base. |
| D10 | Producto y Romero | Doce casos, disponibilidad del equipo, comparación, costo de asistencia y condiciones de pago. | B63, B64 | Extender el piloto si faltan observaciones. |
| D11 | Titular del servicio | Demanda, otras dos agencias, presupuesto, guardia, proveedor, aprobación de objetivos y del cambio de tráfico. | B66, B67, B68, B69, B72, B73, B74 | No contratar ni migrar tráfico automáticamente. |

## Reglas de disponibilidad

| Situación | Catálogo | Enlace existente | Ofrecer |
| --- | --- | --- | --- |
| Borrador u oculta | Fuera del mapa y la lista | Sin datos públicos | Bloquear |
| Publicada y disponible | En mapa o lista autorizada | Ficha y consulta | Permitir tras validar |
| Publicada y reservada | Fuera de disponibles | Reserva sin oferta activa | Pausar |
| Cierre publicado | Fuera de disponibles | Cierre sin importe privado | Bloquear |
| Retirada | Fuera de todos los listados | Mensaje neutro de baja | Bloquear |

## Casos y controles de salida

### Campo

50 ha a USD 2.000 por hectárea dan USD 100.000. Debe quedar fuera con un tope total de USD 5.000. Probar también el límite exacto, presupuesto por hectárea, falta de superficie y monedas diferentes.

### Casa

El lunes se comparte el enlace. El viernes otro operador reserva mientras se prepara una respuesta. La ficha indica la reserva y se bloquea el nuevo ofrecimiento. Un texto ya enviado por WhatsApp no se puede reescribir desde Coevo.

### Lote

Dos personas intentan reservar la misma unidad. Sólo una obtiene confirmación. Tras vender y volver a ofrecer, la nueva referencia no hereda la reserva ni reemplaza la venta anterior. El resto de lotes permanece igual.

### Protección de datos

Repetir la referencia en dos agencias y comprobar búsquedas, cambios y fotos. Con ubicación aproximada, revisar datos de respuesta, material descargable y mensaje. No mostrar el punto privado.

### Continuidad

Probar lista sin proveedor de mapas, cierre de acceso privado sin sesión verificable y recuperación aislada. En producción se propone recuperar la aplicación en menos de 60 segundos ante una pérdida de host y la base en hasta cinco minutos ante una falla de nodo, sin perder confirmadas.

### Límites de salida

Ante pérdida del clúster, validar hasta 15 minutos de pérdida en base y cuatro horas para recuperar el servicio. Acordar aparte la meta de archivos. Son objetivos pendientes de medición. Compose local no acredita alta disponibilidad ni continuidad regional.

## Backlog detallado por sprint

### S01 | Inventario, demos y cierres

**Preparación del MVP. Semanas 1 a 2.** Cuatro críticos probados. Ninguna referencia dudosa sale al público. Esfuerzo sin video de 71 h.

#### B01 | Decidir las once referencias

**P0 · M02 / E02 · Asistida · MVP · 17 h** (6 / 2 / 9 h en desarrollo, calidad y producto).

Como responsable de Romero quiero revisar la cartera inicial para publicar sólo ofertas autorizadas.

**Decisiones** D01 · **Reglas** RN03, RN15, RN16 · **Requisitos** A02 · **Auditoría** H33, H34, H35

1. **CA-B01-1** Las once referencias tienen fuente, fecha, responsable, vigencia, precio y permiso o motivo de bloqueo.
2. **CA-B01-2** El campo de 188 ha y cualquier dato contradictorio quedan ocultos hasta confirmación, incluso tras una carga incompleta.

#### B02 | Aislar las muestras

**P0 · M04 / E04 · Técnica · MVP · 10 h** (6 / 3 / 1 h en desarrollo, calidad y producto).

Como agencia quiero separar la demostración para que nadie consulte inventario ficticio.

**Decisiones** D02 · **Reglas** RN06, RN16, RN37 · **Requisitos** A02 · **Auditoría** H29, H32

1. **CA-B02-1** En una compilación pública, /romero/lote y /romero/muestra responden 404 con y sin base.
2. **CA-B02-2** El paquete público excluye la geometría de ejemplo. Sin conexión jamás reaparece el catálogo de prueba.

#### B03 | Interpretar importes argentinos

**P0 · M05 / E05 · Historia · MVP · 18 h** (12 / 4 / 2 h en desarrollo, calidad y producto).

Como vendedor quiero ver el importe interpretado antes de guardar para evitar alterar el valor de una venta.

**Decisiones** D01 · **Reglas** RN26, RN27 · **Origen** HU25 · **Requisitos** A10 · **Auditoría** H01

1. **CA-B03-1** USD 12.500,00 se lee igual en el detalle y en el resumen autorizado después de recargar.
2. **CA-B03-2** Se rechazan formatos ambiguos antes de escribir. Los históricos dudosos se listan para cotejo individual.

#### B04 | Impedir cierres incompatibles

**P0 · M05 / E05 · Historia · MVP · 26 h** (18 / 5 / 3 h en desarrollo, calidad y producto).

Como operador quiero que la operación limite los cambios de estado para preservar cada negocio.

**Decisiones** D01 · **Reglas** RN25, RN26 · **Origen** HU24, HU26 · **Requisitos** A10 · **Auditoría** H07, H19

1. **CA-B04-1** Una venta cerrada rechaza el cambio directo a alquiler. Una oferta nueva no hereda reservas.
2. **CA-B04-2** Dos cambios simultáneos sobre la misma versión dejan un único cierre y un conflicto visible.

### S02 | Precio rural y vigencia

**Preparación del MVP. Semanas 3 a 4.** Ocho críticos con evidencia o contención demostrada. Autorizar el siguiente tramo. Esfuerzo sin video de 91 h.

#### B05 | Distinguir total y precio por hectárea

**P0 · M02 / E02 · Historia · MVP · 24 h** (16 / 5 / 3 h en desarrollo, calidad y producto).

Como asesor quiero comparar el presupuesto en la unidad pedida para descartar ofertas fuera de rango.

**Dependencias** B03 · **Reglas** RN19, RN32 · **Origen** HU20, HU31 · **Requisitos** A03, A07, A12 · **Auditoría** H02, H03

1. **CA-B05-1** 50 ha a USD 2.000/ha equivalen a USD 100.000. Tanto el buscador como el cruce rechazan un tope total de USD 5.000.
2. **CA-B05-2** Sin superficie o moneda confirmada, el total queda pendiente. Un precio a consultar no se convierte en cero.

#### B06 | Bloquear fichas ocultas

**P0 · M02 / E02 · Historia · MVP · 16 h** (10 / 4 / 2 h en desarrollo, calidad y producto).

Como editor quiero que ocultar una oferta corte su difusión desde cualquier pantalla.

**Dependencias** B01, B04 · **Reglas** RN15, RN16, RN22, RN23 · **Origen** HU12, HU22 · **Requisitos** A06, A09, A12 · **Auditoría** H05

1. **CA-B06-1** Tras ocultarla, desaparece de Propiedades para envío, Mandar y sugerencias a interesados. Sigue en administración.
2. **CA-B06-2** Abrir una selección previa exige revalidarla. Si continúa oculta, el sistema bloquea el mensaje y el enlace comercial.

#### B07 | Frenar ofertas cerradas

**P0 · M04 / E04 · Historia · MVP · 16 h** (10 / 4 / 2 h en desarrollo, calidad y producto).

Como vendedor quiero conocer el estado antes de enviar para evitar ofrecer algo ya cerrado.

**Dependencias** B06 · **Reglas** RN22, RN23 · **Origen** HU21, HU22 · **Requisitos** A09 · **Auditoría** H06

1. **CA-B07-1** La reserva, venta o alquiler interrumpe la preparación comercial en mapa, lista y vista previa.
2. **CA-B07-2** Una ficha histórica permitida indica el estado y omite el importe privado. Quedan deshabilitadas las acciones de oferta.

#### B08 | Proteger el destino de llegada

**P0 · M03 / E03 · Historia · MVP · 17 h** (12 / 3 / 2 h en desarrollo, calidad y producto).

Como editor quiero trabajar sobre un contorno sin desplazar el acceso que recibe el comprador.

**Decisiones** D02 · **Reglas** RN38, RN39 · **Origen** HU37, HU38 · **Requisitos** A04, A05 · **Auditoría** H25

1. **CA-B08-1** Con puntos distintos, editar el contorno deja intactos el destino y su enlace público.
2. **CA-B08-2** Si no se puede aislar la escritura, se deshabilita la función y se prueba su inaccesibilidad. Reactivarla exige repetir el ensayo.

#### B09 | Aceptar la contención inicial

**P0 · ET · Validación · MVP · 18 h** (10 / 4 / 4 h en desarrollo, calidad y producto).

Como responsable de calidad quiero evidencias de los ocho críticos antes de ampliar el sistema.

**Dependencias** B01, B02, B03, B04, B05, B06, B07, B08 · **Reglas** RN47 · **Auditoría** H47

1. **CA-B09-1** La matriz contiene versión, entrada, resultado y evidencia por hallazgo. Se repiten los ocho escenarios sobre datos de prueba.
2. **CA-B09-2** Un fallo abierto bloquea el avance a la versión siguiente. La contención sólo vale si la ruta afectada queda inaccesible.

### S03 | Base técnica reproducible

**Preparación del MVP. Semanas 5 a 6.** Una lectura atraviesa el proxy y la API en un entorno Docker reconstruible. Esfuerzo sin video de 89 h.

#### B10 | Arrancar los servicios en Docker

**P0 · ET · Técnica · MVP · 27 h** (20 / 5 / 2 h en desarrollo, calidad y producto).

Como desarrollador quiero levantar la aplicación desde cero para reproducir un fallo de forma aislada.

**Dependencias** B09 · **Decisiones** D02 · **Reglas** RN46 · **Auditoría** H45, H46

1. **CA-B10-1** En un entorno limpio arrancan NGINX, web, API y PostgreSQL con PostGIS. La guía explica cómo preparar datos sintéticos.
2. **CA-B10-2** Al reiniciar la API los datos persisten. Las pruebas distinguen servicio iniciado de servicio listo y no exponen la base al navegador.

#### B11 | Separar la API del frontend

**P0 · ET · Técnica · MVP · 26 h** (18 / 6 / 2 h en desarrollo, calidad y producto).

Como equipo técnico quiero un contrato versionado para evolucionar web y backend de forma independiente.

**Dependencias** B10 · **Reglas** RN46, RN47 · **Auditoría** H42

1. **CA-B11-1** Una lectura de prueba recorre NGINX, Next.js y la API por rutas diferenciadas. Se comprueban respuesta válida y error conocido.
2. **CA-B11-2** La web no requiere acceso directo a la base. Si la API no responde, muestra indisponibilidad sin datos simulados.

#### B12 | Ensayar el esquema de datos

**P0 · ET · Técnica · MVP · 24 h** (16 / 5 / 3 h en desarrollo, calidad y producto).

Como operador técnico quiero migraciones repetibles para poder reconstruir una instalación de prueba.

**Dependencias** B10 · **Decisiones** D02 · **Reglas** RN46, RN48 · **Auditoría** H41

1. **CA-B12-1** Sobre una base limpia se verifican la extensión espacial, referencias por agencia, versiones y relación inmueble-oferta.
2. **CA-B12-2** Una segunda ejecución no duplica registros. Ante una migración interrumpida se recupera el estado comprobado y se concilian recuentos.

#### B13 | Acordar roles y casos de referencia

**P1 · M01 / E01 · Validación · MVP · 12 h** (2 / 2 / 8 h en desarrollo, calidad y producto).

Como responsable de agencia quiero distribuir atribuciones para saber quién prepara, autoriza, cierra y retira.

**Dependencias** B09 · **Decisiones** D03 · **Reglas** RN03, RN04, RN05, RN06 · **Origen** HU03, HU05 · **Requisitos** A01 · **Auditoría** H44

1. **CA-B13-1** Romero y Coevo revisan una matriz de acciones por rol. Las decisiones sin resolver siguen denegadas.
2. **CA-B13-2** Quedan tres ejemplos anonimizados de campo, casa y lote, el circuito actual y las personas que validarán las pruebas.

### S04 | Agencias y acceso

**Preparación del MVP. Semanas 7 a 8.** Dos agencias ensayan la misma referencia sin compartir datos. Esfuerzo sin video de 87 h.

#### B14 | Configurar dos agencias de ensayo

**P1 · M01 / E01 · Asistida · MVP · 20 h** (12 / 4 / 4 h en desarrollo, calidad y producto).

Como operador de Coevo quiero dar de alta agencias y sus marcas para preparar el piloto.

**Dependencias** B12, B13 · **Decisiones** D03 · **Reglas** RN04, RN06 · **Origen** HU05 · **Requisitos** A01 · **Auditoría** H43

1. **CA-B14-1** Cada agencia tiene identificador, dirección propia, nombre y canal de contacto confirmados. Se acepta igual referencia en agencias diferentes.
2. **CA-B14-2** Una dirección de agencia repetida se rechaza. Repetir la carga no mezcla cartera, contacto ni identidad visual.

#### B15 | Entrar al panel con Clerk

**P0 · M01 / E01 · Historia · MVP · 29 h** (20 / 6 / 3 h en desarrollo, calidad y producto).

Como miembro invitado quiero iniciar sesión para trabajar únicamente con una membresía vigente.

**Dependencias** B11, B14 · **Decisiones** D03 · **Reglas** RN04, RN05, RN06 · **Origen** HU03 · **Requisitos** A01

1. **CA-B15-1** Con sesión verificable y membresía activa se abre el panel de la agencia asignada. El catálogo público sigue sin pedir cuenta.
2. **CA-B15-2** Una invitación sola, una sesión inválida o la imposibilidad de verificarla impiden el acceso privado.

#### B16 | Autorizar en la API por agencia

**P0 · M01 / E01 · Historia · MVP · 27 h** (18 / 6 / 3 h en desarrollo, calidad y producto).

Como administrador quiero limitar cada acción y revocar permisos para proteger la cartera.

**Dependencias** B15 · **Decisiones** D03 · **Reglas** RN04, RN05 · **Origen** HU04 · **Requisitos** A01

1. **CA-B16-1** Con la misma referencia en dos agencias, sólo se lee o modifica lo permitido. El soporte requiere asignación explícita.
2. **CA-B16-2** Tras la baja local, la siguiente petición privada se deniega aun con sesión previa. El cambio conserva autor y fecha.

#### B17 | Probar el aislamiento de forma continua

**P0 · M01 / E01 · Técnica · MVP · 11 h** (6 / 3 / 2 h en desarrollo, calidad y producto).

Como responsable de calidad quiero probar las dos agencias con cada entrega para detectar cruces de datos.

**Dependencias** B16 · **Reglas** RN05, RN47 · **Requisitos** A01

1. **CA-B17-1** La prueba automática compara lectura, escritura y sesión revocada con identidades de ensayo.
2. **CA-B17-2** Cada recurso nuevo amplía la prueba antes de aceptarse. Una respuesta con contenido ajeno bloquea el despliegue.

### S05 | Borrador comercial

**Preparación del MVP. Semanas 9 a 10.** Una ficha puede iniciarse a mano o desde texto y corregirse sin pisar otra edición. Esfuerzo sin video de 90 h.

#### B18 | Crear un inmueble y su primera oferta

**P1 · M02 / E02 · Historia · MVP · 30 h** (20 / 6 / 4 h en desarrollo, calidad y producto).

Como operador quiero iniciar una ficha manual para registrar un inmueble aunque falten datos.

**Dependencias** B12, B17 · **Decisiones** D04 · **Reglas** RN01, RN03, RN08, RN09, RN13 · **Origen** HU07, HU02 · **Requisitos** A02, A03

1. **CA-B18-1** Se guarda un borrador con agencia, referencia única, tipo y operación explícitos. Al reabrir se distinguen inmueble y oferta.
2. **CA-B18-2** Una referencia ya usada en la agencia produce una alternativa o un error identificable. El borrador no figura en el catálogo.

#### B19 | Revisar un aviso pegado

**P1 · M02 / E02 · Historia · MVP · 21 h** (14 / 4 / 3 h en desarrollo, calidad y producto).

Como operador quiero aprovechar un texto existente para completar sólo los datos que reconozco.

**Dependencias** B18 · **Reglas** RN07, RN08 · **Origen** HU06, HU08 · **Requisitos** A03 · **Auditoría** H13, H14

1. **CA-B19-1** El sistema separa texto, sugerencias y campos confirmados. «Gastronomía» no confirma gas y «no se alquila» no define alquiler.
2. **CA-B19-2** Con texto vacío o ambiguo queda disponible la edición manual. Nada inferido se aprueba por defecto.

#### B20 | Normalizar precios y medidas

**P1 · M02 / E02 · Historia · MVP · 25 h** (16 / 5 / 4 h en desarrollo, calidad y producto).

Como asesor quiero capturar moneda, base, medidas y financiación para comunicar el mismo valor en todos los canales.

**Dependencias** B05, B18 · **Decisiones** D04 · **Reglas** RN07, RN08, RN19, RN32 · **Origen** HU08, HU20, HU31 · **Requisitos** A03, A07 · **Auditoría** H03, H04, H15

1. **CA-B20-1** 28,5 ha equivalen a 285.000 m². Se distinguen superficie cubierta, terreno y superficie ofrecida. Las cifras ambiguas requieren confirmación.
2. **CA-B20-2** El vendedor elige precio informado o a consultar. Sólo se guarda financiación declarada. Faltantes críticos bloquean aprobación.

#### B21 | Detectar ediciones simultáneas

**P1 · M02 / E02 · Historia · MVP · 14 h** (8 / 4 / 2 h en desarrollo, calidad y producto).

Como editor quiero comparar mi versión con la guardada para no pisar el trabajo del equipo.

**Dependencias** B18 · **Reglas** RN13 · **Origen** HU13 · **Requisitos** A03, A06 · **Auditoría** H17

1. **CA-B21-1** Al guardar dos ediciones de la misma versión sólo la primera modifica la ficha. La otra muestra el conflicto.
2. **CA-B21-2** El segundo editor puede recargar y revisar sus cambios sin publicarlos. La versión confirmada sigue identificable.

### S06 | Geografía y lotes

**Preparación del MVP. Semanas 11 a 12.** El acceso privado no se confunde con la zona pública ni con el contorno. Esfuerzo sin video de 87 h.

#### B22 | Separar punto privado y zona pública

**P1 · M03 / E03 · Historia · MVP · 27 h** (18 / 5 / 4 h en desarrollo, calidad y producto).

Como operador quiero ubicar el inmueble por paraje o manualmente para mantenerlo localizable aun sin buscador geográfico.

**Dependencias** B12, B18 · **Decisiones** D04 · **Reglas** RN10, RN11 · **Origen** HU09, HU11 · **Requisitos** A04 · **Auditoría** H36

1. **CA-B22-1** Se persisten en PostGIS punto privado y representación pública diferenciados. Al fallar la búsqueda se admite corrección manual.
2. **CA-B22-2** Una zona aproximada sólo entrega la representación autorizada. El centro de localidad nunca habilita por sí solo la llegada exacta.

#### B23 | Verificar la entrada real

**P0 · M03 / E03 · Historia · MVP · 19 h** (12 / 5 / 2 h en desarrollo, calidad y producto).

Como visitante quiero distinguir una referencia aproximada de un acceso válido para organizar la visita.

**Dependencias** B22, B08 · **Decisiones** D04 · **Reglas** RN12, RN38 · **Origen** HU10, HU37 · **Requisitos** A04 · **Auditoría** H25, H36

1. **CA-B23-1** Sólo un acceso confirmado y autorizado como exacto genera indicaciones. Un cambio de contorno no cambia la entrada.
2. **CA-B23-2** Al reducir la precisión desaparecen el destino exacto, el enlace de navegación y sus coordenadas de la respuesta pública.

#### B24 | Revisar el terreno

**P1 · M03 / E03 · Historia · MVP · 25 h** (16 / 5 / 4 h en desarrollo, calidad y producto).

Como operador quiero confirmar el contorno para diferenciar el predio de la fracción ofrecida.

**Dependencias** B20, B22 · **Decisiones** D04 · **Reglas** RN11, RN39 · **Origen** HU38 · **Requisitos** A04 · **Auditoría** H26, H27, H28

1. **CA-B24-1** Se conserva la fuente del dibujo y su condición tentativa hasta revisión. El cálculo geométrico no reemplaza la medida comercial.
2. **CA-B24-2** Un polígono dudoso o repetido no duplica el área publicada. Un dibujo en píxeles no se usa como parcela georreferenciada.

#### B25 | Cargar un lote individual

**P1 · M03 / E03 · Historia · MVP · 16 h** (10 / 3 / 3 h en desarrollo, calidad y producto).

Como vendedor quiero identificar el lote y su superficie dentro de un conjunto para evitar anunciar todo el predio.

**Dependencias** B20, B22 · **Decisiones** D04 · **Reglas** RN01, RN03, RN09, RN39 · **Origen** HU02, HU38 · **Requisitos** A03, A04 · **Auditoría** H35

1. **CA-B25-1** Dos lotes de un conjunto conservan referencias, medidas y ofertas separadas. Una reserva posterior sólo afectará al lote elegido.
2. **CA-B25-2** Si falta confirmar qué fracción se vende, se bloquea la publicación. No se calcula stock global del loteo.

### S07 | Fotos y revisión

**Preparación del MVP. Semanas 13 a 14.** La vista previa usa únicamente material autorizado y distingue cada versión. Esfuerzo sin video de 84 h.

#### B26 | Preparar fotos y portada

**P1 · M07 / E07 · Historia · MVP · 26 h** (18 / 5 / 3 h en desarrollo, calidad y producto).

Como editor quiero ordenar las imágenes autorizadas para elegir la portada de cada oferta.

**Dependencias** B17, B18 · **Reglas** RN14, RN19, RN34 · **Origen** HU34 · **Requisitos** A05 · **Auditoría** H21

1. **CA-B26-1** Se registra autorización, orden y portada. El panel vuelve a abrir sin fotos y muestra qué falta.
2. **CA-B26-2** Una carga interrumpida identifica los archivos pendientes. Reintentar no duplica imágenes ni sustituye la portada aceptada.

#### B27 | Restringir la descarga de archivos

**P0 · M07 / E07 · Técnica · MVP · 30 h** (20 / 7 / 3 h en desarrollo, calidad y producto).

Como responsable de agencia quiero controlar cada descarga para preservar fotos privadas y ubicaciones.

**Dependencias** B23, B26 · **Reglas** RN14, RN38, RN49 · **Requisitos** A05 · **Auditoría** H30, H31

1. **CA-B27-1** Sólo se entrega la copia pública autorizada sin metadatos de ubicación. El original y los archivos de otra agencia quedan restringidos.
2. **CA-B27-2** Revocar permiso corta nuevas descargas por enlace anterior. Se comprueba el tratamiento de cachés y se registra el resultado.

#### B28 | Revisar la vista previa

**P1 · M02 / E02 · Historia · MVP · 28 h** (16 / 6 / 6 h en desarrollo, calidad y producto).

Como aprobador quiero ver exactamente lo que se difundirá para decidir la publicación.

**Dependencias** B19, B20, B21, B23, B24, B25, B27 · **Decisiones** D04 · **Reglas** RN07, RN08, RN15 · **Origen** HU08, HU14 · **Requisitos** A03, A06 · **Auditoría** H39

1. **CA-B28-1** La vista previa incluye estado, zona, importe y base, medidas, permisos y fotos. Resalta las sugerencias sin confirmar.
2. **CA-B28-2** Una falta obligatoria o un cambio posterior invalida el visto bueno de esa versión. El contenido vigente no se altera.

### S08 | Publicación y disponibilidad

**Preparación del MVP. Semanas 15 a 16.** Aprobar, reservar, liberar, cerrar y retirar producen estados coherentes. Esfuerzo sin video de 91 h.

#### B29 | Publicar una versión aprobada

**P0 · M02 / E02 · Historia · MVP · 28 h** (18 / 6 / 4 h en desarrollo, calidad y producto).

Como responsable quiero dejar constancia de qué autoricé para poder explicar cada publicación.

**Dependencias** B01, B28 · **Decisiones** D04 · **Reglas** RN13, RN15 · **Origen** HU12, HU13, HU14 · **Requisitos** A02, A06 · **Auditoría** H33, H39

1. **CA-B29-1** Con permiso y versión vigente se registra aprobador, fecha y versión. Se presenta sólo esa instantánea en la consulta pública.
2. **CA-B29-2** Un borrador posterior o una aprobación concurrente obsoleta no reemplaza lo ya publicado. Una referencia sin confirmar sigue oculta.

#### B30 | Reservar y liberar

**P0 · M05 / E05 · Historia · MVP · 25 h** (16 / 5 / 4 h en desarrollo, calidad y producto).

Como vendedor quiero reservar o liberar una oferta para mantener al equipo actualizado.

**Dependencias** B04, B29 · **Decisiones** D05 · **Reglas** RN25 · **Origen** HU24 · **Requisitos** A10 · **Auditoría** H07, H19

1. **CA-B30-1** La reserva confirmada la retira de disponibles y mantiene el estado en su enlace. La liberación exige permiso y confirmación.
2. **CA-B30-2** Dos reservas simultáneas dejan un solo cambio. Liberar una oferta oculta no habilita su publicación.

#### B31 | Cerrar y reofertar

**P0 · M05 / E05 · Historia · MVP · 25 h** (16 / 5 / 4 h en desarrollo, calidad y producto).

Como responsable quiero registrar venta o alquiler y conservar su historial si el inmueble vuelve al mercado.

**Dependencias** B03, B04, B30 · **Decisiones** D05 · **Reglas** RN25, RN26, RN27 · **Origen** HU25, HU26 · **Requisitos** A10, A13 · **Auditoría** H01, H07, H18

1. **CA-B31-1** La operación admite sólo su cierre compatible. El importe de venta es privado y opcional. La ausencia de monto sigue identificada.
2. **CA-B31-2** Un nuevo alquiler tiene otra referencia y enlace. La venta, importe y fecha permanecen en el registro anterior.

#### B32 | Retirar la publicación

**P0 · M02 / E02 · Historia · MVP · 13 h** (8 / 3 / 2 h en desarrollo, calidad y producto).

Como editor autorizado quiero retirar una oferta para detener la difusión en los canales propios.

**Dependencias** B06, B27, B29 · **Decisiones** D05 · **Reglas** RN15, RN16 · **Origen** HU12 · **Requisitos** A06, A08 · **Auditoría** H05, H30

1. **CA-B32-1** Retirar conserva el historial, bloquea enlaces de oferta y descargas nuevas y deja una respuesta neutra en la dirección anterior.
2. **CA-B32-2** Si el guardado es incierto se informa pendiente, se bloquea el reenvío y se consulta el estado antes de repetir.

### S09 | Catálogo desde el celular

**Preparación del MVP. Semanas 17 a 18.** La ficha, el mapa y la lista concuerdan. Un QR antiguo respeta el retiro. Esfuerzo sin video de 87 h.

#### B33 | Abrir una ficha con marca propia

**P1 · M04 / E04 · Historia · MVP · 28 h** (18 / 6 / 4 h en desarrollo, calidad y producto).

Como comprador quiero abrir el enlace sin cuenta para consultar el inmueble correcto desde mi teléfono.

**Dependencias** B14, B29, B30, B31, B32 · **Decisiones** D05 · **Reglas** RN01, RN19, RN20, RN22 · **Origen** HU01, HU18, HU20 · **Requisitos** A08 · **Auditoría** H06

1. **CA-B33-1** Muestra marca, estado, precio con unidad, medidas, financiación informada, fotos y zona permitida. Consultar incluye la referencia y el contacto de la agencia.
2. **CA-B33-2** Un enlace reservado informa la reserva y uno retirado sólo la baja. Ninguno expone precio de cierre, coordenadas privadas ni otra oferta.

#### B34 | Filtrar el catálogo

**P1 · M04 / E04 · Historia · MVP · 28 h** (18 / 6 / 4 h en desarrollo, calidad y producto).

Como comprador quiero buscar por tipo, operación, zona, superficie y presupuesto para encontrar opciones comparables.

**Dependencias** B05, B20, B29, B30, B31, B32 · **Reglas** RN01, RN03, RN16, RN17, RN32 · **Origen** HU02, HU15, HU17, HU31 · **Requisitos** A07 · **Auditoría** H02, H08, H16

1. **CA-B34-1** «Más de 30 ha» excluye 30 y «hasta 30 ha» lo incluye. USD 100.000 incluye el campo de 50 ha a USD 2.000/ha.
2. **CA-B34-2** Un máximo numérico excluye precios incomparables. Si la selección desaparece al filtrar, no se puede compartir desde la selección anterior.

#### B35 | Alternar entre mapa y lista

**P1 · M04 / E04 · Historia · MVP · 20 h** (14 / 4 / 2 h en desarrollo, calidad y producto).

Como visitante quiero ver el mismo conjunto en mapa y lista para continuar la búsqueda si falla el mapa.

**Dependencias** B22, B23, B34 · **Reglas** RN01, RN03, RN10, RN12, RN17 · **Origen** HU02, HU15 · **Requisitos** A07 · **Auditoría** H08, H36

1. **CA-B35-1** Cambiar de vista conserva filtros y referencias. El mapa sólo sitúa resultados con geometría pública y explica cualquier omisión.
2. **CA-B35-2** Si falla el proveedor cartográfico, la lista confirmada y la ficha siguen accesibles. Si los datos fallan se informa indisponibilidad.

#### B36 | Conservar QR e impresión existentes

**P1 · M04 / E04 · Historia · MVP · 11 h** (6 / 3 / 2 h en desarrollo, calidad y producto).

Como interesado quiero abrir una referencia impresa para comprobar si sigue disponible.

**Dependencias** B33 · **Decisiones** D05 · **Reglas** RN21 · **Origen** HU19 · **Requisitos** A08

1. **CA-B36-1** El QR de ficha existente abre su oferta. La impresión desde el navegador sólo usa información pública autorizada.
2. **CA-B36-2** Tras un retiro, el QR antiguo informa la baja y se impide generar una nueva impresión comercial. No se genera un PDF nuevo.

### S10 | Respuesta por WhatsApp

**Preparación del MVP. Semanas 19 a 20.** Demostrar el recorrido completo y detener un envío obsoleto desde otro teléfono. Esfuerzo sin video de 87 h.

#### B37 | Armar la respuesta

**P1 · M04 / E04 · Historia · MVP · 27 h** (18 / 5 / 4 h en desarrollo, calidad y producto).

Como vendedor quiero revisar texto, enlace y destinatario para contestar sin reunir la ficha otra vez.

**Dependencias** B07, B33, B34 · **Decisiones** D05 · **Reglas** RN01, RN22, RN24 · **Origen** HU01, HU21, HU23 · **Requisitos** A09

1. **CA-B37-1** La vista previa incluye referencia, operación, estado, precio con unidad, zona permitida y enlace estable. Permite editar el saludo o copiar.
2. **CA-B37-2** Si el teléfono no se reconoce queda vacío. Cancelar conserva el control del usuario y nunca registra una entrega.

#### B38 | Comprobar vigencia al salir

**P0 · M04 / E04 · Historia · MVP · 25 h** (16 / 6 / 3 h en desarrollo, calidad y producto).

Como vendedor quiero una última verificación para evitar enviar una oferta que acaba de cambiar.

**Dependencias** B30, B31, B32, B37 · **Reglas** RN22, RN23, RN24 · **Origen** HU22, HU23 · **Requisitos** A09 · **Auditoría** H05, H06

1. **CA-B38-1** Desde otro teléfono se reserva, retira o cambia el precio. Antes de copiar o abrir WhatsApp se bloquea la versión vieja.
2. **CA-B38-2** Sin conexión verificable se detiene la acción. Una nueva versión exige revisión. Abrir el canal no equivale a contactar.

#### B39 | Demostrar el circuito comercial

**P1 · M04 / E04 · Validación · MVP · 22 h** (12 / 5 / 5 h en desarrollo, calidad y producto).

Como responsable de Romero quiero probar un campo, una casa y un lote para revisar el flujo de punta a punta.

**Dependencias** B35, B36, B38 · **Reglas** RN01, RN03, RN16 · **Origen** HU01, HU02 · **Requisitos** A07, A08, A09 · **Auditoría** H47

1. **CA-B39-1** En dos teléfonos de ensayo se recorre alta, aprobación, búsqueda, respuesta y reserva con tres casos anónimos y dos agencias.
2. **CA-B39-2** Tras retirar, se reabre el enlace y se prueba la descarga anterior. Cualquier filtración o estado incorrecto bloquea la aceptación.

#### B40 | Preparar la conciliación

**P1 · M09 / E09 · Asistida · MVP · 13 h** (8 / 2 / 3 h en desarrollo, calidad y producto).

Como operador de Coevo quiero acordar columnas y canales para saber qué datos trasladar.

**Dependencias** B13 · **Decisiones** D06 · **Reglas** RN02, RN43, RN45 · **Origen** HU42, HU44 · **Requisitos** A14 · **Auditoría** H38

1. **CA-B40-1** Se releva una muestra anonimizada, su identificador de origen, responsables, portales usados y autorización de contacto.
2. **CA-B40-2** Una columna dudosa queda mapeada como pendiente. Sin muestra válida se informa el bloqueo y no se supone una importación realizada.

### S11 | Consultas y responsables

**Preparación del MVP. Semanas 21 a 22.** Un pedido editable tiene origen, permiso y seguimiento. La baja corta los avisos. Esfuerzo sin video de 86 h.

#### B41 | Registrar una consulta

**P1 · M06 / E06 · Historia · MVP · 21 h** (14 / 4 / 3 h en desarrollo, calidad y producto).

Como operador quiero anotar persona, canal y autorización para conservar el origen de la consulta.

**Dependencias** B17, B40 · **Decisiones** D06 · **Reglas** RN02, RN28 · **Origen** HU27 · **Requisitos** A11

1. **CA-B41-1** Con nombre y origen válidos se guarda la persona. El teléfono puede faltar y la consulta puede venir de la oficina.
2. **CA-B41-2** Un posible duplicado se identifica para revisión. Sin permiso de contacto no se habilita un aviso.

#### B42 | Crear y corregir una búsqueda

**P1 · M06 / E06 · Historia · MVP · 28 h** (18 / 6 / 4 h en desarrollo, calidad y producto).

Como asesor quiero registrar pedidos independientes para reflejar lo que cada persona busca.

**Dependencias** B20, B41 · **Decisiones** D06 · **Reglas** RN28, RN29, RN30, RN32 · **Origen** HU27, HU28, HU31 · **Requisitos** A11 · **Auditoría** H04, H09, H10

1. **CA-B42-1** Se edita tipo, zona, operación, superficie y presupuesto con moneda y base. Un alquiler de departamento sigue siendo alquiler al reabrir.
2. **CA-B42-2** Un mínimo superior al máximo se rechaza. Cambiar un pedido no altera otro ni mezcla presupuestos por hectárea con totales.

#### B43 | Asignar el próximo paso

**P1 · M06 / E06 · Historia · MVP · 16 h** (10 / 3 / 3 h en desarrollo, calidad y producto).

Como coordinador quiero que cada pedido tenga responsable y próxima acción para no perder consultas.

**Dependencias** B42 · **Reglas** RN02, RN28, RN33 · **Origen** HU27 · **Requisitos** A11

1. **CA-B43-1** El pedido activo muestra responsable de la agencia, acción y fecha. Reasignarlo deja constancia del cambio.
2. **CA-B43-2** Si falta un dato de seguimiento figura como pendiente de completar. Un operador de otra agencia no es elegible.

#### B44 | Respetar la baja de contacto

**P0 · M06 / E06 · Historia · MVP · 21 h** (12 / 5 / 4 h en desarrollo, calidad y producto).

Como interesado quiero dejar de recibir avisos para que se respete mi decisión.

**Dependencias** B41, B42 · **Decisiones** D06 · **Reglas** RN30, RN33 · **Origen** HU29 · **Requisitos** A11

1. **CA-B44-1** Al registrar la baja se excluyen todos sus pedidos activos y se cancelan avisos aún pendientes, incluidos los abiertos antes.
2. **CA-B44-2** Un reingreso requiere autorización documentada. Se aplica la política acordada para conservar o eliminar el historial.

### S12 | Coincidencias y avisos

**Preparación del MVP. Semanas 23 a 24.** Explicar cada coincidencia y evitar avisos repetidos incluso tras una interrupción. Esfuerzo sin video de 89 h.

#### B45 | Explicar las coincidencias

**P1 · M06 / E06 · Historia · MVP · 30 h** (20 / 6 / 4 h en desarrollo, calidad y producto).

Como asesor quiero saber qué coincide con el pedido para justificar mi recomendación.

**Dependencias** B34, B42, B44 · **Reglas** RN31, RN32, RN33 · **Origen** HU30, HU31 · **Requisitos** A07, A12 · **Auditoría** H02, H10, H15

1. **CA-B45-1** Sólo se sugieren ofertas publicadas y disponibles compatibles con zona, tipo, operación, superficie y ambas cotas económicas si existen.
2. **CA-B45-2** Un precio incierto se separa para revisión. El mismo pedido obtiene idéntico conjunto elegible en catálogo y CRM con filtros equivalentes.

#### B46 | Confirmar un aviso manualmente

**P1 · M06 / E06 · Historia · MVP · 24 h** (16 / 5 / 3 h en desarrollo, calidad y producto).

Como vendedor quiero marcar un aviso realizado para no repetirlo entre colegas.

**Dependencias** B38, B43, B45 · **Reglas** RN24, RN31, RN33 · **Origen** HU30, HU32 · **Requisitos** A12 · **Auditoría** H11

1. **CA-B46-1** Una acción explícita registra pedido, oferta, versión, autor y fecha. Abrir WhatsApp o copiar no genera la marca.
2. **CA-B46-2** Dos confirmaciones sobre el mismo pedido y versión dejan una sola marca. La opción sale de la lista pendiente.

#### B47 | Revisar una rebaja o reingreso

**P1 · M06 / E06 · Historia · MVP · 19 h** (12 / 4 / 3 h en desarrollo, calidad y producto).

Como asesor quiero ver qué cambió desde el aviso anterior para decidir si vuelvo a llamar.

**Dependencias** B44, B46 · **Decisiones** D06 · **Reglas** RN31, RN33 · **Origen** HU30, HU32 · **Requisitos** A12 · **Auditoría** H11

1. **CA-B47-1** Una rebaja válida muestra valor anterior y actual y pide revisión. Un cambio meramente editorial no genera aviso comercial.
2. **CA-B47-2** Una reserva, retiro o baja del contacto anula el pendiente. Un reingreso se revisa según la política acordada sin envío automático.

#### B48 | Reintentar sin duplicaciones

**P0 · ET · Técnica · MVP · 16 h** (10 / 4 / 2 h en desarrollo, calidad y producto).

Como operador técnico quiero recuperar tareas interrumpidas sin duplicar efectos comerciales.

**Dependencias** B46 · **Reglas** RN47, RN48 · **Requisitos** A12

1. **CA-B48-1** Al interrumpir y reanudar el procesamiento de una marca sólo queda un efecto por clave. Se registra cada intento.
2. **CA-B48-2** Agotados los reintentos, la tarea queda visible para conciliación y no se informa éxito. No se envían mensajes automáticos.

### S13 | Jornada y portales

**Preparación del MVP. Semanas 25 a 26.** El equipo identifica pendientes, cierres incompletos y bajas por comprobar. Esfuerzo sin video de 85 h.

#### B49 | Consultar cambios y pendientes

**P1 · M08 / E08 · Historia · MVP · 25 h** (16 / 5 / 4 h en desarrollo, calidad y producto).

Como coordinador quiero ver la actividad de mi agencia para ordenar el trabajo del día.

**Dependencias** B31, B43, B46 · **Reglas** RN42 · **Origen** HU41 · **Requisitos** A13 · **Auditoría** H20

1. **CA-B49-1** El panel lista pedidos sin próximo paso, avisos pendientes y cambios recientes con autor, fecha y enlace al registro.
2. **CA-B49-2** Se distingue una modificación de una consulta. Los clics y borradores de mensajes no cuentan como contactos realizados.

#### B50 | Revisar cierres del período

**P1 · M08 / E08 · Historia · MVP · 24 h** (16 / 5 / 3 h en desarrollo, calidad y producto).

Como responsable quiero distinguir operaciones históricas y ventas incompletas para corregir la información.

**Dependencias** B31, B49 · **Reglas** RN26, RN40 · **Origen** HU39 · **Requisitos** A13 · **Auditoría** H18

1. **CA-B50-1** Al elegir un período se cuentan cierres por fecha del hecho. Una nueva oferta no cambia las ventas del período anterior.
2. **CA-B50-2** Una venta sin importe se identifica y permite abrir el registro con permiso. No suma un valor cero ni revela importes a otro rol.

#### B51 | Registrar presencia por portal

**P1 · M09 / E09 · Asistida · MVP · 19 h** (12 / 4 / 3 h en desarrollo, calidad y producto).

Como operador de Coevo quiero asociar cada aviso con su URL y responsable para verificar su vigencia.

**Dependencias** B32, B40 · **Decisiones** D07 · **Reglas** RN43 · **Origen** HU42 · **Requisitos** A14

1. **CA-B51-1** La lista operativa distingue agencia, oferta, canal, enlace, versión revisada, responsable y próxima acción.
2. **CA-B51-2** Se clasifican avisos sin enlace o sin respuesta como pendientes. Un cambio interno no se presenta como una actualización externa.

#### B52 | Comprobar cada baja externa

**P1 · M09 / E09 · Asistida · MVP · 17 h** (10 / 4 / 3 h en desarrollo, calidad y producto).

Como agencia quiero saber qué avisos siguen publicados para reclamar o completar la baja.

**Dependencias** B47, B51 · **Decisiones** D07 · **Reglas** RN43 · **Origen** HU42 · **Requisitos** A14 · **Auditoría** H05

1. **CA-B52-1** Al retirar una oferta en dos canales se abren dos verificaciones. Resolver una con fecha y evidencia deja la otra pendiente.
2. **CA-B52-2** Una URL inaccesible o ambigua no prueba la baja. La tarea conserva responsable y se vuelve a revisar.

### S14 | Conciliación y recuperación

**Preparación del MVP. Semanas 27 a 28.** Repetir una carga sin duplicar y recuperar base y archivos en aislamiento. Esfuerzo sin video de 83 h.

#### B53 | Ensayar la carga de la planilla

**P1 · M09 / E09 · Asistida · MVP · 25 h** (16 / 5 / 4 h en desarrollo, calidad y producto).

Como operador quiero conciliar búsquedas de origen para conservar sólo datos autorizados.

**Dependencias** B40, B42, B44 · **Decisiones** D06 · **Reglas** RN45 · **Origen** HU44 · **Requisitos** A14

1. **CA-B53-1** Con una muestra anonimizada se separan altas, coincidencias y rechazos. La suma coincide con filas recibidas y se conserva la clave de origen.
2. **CA-B53-2** Repetir el lote no duplica personas ni pedidos. No se habilita contacto ante permisos ausentes y existe reversión ensayada.

#### B54 | Restaurar base y archivos

**P0 · ET · Técnica · MVP · 29 h** (20 / 6 / 3 h en desarrollo, calidad y producto).

Como operador técnico quiero recuperar una copia en aislamiento para medir la pérdida real antes del piloto.

**Dependencias** B12, B27, B31, B48 · **Decisiones** D08 · **Reglas** RN48, RN49 · **Requisitos** A01, A05, A10

1. **CA-B54-1** Se restauran base, versiones de objetos y permisos. Se cotejan conteos, importes, referencias y archivos privados por agencia.
2. **CA-B54-2** Se anotan punto recuperado, duración y faltantes. Una diferencia sin explicar o una meta incumplida impide usar datos reales.

#### B55 | Simular fallos parciales

**P0 · ET · Técnica · MVP · 29 h** (18 / 7 / 4 h en desarrollo, calidad y producto).

Como operador quiero distinguir un fallo de un guardado incierto para no repetir una venta.

**Dependencias** B11, B15, B35, B38, B48 · **Decisiones** D08 · **Reglas** RN46, RN47, RN48 · **Requisitos** A01, A07, A09

1. **CA-B55-1** En pruebas se interrumpe mapa, autenticación, API y respuesta de escritura. La lista sólo sigue si dispone de datos comprobables.
2. **CA-B55-2** Los registros correlacionan la petición sin datos privados. Se avisa al responsable y se concilia antes de reintentar un resultado incierto.

### S15 | Ensayo integral

**Preparación del MVP. Semanas 29 a 30.** Repetir los ocho críticos y A01 a A14 con dos agencias. El video es opcional. Esfuerzo sin video de 54 h. El ensayo añade 27 h.

#### B56 | Ensayar la transición del inventario

**P1 · M02 / E02 · Asistida · MVP · 25 h** (16 / 5 / 4 h en desarrollo, calidad y producto).

Como responsable quiero cotejar un ensayo completo para decidir qué referencias migrar.

**Dependencias** B01, B29, B39, B53, B54 · **Reglas** RN01, RN03, RN15, RN45 · **Origen** HU02, HU14, HU44 · **Requisitos** A02, A14 · **Auditoría** H33, H34, H35

1. **CA-B56-1** En un entorno aislado se concilian las once decisiones iniciales, estados, imágenes, ofertas y búsquedas anonimizadas con la planilla.
2. **CA-B56-2** Lo dudoso permanece oculto. El ensayo de vuelta recupera la fuente anterior sin duplicar pedidos ni reactivar retiradas.

#### B57 | Repetir los controles del MVP

**P0 · ET · Validación · MVP · 29 h** (18 / 7 / 4 h en desarrollo, calidad y producto).

Como responsable de calidad quiero verificar los nueve módulos juntos para impedir regresiones al integrar cambios.

**Dependencias** B17, B39, B47, B50, B52, B53, B54, B55 · **Reglas** RN47, RN48, RN49 · **Requisitos** A01, A02, A03, A04, A05, A06, A07, A08, A09, A10, A11, A12, A13, A14 · **Auditoría** H47

1. **CA-B57-1** Se ejecutan los ocho críticos y A01 a A14 con dos agencias, dos teléfonos, reservas simultáneas y baja de permisos. Cada caso tiene evidencia.
2. **CA-B57-2** Se comprueban enlaces antiguos, cachés, QR, descargas, avisos y lista por canal. Se registran y bloquean fallos de importe, vigencia, privacidad o aislamiento.

#### B58 | Ensayar un video vertical

**P2 · M07 / E07 · Historia · Video · 27 h** (18 / 5 / 4 h en desarrollo, calidad y producto).

Como editor quiero previsualizar una plantilla para decidir si ahorra tiempo sin alterar la ficha.

**Dependencias** B08, B27, B33, B38 · **Decisiones** D09 · **Reglas** RN34, RN35, RN36, RN38, RN39 · **Origen** HU33, HU34, HU35, HU37, HU38 · **Requisitos** A15 · **Auditoría** H21, H22, H23, H24, H25, H31

1. **CA-B58-1** Con fotos permitidas y versión vigente se revisa precio, unidad, referencia y derechos. Guardar, descargar y publicar se distinguen. Un fallo de guardado queda visible.
2. **CA-B58-2** Una rebaja, retiro o cambio de fotos bloquea la exportación anterior. El punto no se mueve. Si falla la prueba se desactiva la plantilla.

### S16 | Versión candidata

**Preparación del MVP. Semanas 31 a 32.** Cerrar bloqueantes, probar la vuelta al circuito manual y decidir si iniciar el piloto. Esfuerzo sin video de 72 h. El ensayo añade 10 h.

#### B59 | Aceptar la versión candidata

**P0 · ET · Validación · MVP · 31 h** (20 / 7 / 4 h en desarrollo, calidad y producto).

Como responsable de calidad quiero cerrar incidencias y repetir el ensayo para decidir si se habilita el piloto.

**Dependencias** B56, B57 · **Decisiones** D08 · **Reglas** RN47, RN48, RN49 · **Auditoría** H47

1. **CA-B59-1** Cada defecto bloqueante tiene prueba de corrección o aislamiento validado. Se cotejan versiones y se ejecuta la batería completa tras el último cambio.
2. **CA-B59-2** Si quedan fallos críticos, la versión no se habilita aunque finalice el sprint. Se identifica quién puede detenerla y cómo revertirla.

#### B60 | Preparar la operación diaria

**P1 · M09 / E09 · Asistida · MVP · 22 h** (14 / 4 / 4 h en desarrollo, calidad y producto).

Como operador de Coevo quiero una guía de alta, atención y baja para estimar el costo de asistir a Romero.

**Dependencias** B50, B52, B56 · **Decisiones** D07 · **Reglas** RN03, RN06, RN43, RN45 · **Origen** HU05, HU42, HU44 · **Requisitos** A14 · **Auditoría** H40

1. **CA-B60-1** Un operador sigue la guía en ensayo, concilia la planilla y asigna responsables por portal. Se registran minutos por tarea y por equipo.
2. **CA-B60-2** Quedan contactos de escalamiento, horario acordado y método de vuelta al circuito manual. Los canales sin responsable quedan bloqueados.

#### B61 | Autorizar el ensayo con Romero

**P1 · ET · Validación · MVP · 19 h** (10 / 4 / 5 h en desarrollo, calidad y producto).

Como responsable de producto quiero acordar las pruebas para comparar el nuevo flujo con el actual.

**Dependencias** B39, B56, B59, B60 · **Decisiones** D08 · **Reglas** RN01, RN02, RN03 · **Origen** HU01, HU02 · **Requisitos** A02, A09, A14

1. **CA-B61-1** Romero revisa doce casos anónimos, cuatro por tipo, criterios de exactitud, orden alternado y método de cronometraje. Se ensaya sin mensajes reales.
2. **CA-B61-2** Se documenta decisión de iniciar o aplazar, permisos de datos y soporte. Sin aprobación se sigue en entorno sintético.

#### B62 | Verificar el ensayo opcional

**P2 · M07 / E07 · Validación · Video · 10 h** (6 / 2 / 2 h en desarrollo, calidad y producto).

Como responsable quiero decidir si incluir una plantilla en el piloto para medir su utilidad.

**Dependencias** B58, B59 · **Decisiones** D09 · **Reglas** RN34, RN35, RN36 · **Origen** HU33, HU35 · **Requisitos** A15

1. **CA-B62-1** Se prueba la pieza con datos ficticios, sin imágenes y con precio cambiado. Se verifica que exportar no publique ni cambie el mapa.
2. **CA-B62-2** Sin autorización o ante un defecto se mantiene desactivada y se repite la prueba del flujo principal. El piloto puede continuar sin video.

### S17 | Piloto con Romero

**Piloto. Semanas 33 a 34.** Comparar doce casos en diez días hábiles y decidir si se justifica ampliar el servicio. Esfuerzo sin video de 43 h. El ensayo añade 8 h.

#### B63 | Comparar doce respuestas

**P1 · M04 / E04 · Validación · Piloto · 25 h** (12 / 7 / 6 h en desarrollo, calidad y producto).

Como responsable de Romero quiero comparar resultados equivalentes para comprobar el ahorro de tiempo.

**Dependencias** B61 · **Decisiones** D10 · **Reglas** RN01, RN02, RN03, RN47 · **Origen** HU01, HU02 · **Requisitos** A07, A08, A09

1. **CA-B63-1** Durante diez días hábiles se miden desde lectura hasta respuesta correcta, repeticiones, fallos y minutos de asistencia en ambos métodos.
2. **CA-B63-2** Se informa la mediana de casos resueltos por ambos, sus exclusiones y los errores. Si faltan casos se amplía la muestra sin declarar éxito.

#### B64 | Decidir la continuidad

**P1 · M09 / E09 · Validación · Piloto · 18 h** (8 / 4 / 6 h en desarrollo, calidad y producto).

Como responsable de producto quiero conocer el costo y la disposición a pagar para decidir si conviene ampliar el servicio.

**Dependencias** B63, B60 · **Decisiones** D10 · **Reglas** RN03, RN43, RN45 · **Origen** HU42, HU44 · **Requisitos** A11, A12, A13, A14 · **Auditoría** H40

1. **CA-B64-1** Se cotejan tiempos de ambos equipos, pendientes, demoras por canal y decisión de pago sobre alta, abono y soporte por separado.
2. **CA-B64-2** Se registra avanzar, ajustar o detener, con evidencia y responsable. Una opinión favorable sola no habilita producción.

#### B65 | Medir la pieza de prueba

**P2 · M07 / E07 · Validación · Video · 8 h** (4 / 2 / 2 h en desarrollo, calidad y producto).

Como editor quiero comparar el trabajo manual y la plantilla para decidir si seguir invirtiendo.

**Dependencias** B61, B62 · **Decisiones** D09 · **Reglas** RN34, RN35, RN36 · **Origen** HU33, HU35 · **Requisitos** A15

1. **CA-B65-1** Se registran minutos y correcciones por pieza aprobada, manteniendo idénticos material y versión comercial.
2. **CA-B65-2** La prueba se detiene ante exposición o precio incorrecto. Sin evidencia suficiente se mantiene fuera de la versión principal.

### S18 | Carga y distribución

**Producción condicionada. Semanas 35 a 36.** Aceptar objetivos y presupuesto antes de probar la pérdida de una máquina. Esfuerzo sin video de 74 h.

#### B66 | Dimensionar la demanda

**P1 · ET · Validación · Producción · 24 h** (14 / 5 / 5 h en desarrollo, calidad y producto).

Como responsable del servicio quiero acordar carga y objetivos para dimensionar la operación fuera del piloto.

**Dependencias** B64 · **Decisiones** D11 · **Reglas** RN48, RN50

1. **CA-B66-1** Se documenta demanda prevista, presupuesto, guardia, jurisdicción de datos y límites de interrupción. Se registra la validación adicional con otras dos agencias o la decisión de aplazar.
2. **CA-B66-2** Un ensayo repetible de búsquedas y escrituras registra latencias, errores y saturación. Se exige aprobación antes de contratar.

#### B67 | Distribuir los servicios

**P0 · ET · Técnica · Producción · 50 h** (38 / 10 / 2 h en desarrollo, calidad y producto).

Como responsable técnico quiero réplicas en máquinas distintas para sostener el servicio al perder una.

**Dependencias** B66 · **Decisiones** D11 · **Reglas** RN46, RN50

1. **CA-B67-1** La entrada y las réplicas de web y API conservan capacidad tras perder un host. Las pruebas de salud apartan las instancias no aptas.
2. **CA-B67-2** Se mide la vuelta a servicio normal con carga acordada. La referencia propuesta es menos de 60 segundos sin rutas a datos de prueba.

### S19 | Continuidad de datos

**Producción condicionada. Semanas 37 a 38.** Ensayar conmutación y recuperación de objetos y datos en dominios distintos. Esfuerzo sin video de 74 h.

#### B68 | Conmutar PostgreSQL y PostGIS

**P0 · ET · Técnica · Producción · 44 h** (32 / 9 / 3 h en desarrollo, calidad y producto).

Como operador quiero un único escritor tras una falla para proteger cierres y reservas confirmados.

**Dependencias** B67, B54 · **Decisiones** D11 · **Reglas** RN48, RN50

1. **CA-B68-1** Se aísla el primario anterior y se comprueba un único escritor, extensión espacial y recuento de operaciones confirmadas.
2. **CA-B68-2** En la pérdida de un nodo se ensaya conmutación en hasta cinco minutos con cero confirmadas perdidas. Sin garantías se suspenden escrituras.

#### B69 | Recuperar datos y objetos

**P0 · ET · Técnica · Producción · 30 h** (20 / 6 / 4 h en desarrollo, calidad y producto).

Como operador quiero restaurar fuera del dominio afectado para recuperarme de corrupción o pérdida del clúster.

**Dependencias** B67, B54 · **Decisiones** D11 · **Reglas** RN48, RN49, RN50

1. **CA-B69-1** Se ensaya recuperar la base hasta un punto con pérdida máxima propuesta de 15 minutos y reponer el servicio en hasta cuatro horas.
2. **CA-B69-2** Se cotejan fotos y permisos bajo la meta propia acordada para objetos. Una inconsistencia impide reabrir las descargas.

### S20 | Fallas y reversión

**Producción condicionada. Semanas 39 a 40.** Medir incidentes bajo carga y probar la vuelta a la ruta anterior. Esfuerzo sin video de 74 h.

#### B70 | Probar fallos bajo carga

**P0 · ET · Técnica · Producción · 39 h** (28 / 8 / 3 h en desarrollo, calidad y producto).

Como operador quiero comprobar el comportamiento degradado antes de cambiar el tráfico real.

**Dependencias** B68, B69, B55 · **Reglas** RN47, RN48, RN50

1. **CA-B70-1** Con carga aceptada se retira un componente por vez y se comprueban conmutación, alertas, tiempos y conciliación de comandos inciertos.
2. **CA-B70-2** Se registran interrupciones y escrituras detenidas. Cualquier duplicación, acceso cruzado o pérdida de confirmadas bloquea el cambio.

#### B71 | Ensayar migración y vuelta

**P0 · ET · Técnica · Producción · 35 h** (24 / 7 / 4 h en desarrollo, calidad y producto).

Como responsable técnico quiero revertir el cambio de tráfico sin perder datos para limitar el impacto de errores.

**Dependencias** B68, B69, B56 · **Reglas** RN46, RN48, RN50

1. **CA-B71-1** Se ensaya con copia controlada, se detienen escrituras conflictivas, se comparan referencias y se revierte la ruta de entrada.
2. **CA-B71-2** Se reconcilian cambios recibidos durante la transición y se documentan punto de corte y autoridad de reversión.

### S21 | Salida por grupos

**Producción condicionada. Semanas 41 a 42.** Obtener autorización y habilitar sólo al grupo acordado. Esfuerzo sin video de 74 h.

#### B72 | Aceptar la salida restringida

**P0 · ET · Validación · Producción · 39 h** (26 / 9 / 4 h en desarrollo, calidad y producto).

Como responsable de la entrega quiero evidencias de recuperación y negocio para autorizar el primer grupo.

**Dependencias** B70, B71 · **Decisiones** D11 · **Reglas** RN47, RN50

1. **CA-B72-1** Se reejecutan los controles de B57 con el entorno distribuido. Hay evidencia de tiempos, presupuesto, guardia y plan de vuelta.
2. **CA-B72-2** La decisión humana queda fechada. Un umbral incumplido o una revisión pendiente mantiene el tráfico anterior.

#### B73 | Habilitar por grupos

**P0 · ET · Técnica · Producción · 35 h** (26 / 6 / 3 h en desarrollo, calidad y producto).

Como operador quiero activar primero un grupo autorizado para contener el impacto de un incidente.

**Dependencias** B72 · **Decisiones** D11 · **Reglas** RN46, RN48, RN50

1. **CA-B73-1** Se habilita sólo el grupo aprobado y se reconcilian operaciones, latencia, descargas y consultas con la fuente de referencia.
2. **CA-B73-2** Ante un criterio de parada se interrumpe el despliegue y se ejecuta la vuelta ensayada antes de sumar agencias.

### S22 | Observación operativa

**Producción condicionada. Semanas 43 a 44.** Tras dos semanas observadas, decidir si expandir o volver atrás. Esfuerzo sin video de 26 h.

#### B74 | Observar y decidir la expansión

**P0 · ET · Validación · Producción · 26 h** (12 / 7 / 7 h en desarrollo, calidad y producto).

Como titular del servicio quiero revisar dos semanas de operación para decidir si incorporo más agencias.

**Dependencias** B73 · **Decisiones** D11 · **Reglas** RN47, RN48, RN50

1. **CA-B74-1** Se revisan diez días hábiles de incidentes, tiempos de recuperación, costos y pendientes sin extrapolar a una caída regional.
2. **CA-B74-2** Se firma ampliar, mantener limitado o revertir. Una falla crítica reabre su control y pospone la expansión.

## Reglas de negocio y controles técnicos

Las reglas propuestas reemplazan a efectos de planificación los comportamientos defectuosos. El texto histórico se mantiene en la hoja Reglas para contrastar la evidencia. Validar las diferencias con Romero. RN46 a RN50 se proponen para esta planificación.

| ID | Tratamiento | Regla propuesta | Aplicación |
| --- | --- | --- | --- |
| RN01 | Propuesta | Preparar una respuesta desde la ficha vigente. La agencia revisa antes de enviar. | B18, B25, B33, B34, B35, B37, B39, B56, B61, B63 |
| RN02 | Propuesta | Registrar el origen real, incluso fuera de la web. Una consulta no prueba que el mensaje se haya entregado. | B40, B41, B43, B61, B63 |
| RN03 | Propuesta | Acordar alcance, soporte y responsable por escrito. Medir el tiempo de la agencia y de Coevo por separado. | B01, B13, B18, B25, B34, B35, B39, B56, B60, B61, B63, B64 |
| RN04 | Propuesta | Identificador y dirección de agencia únicos. Una membresía vincula a una persona con una agencia concreta. | B13, B14, B15, B16 |
| RN05 | Propuesta | La API verifica pertenencia activa y permiso para cada recurso y acción. El soporte sólo actúa donde fue asignado. | B13, B15, B16, B17 |
| RN06 | Propuesta | Invitar no concede permisos. La persona necesita sesión verificable y membresía activa. La muestra queda fuera del entorno público. | B02, B13, B14, B15, B60 |
| RN07 | Propuesta | Tipo y operación son explícitos. El texto pegado propone valores sin confirmarlos. No asumir casa o venta ante la duda. | B19, B20, B28 |
| RN08 | Propuesta | Permitir borradores incompletos. Publicar requiere referencia, tipo, operación, zona permitida, estado, precio o consulta explícita y permisos. Acordar fotos y medidas obligatorias por tipo. | B18, B19, B20, B28 |
| RN09 | Propuesta | Conservar tipos de origen y venta o alquiler. Para el piloto probar campo, casa y lote. Título y zona de 1 a 80 caracteres al aprobar. | B18, B25 |
| RN10 | Propuesta | Distinguir punto privado y precisión pública. Los radios orientativos nunca certifican acceso o superficie. | B22, B35 |
| RN11 | Propuesta | Registrar fuente y revisión del contorno. Si falla la búsqueda, permitir ubicación manual. El dibujo privado queda fuera de la vista pública. | B22, B24 |
| RN12 | Propuesta | Habilitar indicaciones únicamente si el acceso fue confirmado y autorizado como exacto. Ningún centroide equivale al acceso. | B23, B35 |
| RN13 | Propuesta | La referencia es única por agencia y oferta. Conflictos de versión exigen revisión y recarga. Evitar referencias reservadas o reutilizadas. | B18, B21, B29 |
| RN14 | Propuesta | Admitir hasta 30 fotos y 12 datos destacados como límites iniciales. Sólo difundir archivos autorizados de esa oferta. Desvincular corta nuevas descargas. | B26, B27 |
| RN15 | Propuesta | Aprobar la versión concreta con usuario y fecha. La edición posterior queda en borrador. Ocultar o retirar prevalece sobre el estado comercial. | B01, B06, B28, B29, B32, B56 |
| RN16 | Propuesta | Ofrecer sólo versiones aprobadas, publicadas y disponibles. Sin estado fiable, frenar toda nueva oferta. Reservas y cierres sólo informan su estado. | B01, B02, B06, B32, B34, B39 |
| RN17 | Propuesta | Usar límites literales. «Más de» excluye igualdad, «desde» y «hasta» la incluyen. Comparar la misma clase de superficie en m² o ha. | B34, B35 |
| RN18 | Fuera del MVP | Diferir propiedades similares. Si existe un acceso residual, desactivarlo o exigir la misma elegibilidad comercial. | — |
| RN19 | Propuesta | «A consultar» requiere elección explícita. Omitir financiación no informada. Sin fotos, permitir una alternativa textual según la política de publicación. | B05, B20, B26, B33 |
| RN20 | Propuesta | Consultar una oferta disponible incluye su referencia. Una consulta es actividad y no reemplaza disponibilidad. | B33 |
| RN21 | Propuesta | El QR de una ficha mantiene la identidad de la oferta. La impresión nueva sólo contiene datos públicos y respeta la baja. Una copia anterior queda fuera de control. | B36 |
| RN22 | Propuesta | Armar el mensaje con operación, estado, precio y base, zona autorizada, referencia y enlace. Revisar antes de salir al canal. | B06, B07, B33, B37, B38 |
| RN23 | Propuesta | Usar la misma verificación de elegibilidad en panel, catálogo, interesados, enlaces y preparación de mensajes. Reconsultar justo antes de compartir. | B06, B07, B38 |
| RN24 | Propuesta | Revisar destinatario y dejarlo vacío si es dudoso. Abrir el canal, enviar, marcar aviso y recibir respuesta son hechos diferentes. | B37, B38, B46 |
| RN25 | Propuesta | Reservar bloquea la oferta. Liberar requiere confirmación. Sólo se admite vender una venta o alquilar un alquiler mediante cambio único y versionado. | B04, B30, B31 |
| RN26 | Propuesta | Registrar por separado el cierre histórico, fecha y monto privado. En ventas el monto opcional debe ser positivo e inferior a USD 1.000 millones. Otro negocio crea otra oferta. | B03, B04, B31, B50 |
| RN27 | Propuesta | Interpretar importes argentinos con precisión decimal. Mostrar el valor antes de guardar. Ante ambigüedad rechazar y cotejar antecedentes de forma individual. | B03, B31 |
| RN28 | Propuesta | Nombre obligatorio hasta 80 caracteres, teléfono opcional hasta 30. Límites positivos y coherentes cuando existan. Asignar origen, responsable y siguiente acción. | B41, B42, B43 |
| RN29 | Propuesta | Guardar tipo, operación y zona de cada pedido explícitamente. Permitir corregirlos sin cambiar búsquedas ajenas. | B42 |
| RN30 | Propuesta | Una hectárea equivale a 10.000 m². Respetar decimales. La baja del contacto cancela los avisos. Definir retención antes de usar datos reales. | B42, B44 |
| RN31 | Propuesta | Cruzar sólo ofertas elegibles con pedido activo y contacto permitido. Comprobar tipo, operación, zona y superficie homóloga antes del precio. | B45, B46, B47 |
| RN32 | Propuesta | Comparar importes en la misma moneda y base. Total rural igual a hectáreas por precio unitario. Aplicar ambos topes si existen. Separar lo incomparable sin conversión implícita. | B05, B20, B34, B42, B45 |
| RN33 | Propuesta | Distinguir pedido, oferta y versión comercial. Una sola marca explícita por combinación. Revisar rebajas y reingresos sin avisar automáticamente. | B43, B44, B45, B46, B47 |
| RN34 | Propuesta | Sólo usar fotos autorizadas y hechos confirmados. Un cambio de precio, estado o material invalida una pieza comercial anterior. | B26, B58, B62, B65 |
| RN35 | Solo ensayo | Limitar la prueba a una plantilla vertical vinculada a su versión. No exportar con permisos pendientes ni publicar automáticamente. | B58, B62, B65 |
| RN36 | Solo ensayo | Confirmar por separado guardado y exportación. Un conflicto o fallo conserva el aviso y exige nueva revisión. | B58, B62, B65 |
| RN37 | Propuesta | Diferir disponibilidad agregada por loteo. Cada lote ofrecido tiene su propia referencia y estado. Una imagen ilustrativa no determina inventario. | B02 |
| RN38 | Propuesta | Guardar un contorno o generar una pieza nunca cambia el destino de llegada. Cambiarlo requiere acción expresa y confirmación. | B08, B23, B27, B58 |
| RN39 | Propuesta | La parcela sugerida es tentativa. Confirmar fracción, superficie y autorización de imagen antes de publicarlas. No deducir área comercial a partir del dibujo. | B08, B24, B25, B58 |
| RN40 | Propuesta | Contar cierres por fecha histórica y tipo. Una venta sin monto se identifica como incompleta. Una oferta posterior no borra la venta. | B50 |
| RN41 | Fuera del MVP | Diferir comparaciones generales de demanda hasta acordar períodos, estados y población comparable. | — |
| RN42 | Propuesta | Ordenar actividad por fecha, identificar actor y registro. Diferenciar estado actual, evento histórico y tarea pendiente. | B49 |
| RN43 | Propuesta | Controlar actualización y baja por canal mediante enlace, responsable, fecha y evidencia. La baja interna no acredita la externa. | B40, B51, B52, B60, B64 |
| RN44 | Fuera del MVP | Diferir el formulario público de interesados hasta acordar autorización, atención y baja. No mostrar una simulación como captura real. | — |
| RN45 | Propuesta | Conciliar la planilla por clave de origen, permisos y recuento. El reintento no duplica. Sin autorización no se habilita contacto. | B40, B53, B56, B60, B64 |
| RN46 | Control técnico | NGINX deriva el tráfico a web y API separadas. Empaquetar los servicios propios en Docker. El navegador no accede a la base. | B10, B11, B12, B55, B67, B71, B73 |
| RN47 | Control técnico | Cada control bloqueante requiere caso, versión y evidencia. Un resultado incierto o un defecto crítico sin aislar impide el avance. | B09, B11, B17, B48, B55, B57, B59, B63, B70, B72, B74 |
| RN48 | Control técnico | Verificar el resultado antes de reintentar escrituras. Recuperar datos y archivos en aislamiento y conciliar antes de reabrir. | B12, B48, B54, B55, B57, B59, B66, B68, B69, B70, B71, B73, B74 |
| RN49 | Control técnico | Los originales son privados. La copia autorizada excluye metadatos de ubicación. Revocar acceso impide recuperarla por rutas antiguas bajo control del sistema. | B27, B54, B57, B59, B69 |
| RN50 | Control técnico | La salida distribuida depende de pruebas de fallo, objetivos aceptados, reversión y aprobación. La pérdida regional exige otra estrategia. | B66, B67, B68, B69, B70, B71, B72, B73, B74 |

## Trazabilidad de historias

Las referencias de módulo corresponden al inventario original. Un trabajo puede aportar a una historia de otro módulo. Las historias diferidas no suman horas.

| Historia | Proceso | Módulo | Alcance | Necesidad original | Trabajo | Reglas de origen | Límite |
| --- | --- | --- | --- | --- | --- | --- | --- |
| HU01 | P01 | M04 | MVP | Como integrante de Romero quiero reutilizar la ficha para responder sin volver a reunir fotos y datos. | B33, B37, B39, B61, B63 | RN01 | Requisito completo |
| HU02 | P01 | M04 | MVP | Como integrante de la inmobiliaria quiero ubicar y clasificar mi inventario para poder mostrarlo en conjunto. | B18, B25, B34, B35, B39, B56, B61, B63 | RN01, RN03 | Requisito completo |
| HU03 | P02 | M01 | MVP | Como miembro invitado quiero abrir el panel de mi agencia para operar su inventario. | B13, B15 | RN04, RN05 | Requisito completo |
| HU04 | P02 | M01 | MVP | Como integrante de una agencia quiero que cada equipo trabaje con su propia cartera. | B16 | RN05 | Requisito completo |
| HU05 | P02 | M01 | Asistida | Como operador de Coevo quiero incorporar una inmobiliaria para preparar su sitio. | B13, B14, B60 | RN06 | Configurar la agencia piloto y comprobar el acceso. |
| HU06 | P03 | M02 | MVP | Como operador quiero pegar el aviso existente para aprovechar su información. | B19 | RN07, RN08 | Requisito completo |
| HU07 | P03 | M02 | MVP | Como operador quiero iniciar la carga aunque todavía no tenga una descripción preparada. | B18 | RN08, RN09 | Requisito completo |
| HU08 | P03 | M02 | MVP | Como operador quiero distinguir lo confirmado de lo supuesto para evitar publicar datos falsos. | B19, B20, B28 | RN07 | Requisito completo |
| HU09 | P04 | M03 | MVP | Como operador quiero indicar un paraje para mostrar la zona sin entregar el punto privado. | B22 | RN10, RN11 | Requisito completo |
| HU10 | P04 | M03 | MVP | Como visitante quiero reconocer si puedo usar la ubicación para llegar. | B23 | RN12 | Requisito completo |
| HU11 | P04 | M03 | MVP | Como operador quiero continuar la localización si falla la fuente externa. | B22 | RN11 | Requisito completo |
| HU12 | P05 | M02 | MVP | Como operador quiero retirar una ficha para que deje de verse en el catálogo. | B06, B29, B32 | RN15 | Requisito completo |
| HU13 | P05 | M02 | MVP | Como operador quiero detectar una edición simultánea de la misma ficha. | B21, B29 | RN13 | Requisito completo |
| HU14 | P05 | M02 | MVP | Como agencia quiero identificar quién autorizó publicar el inmueble. | B28, B29, B56 | RN15 | Requisito completo |
| HU15 | P06 | M04 | MVP | Como comprador quiero encontrar propiedades de un grupo en el mapa. | B34, B35 | RN17 | Requisito completo |
| HU16 | P06 | M04 | Después | Como visitante quiero consultar alternativas desde el detalle. | — | RN18 | Posponer las sugerencias de inmuebles similares. Si quedan habilitadas deben respetar la vigencia. |
| HU17 | P06 | M04 | MVP | Como comprador quiero saber qué significa superar una superficie. | B34 | RN17 | Requisito completo |
| HU18 | P07 | M04 | MVP | Como visitante quiero iniciar una consulta sin tener que describir el inmueble. | B33 | RN20 | Requisito completo |
| HU19 | P07 | M04 | Parcial | Como comprador quiero llevar una copia de la propiedad. | B36 | RN21 | Preservar QR e impresión segura donde existan. No crear un nuevo generador de PDF. |
| HU20 | P07 | M04 | MVP | Como interesado quiero saber cuándo debo preguntar el valor. | B05, B20, B33 | RN19 | Requisito completo |
| HU21 | P08 | M04 | MVP | Como vendedor quiero responder con los datos y el enlace ya reunidos. | B07, B37 | RN22 | Requisito completo |
| HU22 | P08 | M04 | MVP | Como vendedor quiero evitar mandar como oferta una propiedad ya cerrada. | B06, B07, B38 | RN22, RN23 | Requisito completo |
| HU23 | P08 | M04 | MVP | Como operador quiero revisar el destinatario antes del envío. | B37, B38 | RN24 | Requisito completo |
| HU24 | P09 | M05 | MVP | Como vendedor quiero registrar una reserva para informar al equipo. | B04, B30 | RN25 | Requisito completo |
| HU25 | P09 | M05 | MVP | Como integrante de la agencia quiero registrar correctamente la venta para consultar el total. | B03, B31 | RN26, RN27 | Requisito completo |
| HU26 | P09 | M05 | MVP | Como operador quiero conocer el efecto de volver a ofrecer una propiedad. | B04, B31 | RN26 | Requisito completo |
| HU27 | P10 | M06 | MVP | Como operador quiero anotar una llamada para encontrar opciones más tarde. | B41, B42, B43 | RN28 | Requisito completo |
| HU28 | P10 | M06 | MVP | Como operador quiero registrar qué tipo de operación pide el interesado. | B42 | RN29 | Requisito completo |
| HU29 | P10 | M06 | MVP | Como miembro del equipo quiero retirar un interesado que pide dejar de figurar. | B44 | RN30 | Requisito completo |
| HU30 | P11 | M06 | MVP | Como asesor quiero ver los avisos pendientes para organizar mi trabajo. | B45, B46, B47 | RN31, RN33 | Requisito completo |
| HU31 | P11 | M06 | MVP | Como asesor quiero interpretar bien el presupuesto al ofrecer campos. | B05, B20, B34, B42, B45 | RN32 | Requisito completo |
| HU32 | P11 | M06 | MVP | Como vendedor quiero marcar a quién ya avisé para quitar un pendiente. | B46, B47 | RN33 | Requisito completo |
| HU33 | P12 | M07 | Prueba | Como operador quiero reutilizar la propiedad para armar un post. | B58, B62, B65 | RN34, RN35 | Probar una pieza reutilizable antes de añadir formatos. |
| HU34 | P12 | M07 | Parcial | Como responsable de la agencia quiero evitar anuncios comerciales incorrectos. | B26, B58 | RN34 | Controlar la exactitud de fotos y anuncios. Sin campañas automáticas. |
| HU35 | P12 | M07 | Prueba | Como editor quiero saber si mis cambios quedaron guardados. | B58, B62, B65 | RN35, RN36 | Distinguir guardado y exportación únicamente en el ensayo. |
| HU36 | P13 | M03 | Después | Como visitante quiero ver cuántos lotes figuran disponibles. | — | RN37 | No prometer inventario de unidades sin confirmar quién administra el desarrollo. |
| HU37 | P13 | M03 | Parcial | Como operador quiero preparar material sin modificar por accidente las indicaciones de llegada. | B08, B23, B58 | RN38 | Corregir H25 o aislar la función. La generación aérea completa queda fuera. |
| HU38 | P13 | M03 | Parcial | Como integrante de la agencia quiero confirmar el terreno antes de difundirlo. | B08, B24, B25, B58 | RN39 | Confirmar la ubicación antes de mostrarla. El contorno automático queda fuera. |
| HU39 | P14 | M08 | MVP | Como integrante de la inmobiliaria quiero saber qué ventas carecen de importe. | B50 | RN40 | Requisito completo |
| HU40 | P14 | M08 | Después | Como responsable quiero interpretar la demanda por tipo. | — | RN41 | Comparar oferta y demanda sólo al acordar criterios y períodos. |
| HU41 | P14 | M08 | MVP | Como integrante del equipo quiero revisar lo último que se cambió. | B49 | RN42 | Requisito completo |
| HU42 | P15 | M09 | Asistida | Como operador de Coevo quiero mantener alineados los avisos de portales con las fichas de la inmobiliaria. | B40, B51, B52, B60, B64 | RN43 | Comprobar manualmente acciones por portal. |
| HU43 | P15 | M09 | Después | Como visitante quiero dejar mis preferencias para que me contacten si aparece algo adecuado. | — | RN44 | Posponer el registro web Avisame hasta validar permisos y atención. |
| HU44 | P15 | M09 | Asistida | Como inmobiliaria quiero conservar las búsquedas de mi planilla al cambiar de herramienta. | B40, B53, B56, B60, B64 | RN45 | Conciliar la planilla en una carga controlada. |

## Procesos BPMN de origen

| Proceso | Nombre | Historias |
| --- | --- | --- |
| [P01](../Analisis-funcional-BPMN/BPMN/P01.bpmn) | El trabajo comercial de Romero | HU01, HU02 |
| [P02](../Analisis-funcional-BPMN/BPMN/P02.bpmn) | Agencia, invitación y entrada al panel | HU03, HU04, HU05 |
| [P03](../Analisis-funcional-BPMN/BPMN/P03.bpmn) | Alta a partir de texto o carga manual | HU06, HU07, HU08 |
| [P04](../Analisis-funcional-BPMN/BPMN/P04.bpmn) | Ubicación, contorno y precisión pública | HU09, HU10, HU11 |
| [P05](../Analisis-funcional-BPMN/BPMN/P05.bpmn) | Guardar, publicar y retirar una ficha | HU12, HU13, HU14 |
| [P06](../Analisis-funcional-BPMN/BPMN/P06.bpmn) | Encontrar inmuebles en el catálogo | HU15, HU16, HU17 |
| [P07](../Analisis-funcional-BPMN/BPMN/P07.bpmn) | Leer, consultar e imprimir la ficha | HU18, HU19, HU20 |
| [P08](../Analisis-funcional-BPMN/BPMN/P08.bpmn) | Responder enviando una ficha | HU21, HU22, HU23 |
| [P09](../Analisis-funcional-BPMN/BPMN/P09.bpmn) | Reservar, cerrar y volver a ofrecer | HU24, HU25, HU26 |
| [P10](../Analisis-funcional-BPMN/BPMN/P10.bpmn) | Registrar y eliminar interesados | HU27, HU28, HU29 |
| [P11](../Analisis-funcional-BPMN/BPMN/P11.bpmn) | Cruzar oferta y demanda y marcar avisos | HU30, HU31, HU32 |
| [P12](../Analisis-funcional-BPMN/BPMN/P12.bpmn) | Preparar publicaciones y videos | HU33, HU34, HU35 |
| [P13](../Analisis-funcional-BPMN/BPMN/P13.bpmn) | Loteos y pieza «Desde arriba» | HU36, HU37, HU38 |
| [P14](../Analisis-funcional-BPMN/BPMN/P14.bpmn) | Interpretar el resumen de actividad | HU39, HU40, HU41 |
| [P15](../Analisis-funcional-BPMN/BPMN/P15.bpmn) | Portales y seguimiento fuera del sistema | HU42, HU43, HU44 |

## Requisitos de producto

| ID | Requisito | Prueba de referencia | Trabajo |
| --- | --- | --- | --- |
| A01 | Aislar las inmobiliarias | Usar la misma referencia en dos agencias de ensayo. Una cuenta revocada pierde el acceso. Ninguna consulta, descarga o cambio cruza agencias. | B13, B14, B15, B16, B17, B54, B55, B57 |
| A02 | Validar la cartera inicial | Toda referencia queda validada u oculta. Las rutas y los datos de demostración quedan fuera de la publicación real, también ante un error de conexión. | B01, B02, B18, B29, B56, B57, B61 |
| A03 | Cargar y revisar una oferta | Un precio ambiguo queda pendiente. Si se marca «a consultar», la ficha lo indica. Dos operadores que editan la misma versión reciben un aviso de conflicto. | B05, B18, B19, B20, B21, B25, B28, B57 |
| A04 | Ubicar sin revelar el acceso | Al elegir zona aproximada, la web, las descargas y el mensaje omiten el punto privado. Confirmar el contorno no modifica la entrada. Sin acceso confirmado no se ofrece navegación exacta. | B08, B22, B23, B24, B25, B57 |
| A05 | Preparar material autorizado | Un archivo privado queda fuera de la ficha y sus descargas públicas. Un cambio de precio invalida el borrador de una pieza con el precio anterior. | B08, B26, B27, B54, B57 |
| A06 | Autorizar la publicación | El visitante ve sólo la versión confirmada. Una edición pendiente no modifica lo compartido. Al retirar la oferta, el enlace viejo deja de ofrecerla. | B06, B21, B28, B29, B32, B57 |
| A07 | Encontrar desde el mapa o la lista | Un campo de 50 ha a USD 2.000/ha queda fuera de un tope total de USD 5.000. Con USD 100.000 entra si los demás filtros coinciden. | B05, B20, B34, B35, B39, B45, B55, B57, B63 |
| A08 | Abrir una ficha de marca | La dirección abre desde un teléfono sin cuenta. Una baja no redirige a otra oferta. Si ya hay material impreso con QR, apunta a la misma referencia y respeta el retiro. | B32, B33, B36, B39, B57, B63 |
| A09 | Preparar la respuesta en WhatsApp | Reservar desde otro dispositivo mientras se redacta. El sistema frena la oferta anterior antes de salir a WhatsApp. Cancelar en el canal no marca entrega ni aviso realizado. | B06, B07, B37, B38, B39, B55, B57, B61, B63 |
| A10 | Reservar, cerrar y volver a ofrecer | Dos cambios simultáneos no se pisan. Al cerrar por USD 12.500,00 se conserva ese monto exacto. El nuevo alquiler no borra la venta ni cambia el enlace anterior a una oferta distinta. | B03, B04, B30, B31, B54, B57 |
| A11 | Registrar un pedido y su responsable | Un pedido de alquiler no se interpreta como compra. La baja excluye a la persona de la lista activa y detiene los avisos. Acordar el tratamiento de su historial. El equipo puede identificar qué sigue pendiente y quién debe actuar. | B41, B42, B43, B44, B57, B64 |
| A12 | Explicar coincidencias y evitar repeticiones | Una ficha oculta no se sugiere. La misma versión marcada no vuelve a aparecer. Una rebaja queda para revisión humana según el criterio acordado con Romero. | B05, B06, B45, B46, B47, B48, B57, B64 |
| A13 | Revisar la jornada | Al reofrecer un inmueble, la operación anterior permanece en su período. Una venta sin monto sigue identificada como incompleta y jamás se interpreta como venta por cero. | B31, B49, B50, B57, B64 |
| A14 | Controlar la planilla y los portales | Repetir la carga de prueba sin duplicar pedidos. Una baja queda pendiente por canal hasta verificar la URL. Si no hay confirmación, se informa la tarea abierta. | B40, B51, B52, B53, B56, B57, B60, B61, B64 |
| A15 | Probar un video con datos de la ficha | Comparar el tiempo y las correcciones contra la tarea habitual. Cambiar precio o estado exige revisar la pieza antes de exportar. La prueba no mueve el punto de llegada. | B58, B62, B65 |

## Fuera del compromiso base

Además de HU16, HU36, HU40 y HU43, se difieren conectores automáticos de escritura, bots y campañas, autogestión de altas y facturación, cuotas y contratos, estudios agronómicos y generación avanzada de video. El ensayo no compromete continuidad regional. Una ampliación requiere estimar el trabajo adicional.

## Cómo usar la planilla

En **Backlog**, actualizar el estado, horas por rol, responsable y evidencia de cada ID. En **Decisiones**, documentar la aprobación y su evidencia. En **Previas**, filtrar por el trabajo para ver cada condición pendiente. **Sprints** permite cambiar la capacidad en F31 a H31. Sus totales cuentan aceptados con evidencia y previas directas documentadas. La comprobación de previas es directa, por lo que hay que revisar la cadena completa si se reabre un trabajo anterior. El calendario, las relaciones y los ID son la línea base fija. Si cambia el alcance, revisar también la matriz de relaciones y los rangos de fórmulas.

## Fuentes y versión

Referencias relativas a la carpeta de informes original. El paquete portable contiene una copia de los procesos BPMN y las fuentes citadas.

| Documento | Uso |
| --- | --- |
| [Alcance y requisitos](../Propuesta-MVP/Propuesta-MVP-Coevo.md) | M01 a M09, A01 a A15, tratamiento de las 44 historias y piloto. |
| [Análisis funcional](../Analisis-funcional-BPMN/Historias-y-reglas.md) | HU01 a HU44 y RN01 a RN45. El antecedente describe el proyecto y puede contener defectos. |
| [Manual y BPMN](../Analisis-funcional-BPMN/Manual-funcional-Coevo-BPMN.md) | P01 a P15 y sus recorridos originales. |
| [Auditoría](../Hallazgos-Coevo.csv) | Hallazgos H01 a H48. Sólo los ocho críticos reciben compromiso de contención inicial. |
| [Plan previo](../Plan-implementacion-SaaS-Coevo.md) | Estimación original de F0. Sus tareas A1 a A8 no son los requisitos A01 a A08 de producto. |
| [Arquitectura objetivo](../Analisis-funcional-BPMN/Arquitectura-objetivo.md) | Capacidad semanal, continuidad y condiciones de producción. |
| [Presupuesto técnico](../Analisis-funcional-BPMN/Costos-por-etapa.csv) | F0 a F5, esfuerzo por rol. F6 y cobro automatizado se excluyen. |
| [Discovery competitivo](../Discovery-competencia/discovery.md) | T1 a T8 son escenarios de comparación. Las prestaciones comerciales no están certificadas por este backlog. |
