# Coevo Inmobiliarias | Backlog del MVP con ZEN Engine · R2

[Índice](../LEEME.md) · [Planilla editable](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Coevo-Backlog-ZEN-R2.xlsx) · [CSV](Backlog-MVP-Coevo.csv) · [Especificaciones](../Especificacion-funcional/LEEME.md) · [Matriz](../ZEN/Matriz-reglas.md)

## Plan de entrega

18 sprints de preparación y uno de piloto, de dos semanas. El objetivo sigue siendo que Romero pueda responder desde una oferta verificada y hacer seguimiento sin duplicar avisos. El lanzamiento distribuido y el video tienen presupuesto separado.

Se conservan B01 a B74 y los identificadores originales de historias y reglas. B75 a B82 se insertan por dependencias. El orden de ejecución lo define el sprint. La suma de 70 trabajos base, tres opcionales y nueve condicionados da 82. No se agrega un módulo de edición de reglas.

| Tramo | Ventana | Trabajos | Desarrollo h | Calidad h | Producto h | Horas | USD equipo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MVP | S01–S18 | 68 | 954 | 318 | 229 | 1501 | 45.475 |
| Piloto | S19 | 2 | 20 | 11 | 12 | 43 | 1.220 |
| Base | S01–S19 sin video | 70 | 974 | 329 | 241 | 1544 | 46.695 |
| Video | S17–S19 opcional | 3 | 28 | 9 | 8 | 45 | 1.360 |
| Producción | S20–S24 condicional | 9 | 220 | 67 | 35 | 322 | 9.915 |
| Todo | Incluye opciones | 82 | 1222 | 405 | 284 | 1911 | 57.970 |

Estimación de mano de obra en USD. Desarrollo y operaciones a 35 por hora, calidad a 20 y producto a 25 según las hipótesis del anexo anterior. Sin impuestos, hosting, soporte recurrente, costos del cliente, esperas ni un nuevo recargo de contingencia. Cada sprint agregado supone 54, 18 y 12 horas respectivamente, 84 horas y USD 2.550. Se estiman ambos en USD 5.100. La base anterior de 1.376 horas equivale a USD 41.595 con esas tarifas. La base R2 asciende a 1.544 horas y USD 46.695. Las filas Base y Todo son subtotales que no deben sumarse entre sí. El video y la producción no forman parte de la base.

## Prioridades y capacidad

P0 bloquea el tramo. P1 es obligatorio para terminarlo. P2 corresponde al ensayo prescindible. En cada quincena hay hasta 60 h de desarrollo y operaciones, 20 h de calidad y 16 h de producto. La capacidad de un rol no sustituye la de otro. Estimar de nuevo tras S02, S04, S07 y S13 con tiempos observados. Se asumen disponibilidad y decisiones a tiempo.

El orden dentro de cada sprint sigue las dependencias. El responsable debe adjuntar evidencia antes de aceptar un trabajo. Las decisiones D requieren una persona, fecha y conformidad. Las tareas sensibles de acceso, seguridad y auditoría necesitan aprobación expresa antes de escribir código. Revisar cualquier operación sobre datos o recuperación antes de ejecutarla.

## Ocho críticos iniciales

| Hallazgo | Trabajo | Objetivo |
| --- | --- | --- |
| H33 | B01 | Decidir las once referencias |
| H29 | B02 | Aislar las muestras |
| H01 | B03 | Interpretar importes argentinos |
| H07 | B04 | Impedir cierres incompatibles |
| H02 | B05 | Distinguir total y precio por hectárea |
| H05 | B06 | Bloquear fichas ocultas |
| H06 | B07 | Frenar ofertas cerradas |
| H25 | B08 | Proteger el destino de llegada |

B09 reúne las evidencias y bloquea el paso a S03 si no se demuestra la contención.

## Dependencias de la revisión

```mermaid
flowchart LR
    C["B01 a B09 · críticos"] --> P["S03 a S06 · base"]
    P --> A["S07 · B75 a B78"]
    A --> B["S08 y S09 · B28 y B29"]
    B --> D["S10 a S12 · catálogo y pedidos"]
    D --> E["S13 · B79 a B82"]
    E --> F["S14 · B45 a B47"]
    F --> G["B55 y B57 · fallas y pruebas"]
    G --> H["S18 · B59 y B61"]
    H --> I["S19 · piloto"]
```

S07 prepara RN08 con indicadores sintéticos. En S08 se integran las fotos de B26 y B27 y se prueba B28. S13 prueba RN31 y RN33 con casos de referencia. S14 completa B45 a B48. B55 prueba fallas en conjunto, B57 repite los controles y B59 requiere D12. Se conserva la aprobación separada del piloto en B61.

| Calendario anterior | R2 |
| --- | --- |
| S01 a S06 | Misma numeración |
| Nuevo | S07 para B75 a B78 |
| S07 a S11 | S08 a S12 |
| Nuevo | S13 para B79 a B82 |
| S12 a S22 | S14 a S24 |

## Épicas y salida

| Épica | Tema | Objetivo | Criterio de salida | Base h | Video h | Producción h |
| --- | --- | --- | --- | --- | --- | --- |
| ET | Plataforma y validación | Conseguir un entorno recuperable y una decisión de lanzamiento respaldada por pruebas. | Se demuestra recuperación y se documenta la autorización del tramo correspondiente. Validar la versión de políticas y la reversión. | 343 | 0 | 322 |
| E01 | Acceso por inmobiliaria | Permitir que cada equipo trabaje sólo con su cartera y su marca. | Revocar acceso y repetir el caso con una referencia igual en otra agencia. | 99 | 0 | 0 |
| E02 | Inventario y publicación | Mantener una fuente confirmada para cada negocio. | Modificar un borrador mientras la ficha autorizada sigue intacta y retirarla sin dejar una oferta activa. RN08 explica faltantes por tipo. | 263 | 0 | 0 |
| E03 | Ubicación y loteos | Ubicar campo, casa y lote con el nivel de detalle permitido. | Diferenciar parcela, acceso y área ofrecida sin revelar el punto privado. | 104 | 0 | 0 |
| E04 | Catálogo y respuesta comercial | Resolver una consulta móvil sin reconstruir la ficha. | Buscar, abrir, preparar texto y frenar un envío obsoleto al cambiar el estado desde otro dispositivo. | 212 | 0 | 0 |
| E05 | Disponibilidad y operaciones | Impedir negocios incompatibles y conservar el historial. | Resolver dos reservas simultáneas y reofertar tras un cierre sin alterar sus cifras. | 94 | 0 | 0 |
| E06 | Interesados y seguimiento | Asignar cada pedido y ofrecer sólo opciones explicables. | Justificar una sugerencia, confirmar un aviso y respetar la baja sin nuevas notificaciones. RN31 y RN33 explican cada opción sin repetir avisos. | 210 | 0 | 0 |
| E07 | Contenido y archivos | Difundir material autorizado sin arrastrar precios anteriores. | Revocar fotos y cortar el acceso. La plantilla optativa tiene aceptación separada. | 56 | 45 | 0 |
| E08 | Panel de control | Ver qué falta atender y entender qué se cerró en el período. | Navegar a pedidos y cierres incompletos y conservar el registro de una venta tras reofertar. | 49 | 0 | 0 |
| E09 | Operación e integraciones | Trasladar búsquedas y controlar los avisos de cada portal con asistencia. | Repetir la conciliación sin duplicados y acreditar por separado las bajas externas. | 114 | 0 | 0 |

## Carga por sprint

Las cargas de S17 a S19 incluyen el ensayo de video. La columna de video detalla las horas ya incluidas.

| Sprint | Semanas | Objetivo | Trabajos | Des. | Calidad | Producto | Total h | Video h | USD equipo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S01 | 1 a 2 | Inventario, demos y cierres | 4 | 42 | 14 | 15 | 71 | 0 | 2.125 |
| S02 | 3 a 4 | Precio rural y vigencia | 5 | 58 | 20 | 13 | 91 | 0 | 2.755 |
| S03 | 5 a 6 | Base técnica reproducible | 4 | 56 | 18 | 15 | 89 | 0 | 2.695 |
| S04 | 7 a 8 | Agencias y acceso | 4 | 56 | 19 | 12 | 87 | 0 | 2.640 |
| S05 | 9 a 10 | Borrador comercial | 4 | 58 | 19 | 13 | 90 | 0 | 2.735 |
| S06 | 11 a 12 | Geografía y lotes | 4 | 56 | 18 | 13 | 87 | 0 | 2.645 |
| S07 | 13 a 14 | ZEN y publicación | 4 | 54 | 18 | 12 | 84 | 0 | 2.550 |
| S08 | 15 a 16 | Fotos y revisión | 3 | 54 | 18 | 12 | 84 | 0 | 2.550 |
| S09 | 17 a 18 | Publicación y disponibilidad | 4 | 58 | 19 | 14 | 91 | 0 | 2.760 |
| S10 | 19 a 20 | Catálogo desde el celular | 4 | 56 | 19 | 12 | 87 | 0 | 2.640 |
| S11 | 21 a 22 | Respuesta por WhatsApp | 4 | 54 | 18 | 15 | 87 | 0 | 2.625 |
| S12 | 23 a 24 | Consultas y responsables | 4 | 54 | 18 | 14 | 86 | 0 | 2.600 |
| S13 | 25 a 26 | Coincidencias y novedades | 4 | 54 | 18 | 12 | 84 | 0 | 2.550 |
| S14 | 27 a 28 | Coincidencias y avisos | 4 | 58 | 19 | 12 | 89 | 0 | 2.710 |
| S15 | 29 a 30 | Jornada y portales | 4 | 54 | 18 | 13 | 85 | 0 | 2.575 |
| S16 | 31 a 32 | Conciliación y recuperación | 3 | 54 | 18 | 11 | 83 | 0 | 2.525 |
| S17 | 33 a 34 | Ensayo integral | 3 | 52 | 17 | 12 | 81 | 27 | 2.460 |
| S18 | 35 a 36 | Versión candidata | 4 | 50 | 17 | 15 | 82 | 10 | 2.465 |
| S19 | 37 a 38 | Piloto con Romero | 3 | 24 | 13 | 14 | 51 | 8 | 1.450 |
| S20 | 39 a 40 | Carga y distribución | 2 | 52 | 15 | 7 | 74 | 0 | 2.295 |
| S21 | 41 a 42 | Continuidad de datos | 2 | 52 | 15 | 7 | 74 | 0 | 2.295 |
| S22 | 43 a 44 | Fallas y reversión | 2 | 52 | 15 | 7 | 74 | 0 | 2.295 |
| S23 | 45 a 46 | Salida por grupos | 2 | 52 | 15 | 7 | 74 | 0 | 2.295 |
| S24 | 47 a 48 | Observación operativa | 1 | 12 | 7 | 7 | 26 | 0 | 735 |

## Decisiones e insumos pendientes

| ID | Valida | Decisión | Si falta | Afecta |
| --- | --- | --- | --- | --- |
| D01 | Producto y Romero | Vigencia de cada referencia, formato monetario, reservas, permisos de cierre y cambio de operación. | Ocultar referencias dudosas. Detener la regla sin acuerdo. | B01, B03, B04 |
| D02 | Responsable técnico | Entorno aislado, copia sintética, muestra geográfica, restauración y autorización técnica de cambios sensibles. | Trabajar sólo con pruebas locales permitidas. | B02, B08, B10, B12, B75 |
| D03 | Romero y Coevo | Roles y permisos aprobados, marca, canal, agencia de ensayo, configuración de Clerk y autorización de implementación de acceso. | No abrir el panel sin atribuciones verificadas. | B13, B14, B15, B16 |
| D04 | Romero y producto | Campos mínimos por tipo, superficie comparable, moneda, límites, derechos de fotos, precisión pública y quién aprueba. | Mantener el borrador privado. | B18, B20, B22, B23, B24, B25, B28, B29, B77, B79 |
| D05 | Responsable comercial | Qué se ve al reservar, cuándo liberar, cierres directos admitidos, impresión y texto de respuesta por estado. | Suspender las acciones dudosas. No exponer montos. | B30, B31, B32, B33, B36, B37 |
| D06 | Romero y Coevo | Muestra anonimizada, permisos, conservación, duplicados, reingresos y rebajas que justifican revisión. | No cargar contactos reales ni activar avisos. | B40, B41, B42, B44, B47, B53, B79, B80 |
| D07 | Operación de Coevo | Canales utilizados, acceso autorizado, responsable, comprobante y plazo de revisión por portal. | Dejar la tarea pendiente por canal. | B51, B52, B60 |
| D08 | Responsable del servicio | Aceptar metas de recuperación, política de copias y datos, soporte, reversión y autorización escrita del piloto. | Continuar con simulaciones y sin tráfico real. | B54, B55, B59, B61 |
| D09 | Agencia y editor | Derechos y autorización para ensayar una plantilla vertical. | Quitar las tres tareas P2 sin mover la fecha base. | B58, B62, B65 |
| D10 | Producto y Romero | Doce casos, disponibilidad del equipo, comparación, costo de asistencia y condiciones de pago. | Extender el piloto si faltan observaciones. | B63, B64 |
| D11 | Titular del servicio | Demanda, otras dos agencias, presupuesto, guardia, proveedor, aprobación de objetivos y del cambio de tráfico. | No contratar ni migrar tráfico automáticamente. | B66, B67, B68, B69, B72, B73, B74 |
| D12 | Producto, Romero y técnica | Designar responsables y aprobar el lote de políticas, la evidencia exigida por agencia, el paso a modo activo y la reversión. | Evaluación de ensayo sin efectos. No activar el lote ni iniciar el piloto sin conformidad documentada. | B59 |

## Inventario, respuesta y criterios de salida

| Situación | Catálogo | Enlace | Ofrecer |
| --- | --- | --- | --- |
| Borrador u oculta | Fuera del mapa y la lista | Sin datos públicos | Bloquear |
| Publicada y disponible | En mapa o lista autorizada | Ficha y consulta | Permitir tras validar |
| Publicada y reservada | Fuera de disponibles | Reserva sin oferta activa | Pausar |
| Cierre publicado | Fuera de disponibles | Cierre sin importe privado | Bloquear |
| Retirada | Fuera de todos los listados | Mensaje neutro de baja | Bloquear |

Bloquear el piloto si hay mezcla de agencias, errores monetarios, divulgación de ubicación privada, oferta no vigente, duplicación de avisos o diferencias de política críticas sin resolver. Exigir conformidad con la evidencia de las [32 pruebas propuestas](../Especificacion-funcional/Pruebas-de-integracion.csv). Los ensayos de las tablas aisladas no acreditan la integración.

## Trabajos detallados

### S01 · Inventario, demos y cierres

Semanas 1 a 2. Cuatro críticos probados. Ninguna referencia dudosa sale al público.

#### B01 · Decidir las once referencias

**P0 · E02 · MVP · Asistida · 17 h** (6 desarrollo, 2 calidad, 9 producto)

Como responsable de Romero quiero revisar la cartera inicial para publicar sólo ofertas autorizadas.

1. Las once referencias tienen fuente, fecha, responsable, vigencia, precio y permiso o motivo de bloqueo.
2. El campo de 188 ha y cualquier dato contradictorio quedan ocultos hasta confirmación, incluso tras una carga incompleta.

**Previas** — · **Decisiones** D01 · **Reglas** RN03, RN15, RN16 · **Historias** — · **Requisitos** A02 · **Hallazgos** H33, H34, H35

#### B02 · Aislar las muestras

**P0 · E04 · MVP · Técnica · 10 h** (6 desarrollo, 3 calidad, 1 producto)

Como agencia quiero separar la demostración para que nadie consulte inventario ficticio.

1. En una compilación pública, /romero/lote y /romero/muestra responden 404 con y sin base.
2. El paquete público excluye la geometría de ejemplo. Sin conexión jamás reaparece el catálogo de prueba.

**Previas** — · **Decisiones** D02 · **Reglas** RN06, RN16, RN37 · **Historias** — · **Requisitos** A02 · **Hallazgos** H29, H32

#### B03 · Interpretar importes argentinos

**P0 · E05 · MVP · Historia · 18 h** (12 desarrollo, 4 calidad, 2 producto)

Como vendedor quiero ver el importe interpretado antes de guardar para evitar alterar el valor de una venta.

1. USD 12.500,00 se lee igual en el detalle y en el resumen autorizado después de recargar.
2. Se rechazan formatos ambiguos antes de escribir. Los históricos dudosos se listan para cotejo individual.

**Previas** — · **Decisiones** D01 · **Reglas** RN26, RN27 · **Historias** HU25 · **Requisitos** A10 · **Hallazgos** H01

#### B04 · Impedir cierres incompatibles

**P0 · E05 · MVP · Historia · 26 h** (18 desarrollo, 5 calidad, 3 producto)

Como operador quiero que la operación limite los cambios de estado para preservar cada negocio.

1. Una venta cerrada rechaza el cambio directo a alquiler. Una oferta nueva no hereda reservas.
2. Dos cambios simultáneos sobre la misma versión dejan un único cierre y un conflicto visible.

**Previas** — · **Decisiones** D01 · **Reglas** RN25, RN26 · **Historias** HU24, HU26 · **Requisitos** A10 · **Hallazgos** H07, H19

### S02 · Precio rural y vigencia

Semanas 3 a 4. Ocho críticos con evidencia o contención demostrada. Autorizar el siguiente tramo.

#### B05 · Distinguir total y precio por hectárea

**P0 · E02 · MVP · Historia · 24 h** (16 desarrollo, 5 calidad, 3 producto)

Como asesor quiero comparar el presupuesto en la unidad pedida para descartar ofertas fuera de rango.

1. 50 ha a USD 2.000/ha equivalen a USD 100.000. Tanto el buscador como el cruce rechazan un tope total de USD 5.000.
2. Sin superficie o moneda confirmada, el total queda pendiente. Un precio a consultar no se convierte en cero.

**Previas** B03 · **Decisiones** — · **Reglas** RN19, RN32 · **Historias** HU20, HU31 · **Requisitos** A03, A07, A12 · **Hallazgos** H02, H03

#### B06 · Bloquear fichas ocultas

**P0 · E02 · MVP · Historia · 16 h** (10 desarrollo, 4 calidad, 2 producto)

Como editor quiero que ocultar una oferta corte su difusión desde cualquier pantalla.

1. Tras ocultarla, desaparece de Propiedades para envío, Mandar y sugerencias a interesados. Sigue en administración.
2. Abrir una selección previa exige revalidarla. Si continúa oculta, el sistema bloquea el mensaje y el enlace comercial.

**Previas** B01, B04 · **Decisiones** — · **Reglas** RN15, RN16, RN22, RN23 · **Historias** HU12, HU22 · **Requisitos** A06, A09, A12 · **Hallazgos** H05

#### B07 · Frenar ofertas cerradas

**P0 · E04 · MVP · Historia · 16 h** (10 desarrollo, 4 calidad, 2 producto)

Como vendedor quiero conocer el estado antes de enviar para evitar ofrecer algo ya cerrado.

1. La reserva, venta o alquiler interrumpe la preparación comercial en mapa, lista y vista previa.
2. Una ficha histórica permitida indica el estado y omite el importe privado. Quedan deshabilitadas las acciones de oferta.

**Previas** B06 · **Decisiones** — · **Reglas** RN22, RN23 · **Historias** HU21, HU22 · **Requisitos** A09 · **Hallazgos** H06

#### B08 · Proteger el destino de llegada

**P0 · E03 · MVP · Historia · 17 h** (12 desarrollo, 3 calidad, 2 producto)

Como editor quiero trabajar sobre un contorno sin desplazar el acceso que recibe el comprador.

1. Con puntos distintos, editar el contorno deja intactos el destino y su enlace público.
2. Si no se puede aislar la escritura, se deshabilita la función y se prueba su inaccesibilidad. Reactivarla exige repetir el ensayo.

**Previas** — · **Decisiones** D02 · **Reglas** RN38, RN39 · **Historias** HU37, HU38 · **Requisitos** A04, A05 · **Hallazgos** H25

#### B09 · Aceptar la contención inicial

**P0 · ET · MVP · Validación · 18 h** (10 desarrollo, 4 calidad, 4 producto)

Como responsable de calidad quiero evidencias de los ocho críticos antes de ampliar el sistema.

1. La matriz contiene versión, entrada, resultado y evidencia por hallazgo. Se repiten los ocho escenarios sobre datos de prueba.
2. Un fallo abierto bloquea el avance a la versión siguiente. La contención sólo vale si la ruta afectada queda inaccesible.

**Previas** B01, B02, B03, B04, B05, B06, B07, B08 · **Decisiones** — · **Reglas** RN47 · **Historias** — · **Requisitos** — · **Hallazgos** H47

### S03 · Base técnica reproducible

Semanas 5 a 6. Una lectura atraviesa el proxy y la API en un entorno Docker reconstruible.

#### B10 · Arrancar los servicios en Docker

**P0 · ET · MVP · Técnica · 27 h** (20 desarrollo, 5 calidad, 2 producto)

Como desarrollador quiero levantar la aplicación desde cero para reproducir un fallo de forma aislada.

1. En un entorno limpio arrancan NGINX, web, API y PostgreSQL con PostGIS. La guía explica cómo preparar datos sintéticos.
2. Al reiniciar la API los datos persisten. Las pruebas distinguen servicio iniciado de servicio listo y no exponen la base al navegador.

**Previas** B09 · **Decisiones** D02 · **Reglas** RN46 · **Historias** — · **Requisitos** — · **Hallazgos** H45, H46

#### B11 · Separar la API del frontend

**P0 · ET · MVP · Técnica · 26 h** (18 desarrollo, 6 calidad, 2 producto)

Como equipo técnico quiero un contrato versionado para evolucionar web y backend de forma independiente.

1. Una lectura de prueba recorre NGINX, Next.js y la API por rutas diferenciadas. Se comprueban respuesta válida y error conocido.
2. La web no requiere acceso directo a la base. Si la API no responde, muestra indisponibilidad sin datos simulados.

**Previas** B10 · **Decisiones** — · **Reglas** RN46, RN47 · **Historias** — · **Requisitos** — · **Hallazgos** H42

#### B12 · Ensayar el esquema de datos

**P0 · ET · MVP · Técnica · 24 h** (16 desarrollo, 5 calidad, 3 producto)

Como operador técnico quiero migraciones repetibles para poder reconstruir una instalación de prueba.

1. Sobre una base limpia se verifican la extensión espacial, referencias por agencia, versiones y relación inmueble-oferta.
2. Una segunda ejecución no duplica registros. Ante una migración interrumpida se recupera el estado comprobado y se concilian recuentos.

**Previas** B10 · **Decisiones** D02 · **Reglas** RN46, RN48 · **Historias** — · **Requisitos** — · **Hallazgos** H41

#### B13 · Acordar roles y casos de referencia

**P1 · E01 · MVP · Validación · 12 h** (2 desarrollo, 2 calidad, 8 producto)

Como responsable de agencia quiero distribuir atribuciones para saber quién prepara, autoriza, cierra y retira.

1. Romero y Coevo revisan una matriz de acciones por rol. Las decisiones sin resolver siguen denegadas.
2. Quedan tres ejemplos anonimizados de campo, casa y lote, el circuito actual y las personas que validarán las pruebas.

**Previas** B09 · **Decisiones** D03 · **Reglas** RN03, RN04, RN05, RN06 · **Historias** HU03, HU05 · **Requisitos** A01 · **Hallazgos** H44

### S04 · Agencias y acceso

Semanas 7 a 8. Dos agencias ensayan la misma referencia sin compartir datos.

#### B14 · Configurar dos agencias de ensayo

**P1 · E01 · MVP · Asistida · 20 h** (12 desarrollo, 4 calidad, 4 producto)

Como operador de Coevo quiero dar de alta agencias y sus marcas para preparar el piloto.

1. Cada agencia tiene identificador, dirección propia, nombre y canal de contacto confirmados. Se acepta igual referencia en agencias diferentes.
2. Una dirección de agencia repetida se rechaza. Repetir la carga no mezcla cartera, contacto ni identidad visual.

**Previas** B12, B13 · **Decisiones** D03 · **Reglas** RN04, RN06 · **Historias** HU05 · **Requisitos** A01 · **Hallazgos** H43

#### B15 · Entrar al panel con Clerk

**P0 · E01 · MVP · Historia · 29 h** (20 desarrollo, 6 calidad, 3 producto)

Como miembro invitado quiero iniciar sesión para trabajar únicamente con una membresía vigente.

1. Con sesión verificable y membresía activa se abre el panel de la agencia asignada. El catálogo público sigue sin pedir cuenta.
2. Una invitación sola, una sesión inválida o la imposibilidad de verificarla impiden el acceso privado.

**Previas** B11, B14 · **Decisiones** D03 · **Reglas** RN04, RN05, RN06 · **Historias** HU03 · **Requisitos** A01 · **Hallazgos** —

#### B16 · Autorizar en la API por agencia

**P0 · E01 · MVP · Historia · 27 h** (18 desarrollo, 6 calidad, 3 producto)

Como administrador quiero limitar cada acción y revocar permisos para proteger la cartera.

1. Con la misma referencia en dos agencias, sólo se lee o modifica lo permitido. El soporte requiere asignación explícita.
2. Tras la baja local, la siguiente petición privada se deniega aun con sesión previa. El cambio conserva autor y fecha.

**Previas** B15 · **Decisiones** D03 · **Reglas** RN04, RN05 · **Historias** HU04 · **Requisitos** A01 · **Hallazgos** —

#### B17 · Probar el aislamiento de forma continua

**P0 · E01 · MVP · Técnica · 11 h** (6 desarrollo, 3 calidad, 2 producto)

Como responsable de calidad quiero probar las dos agencias con cada entrega para detectar cruces de datos.

1. La prueba automática compara lectura, escritura y sesión revocada con identidades de ensayo.
2. Cada recurso nuevo amplía la prueba antes de aceptarse. Una respuesta con contenido ajeno bloquea el despliegue.

**Previas** B16 · **Decisiones** — · **Reglas** RN05, RN47 · **Historias** — · **Requisitos** A01 · **Hallazgos** —

### S05 · Borrador comercial

Semanas 9 a 10. Una ficha puede iniciarse a mano o desde texto y corregirse sin pisar otra edición.

#### B18 · Crear un inmueble y su primera oferta

**P1 · E02 · MVP · Historia · 30 h** (20 desarrollo, 6 calidad, 4 producto)

Como operador quiero iniciar una ficha manual para registrar un inmueble aunque falten datos.

1. Se guarda un borrador con agencia, referencia única, tipo y operación explícitos. Al reabrir se distinguen inmueble y oferta.
2. Una referencia ya usada en la agencia produce una alternativa o un error identificable. El borrador no figura en el catálogo.

**Previas** B12, B17 · **Decisiones** D04 · **Reglas** RN01, RN03, RN08, RN09, RN13 · **Historias** HU07, HU02 · **Requisitos** A02, A03 · **Hallazgos** —

#### B19 · Revisar un aviso pegado

**P1 · E02 · MVP · Historia · 21 h** (14 desarrollo, 4 calidad, 3 producto)

Como operador quiero aprovechar un texto existente para completar sólo los datos que reconozco.

1. El sistema separa texto, sugerencias y campos confirmados. «Gastronomía» no confirma gas y «no se alquila» no define alquiler.
2. Con texto vacío o ambiguo queda disponible la edición manual. Nada inferido se aprueba por defecto.

**Previas** B18 · **Decisiones** — · **Reglas** RN07, RN08 · **Historias** HU06, HU08 · **Requisitos** A03 · **Hallazgos** H13, H14

#### B20 · Normalizar precios y medidas

**P1 · E02 · MVP · Historia · 25 h** (16 desarrollo, 5 calidad, 4 producto)

Como asesor quiero capturar moneda, base, medidas y financiación para comunicar el mismo valor en todos los canales.

1. 28,5 ha equivalen a 285.000 m². Se distinguen superficie cubierta, terreno y superficie ofrecida. Las cifras ambiguas requieren confirmación.
2. El vendedor elige precio informado o a consultar. Sólo se guarda financiación declarada. Faltantes críticos bloquean aprobación.

**Previas** B05, B18 · **Decisiones** D04 · **Reglas** RN07, RN08, RN19, RN32 · **Historias** HU08, HU20, HU31 · **Requisitos** A03, A07 · **Hallazgos** H03, H04, H15

#### B21 · Detectar ediciones simultáneas

**P1 · E02 · MVP · Historia · 14 h** (8 desarrollo, 4 calidad, 2 producto)

Como editor quiero comparar mi versión con la guardada para no pisar el trabajo del equipo.

1. Al guardar dos ediciones de la misma versión sólo la primera modifica la ficha. La otra muestra el conflicto.
2. El segundo editor puede recargar y revisar sus cambios sin publicarlos. La versión confirmada sigue identificable.

**Previas** B18 · **Decisiones** — · **Reglas** RN13 · **Historias** HU13 · **Requisitos** A03, A06 · **Hallazgos** H17

### S06 · Geografía y lotes

Semanas 11 a 12. El acceso privado no se confunde con la zona pública ni con el contorno.

#### B22 · Separar punto privado y zona pública

**P1 · E03 · MVP · Historia · 27 h** (18 desarrollo, 5 calidad, 4 producto)

Como operador quiero ubicar el inmueble por paraje o manualmente para mantenerlo localizable aun sin buscador geográfico.

1. Se persisten en PostGIS punto privado y representación pública diferenciados. Al fallar la búsqueda se admite corrección manual.
2. Una zona aproximada sólo entrega la representación autorizada. El centro de localidad nunca habilita por sí solo la llegada exacta.

**Previas** B12, B18 · **Decisiones** D04 · **Reglas** RN10, RN11 · **Historias** HU09, HU11 · **Requisitos** A04 · **Hallazgos** H36

#### B23 · Verificar la entrada real

**P0 · E03 · MVP · Historia · 19 h** (12 desarrollo, 5 calidad, 2 producto)

Como visitante quiero distinguir una referencia aproximada de un acceso válido para organizar la visita.

1. Sólo un acceso confirmado y autorizado como exacto genera indicaciones. Un cambio de contorno no cambia la entrada.
2. Al reducir la precisión desaparecen el destino exacto, el enlace de navegación y sus coordenadas de la respuesta pública.

**Previas** B22, B08 · **Decisiones** D04 · **Reglas** RN12, RN38 · **Historias** HU10, HU37 · **Requisitos** A04 · **Hallazgos** H25, H36

#### B24 · Revisar el terreno

**P1 · E03 · MVP · Historia · 25 h** (16 desarrollo, 5 calidad, 4 producto)

Como operador quiero confirmar el contorno para diferenciar el predio de la fracción ofrecida.

1. Se conserva la fuente del dibujo y su condición tentativa hasta revisión. El cálculo geométrico no reemplaza la medida comercial.
2. Un polígono dudoso o repetido no duplica el área publicada. Un dibujo en píxeles no se usa como parcela georreferenciada.

**Previas** B20, B22 · **Decisiones** D04 · **Reglas** RN11, RN39 · **Historias** HU38 · **Requisitos** A04 · **Hallazgos** H26, H27, H28

#### B25 · Cargar un lote individual

**P1 · E03 · MVP · Historia · 16 h** (10 desarrollo, 3 calidad, 3 producto)

Como vendedor quiero identificar el lote y su superficie dentro de un conjunto para evitar anunciar todo el predio.

1. Dos lotes de un conjunto conservan referencias, medidas y ofertas separadas. Una reserva posterior sólo afectará al lote elegido.
2. Si falta confirmar qué fracción se vende, se bloquea la publicación. No se calcula stock global del loteo.

**Previas** B20, B22 · **Decisiones** D04 · **Reglas** RN01, RN03, RN09, RN39 · **Historias** HU02, HU38 · **Requisitos** A03, A04 · **Hallazgos** H35

### S07 · ZEN y publicación

Semanas 13 a 14. Adaptador, paquete y mínimos por tipo probados en aislamiento.

#### B75 · Empaquetar ZEN en la API y el trabajador

**P0 · ET · MVP · Habilitador · 23 h** (16 desarrollo, 5 calidad, 2 producto)

Como responsable técnico quiero validar las tablas en cada imagen para evitar diferencias entre réplicas.

1. En la imagen Linux objetivo, API y trabajador cargan el mismo paquete y superan casos conocidos sin red. Se fijan SDK, arquitectura y versiones.
2. Un archivo alterado, nodo no admitido o dependencia nativa ausente frena la nueva versión. Sigue disponible la última versión sana.

**Previas** B10, B11, B17 · **Decisiones** D02 · **Reglas** RN46, RN47 · **Historias** — · **Requisitos** — · **Hallazgos** —

#### B76 · Aislar y versionar las decisiones

**P0 · ET · MVP · Habilitador · 23 h** (14 desarrollo, 5 calidad, 4 producto)

Como operador de Coevo quiero identificar la política aplicada por agencia para poder explicar y revertir un resultado.

1. Dos agencias con el mismo identificador de oferta usan sus políticas asignadas. Falta de asignación, tipo inválido o salida inesperada bloquean la decisión.
2. Persistir sólo versión, huella y códigos en el comando o aviso. Un reintento confirmado devuelve el mismo resultado sin ejecutar la regla otra vez.

**Previas** B75, B12 · **Decisiones** — · **Reglas** RN05, RN47, RN48 · **Historias** — · **Requisitos** A01 · **Hallazgos** —

#### B77 · Modelar mínimos por tipo en RN08

**P0 · E02 · MVP · Historia · 22 h** (14 desarrollo, 4 calidad, 4 producto)

Como responsable quiero saber qué falta según el tipo antes de aprobar una ficha.

1. Con ejemplos acordados de campo, casa y lote, la tabla informa el faltante preciso. Un borrador incompleto sigue editable y privado.
2. Los permisos, la zona, la referencia y el precio se verifican por separado. Un resultado conforme jamás publica ni autoriza por sí solo.

**Previas** B20, B24, B76 · **Decisiones** D04 · **Reglas** RN08, RN15, RN19 · **Historias** HU08, HU14 · **Requisitos** A03, A06 · **Hallazgos** —

#### B78 · Ensayar fallas y reversión del paquete

**P0 · ET · MVP · Habilitador · 16 h** (10 desarrollo, 4 calidad, 2 producto)

Como responsable de calidad quiero demostrar que una falla de decisión no impide retirar una oferta.

1. En el adaptador, forzar error, demora y paquete inválido. Las acciones obligatorias se detienen. La ruta de ocultación queda independiente.
2. Restaurar el paquete aprobado anterior, comprobar huellas y repetir casos. Registrar divergencias en modo sombra sin efectos ni entradas privadas.

**Previas** B77 · **Decisiones** — · **Reglas** RN08, RN47, RN48 · **Historias** — · **Requisitos** A06 · **Hallazgos** —

### S08 · Fotos y revisión

Semanas 15 a 16. La vista previa usa únicamente material autorizado y distingue cada versión.

#### B26 · Preparar fotos y portada

**P1 · E07 · MVP · Historia · 26 h** (18 desarrollo, 5 calidad, 3 producto)

Como editor quiero ordenar las imágenes autorizadas para elegir la portada de cada oferta.

1. Se registra autorización, orden y portada. El panel vuelve a abrir sin fotos y muestra qué falta.
2. Una carga interrumpida identifica los archivos pendientes. Reintentar no duplica imágenes ni sustituye la portada aceptada.

**Previas** B17, B18 · **Decisiones** — · **Reglas** RN14, RN19, RN34 · **Historias** HU34 · **Requisitos** A05 · **Hallazgos** H21

#### B27 · Restringir la descarga de archivos

**P0 · E07 · MVP · Técnica · 30 h** (20 desarrollo, 7 calidad, 3 producto)

Como responsable de agencia quiero controlar cada descarga para preservar fotos privadas y ubicaciones.

1. Sólo se entrega la copia pública autorizada sin metadatos de ubicación. El original y los archivos de otra agencia quedan restringidos.
2. Revocar permiso corta nuevas descargas por enlace anterior. Se comprueba el tratamiento de cachés y se registra el resultado.

**Previas** B23, B26 · **Decisiones** — · **Reglas** RN14, RN38, RN49 · **Historias** — · **Requisitos** A05 · **Hallazgos** H30, H31

#### B28 · Revisar la vista previa

**P1 · E02 · MVP · Historia · 28 h** (16 desarrollo, 6 calidad, 6 producto)

Como aprobador quiero ver exactamente lo que se difundirá para decidir la publicación.

1. La vista previa incluye estado, zona, importe y base, medidas, permisos y fotos. Resalta las sugerencias sin confirmar.
2. Una falta obligatoria o un cambio posterior invalida el visto bueno de esa versión. El contenido vigente no se altera. La previa presenta los faltantes de RN08.

**Previas** B19, B20, B21, B23, B24, B25, B27, B78 · **Decisiones** D04 · **Reglas** RN07, RN08, RN15 · **Historias** HU08, HU14 · **Requisitos** A03, A06 · **Hallazgos** H39

### S09 · Publicación y disponibilidad

Semanas 17 a 18. Aprobar, reservar, liberar, cerrar y retirar producen estados coherentes.

#### B29 · Publicar una versión aprobada

**P0 · E02 · MVP · Historia · 28 h** (18 desarrollo, 6 calidad, 4 producto)

Como responsable quiero dejar constancia de qué autoricé para poder explicar cada publicación.

1. Con permiso y versión vigente se registra aprobador, fecha y versión. Se presenta sólo esa instantánea en la consulta pública.
2. Un borrador posterior o una aprobación concurrente obsoleta no reemplaza lo ya publicado. Una referencia sin confirmar sigue oculta. Reevaluar RN08 al aprobar o mostrar. Rechazar u ocultar sigue posible ante fallo del motor.

**Previas** B01, B28, B77 · **Decisiones** D04 · **Reglas** RN13, RN15, RN08 · **Historias** HU12, HU13, HU14 · **Requisitos** A02, A06 · **Hallazgos** H33, H39

#### B30 · Reservar y liberar

**P0 · E05 · MVP · Historia · 25 h** (16 desarrollo, 5 calidad, 4 producto)

Como vendedor quiero reservar o liberar una oferta para mantener al equipo actualizado.

1. La reserva confirmada la retira de disponibles y mantiene el estado en su enlace. La liberación exige permiso y confirmación.
2. Dos reservas simultáneas dejan un solo cambio. Liberar una oferta oculta no habilita su publicación.

**Previas** B04, B29 · **Decisiones** D05 · **Reglas** RN25 · **Historias** HU24 · **Requisitos** A10 · **Hallazgos** H07, H19

#### B31 · Cerrar y reofertar

**P0 · E05 · MVP · Historia · 25 h** (16 desarrollo, 5 calidad, 4 producto)

Como responsable quiero registrar venta o alquiler y conservar su historial si el inmueble vuelve al mercado.

1. La operación admite sólo su cierre compatible. El importe de venta es privado y opcional. La ausencia de monto sigue identificada.
2. Un nuevo alquiler tiene otra referencia y enlace. La venta, importe y fecha permanecen en el registro anterior.

**Previas** B03, B04, B30 · **Decisiones** D05 · **Reglas** RN25, RN26, RN27 · **Historias** HU25, HU26 · **Requisitos** A10, A13 · **Hallazgos** H01, H07, H18

#### B32 · Retirar la publicación

**P0 · E02 · MVP · Historia · 13 h** (8 desarrollo, 3 calidad, 2 producto)

Como editor autorizado quiero retirar una oferta para detener la difusión en los canales propios.

1. Retirar conserva el historial, bloquea enlaces de oferta y descargas nuevas y deja una respuesta neutra en la dirección anterior.
2. Si el guardado es incierto se informa pendiente, se bloquea el reenvío y se consulta el estado antes de repetir.

**Previas** B06, B27, B29 · **Decisiones** D05 · **Reglas** RN15, RN16 · **Historias** HU12 · **Requisitos** A06, A08 · **Hallazgos** H05, H30

### S10 · Catálogo desde el celular

Semanas 19 a 20. La ficha, el mapa y la lista concuerdan. Un QR antiguo respeta el retiro.

#### B33 · Abrir una ficha con marca propia

**P1 · E04 · MVP · Historia · 28 h** (18 desarrollo, 6 calidad, 4 producto)

Como comprador quiero abrir el enlace sin cuenta para consultar el inmueble correcto desde mi teléfono.

1. Muestra marca, estado, precio con unidad, medidas, financiación informada, fotos y zona permitida. Consultar incluye la referencia y el contacto de la agencia.
2. Un enlace reservado informa la reserva y uno retirado sólo la baja. Ninguno expone precio de cierre, coordenadas privadas ni otra oferta.

**Previas** B14, B29, B30, B31, B32 · **Decisiones** D05 · **Reglas** RN01, RN19, RN20, RN22 · **Historias** HU01, HU18, HU20 · **Requisitos** A08 · **Hallazgos** H06

#### B34 · Filtrar el catálogo

**P1 · E04 · MVP · Historia · 28 h** (18 desarrollo, 6 calidad, 4 producto)

Como comprador quiero buscar por tipo, operación, zona, superficie y presupuesto para encontrar opciones comparables.

1. «Más de 30 ha» excluye 30 y «hasta 30 ha» lo incluye. USD 100.000 incluye el campo de 50 ha a USD 2.000/ha.
2. Un máximo numérico excluye precios incomparables. Si la selección desaparece al filtrar, no se puede compartir desde la selección anterior.

**Previas** B05, B20, B29, B30, B31, B32 · **Decisiones** — · **Reglas** RN01, RN03, RN16, RN17, RN32 · **Historias** HU02, HU15, HU17, HU31 · **Requisitos** A07 · **Hallazgos** H02, H08, H16

#### B35 · Alternar entre mapa y lista

**P1 · E04 · MVP · Historia · 20 h** (14 desarrollo, 4 calidad, 2 producto)

Como visitante quiero ver el mismo conjunto en mapa y lista para continuar la búsqueda si falla el mapa.

1. Cambiar de vista conserva filtros y referencias. El mapa sólo sitúa resultados con geometría pública y explica cualquier omisión.
2. Si falla el proveedor cartográfico, la lista confirmada y la ficha siguen accesibles. Si los datos fallan se informa indisponibilidad.

**Previas** B22, B23, B34 · **Decisiones** — · **Reglas** RN01, RN03, RN10, RN12, RN17 · **Historias** HU02, HU15 · **Requisitos** A07 · **Hallazgos** H08, H36

#### B36 · Conservar QR e impresión existentes

**P1 · E04 · MVP · Historia · 11 h** (6 desarrollo, 3 calidad, 2 producto)

Como interesado quiero abrir una referencia impresa para comprobar si sigue disponible.

1. El QR de ficha existente abre su oferta. La impresión desde el navegador sólo usa información pública autorizada.
2. Tras un retiro, el QR antiguo informa la baja y se impide generar una nueva impresión comercial. No se genera un PDF nuevo.

**Previas** B33 · **Decisiones** D05 · **Reglas** RN21 · **Historias** HU19 · **Requisitos** A08 · **Hallazgos** —

### S11 · Respuesta por WhatsApp

Semanas 21 a 22. Demostrar el recorrido completo y detener un envío obsoleto desde otro teléfono.

#### B37 · Armar la respuesta

**P1 · E04 · MVP · Historia · 27 h** (18 desarrollo, 5 calidad, 4 producto)

Como vendedor quiero revisar texto, enlace y destinatario para contestar sin reunir la ficha otra vez.

1. La vista previa incluye referencia, operación, estado, precio con unidad, zona permitida y enlace estable. Permite editar el saludo o copiar.
2. Si el teléfono no se reconoce queda vacío. Cancelar conserva el control del usuario y nunca registra una entrega.

**Previas** B07, B33, B34 · **Decisiones** D05 · **Reglas** RN01, RN22, RN24 · **Historias** HU01, HU21, HU23 · **Requisitos** A09 · **Hallazgos** —

#### B38 · Comprobar vigencia al salir

**P0 · E04 · MVP · Historia · 25 h** (16 desarrollo, 6 calidad, 3 producto)

Como vendedor quiero una última verificación para evitar enviar una oferta que acaba de cambiar.

1. Desde otro teléfono se reserva, retira o cambia el precio. Antes de copiar o abrir WhatsApp se bloquea la versión vieja.
2. Sin conexión verificable se detiene la acción. Una nueva versión exige revisión. Abrir el canal no equivale a contactar.

**Previas** B30, B31, B32, B37 · **Decisiones** — · **Reglas** RN22, RN23, RN24 · **Historias** HU22, HU23 · **Requisitos** A09 · **Hallazgos** H05, H06

#### B39 · Demostrar el circuito comercial

**P1 · E04 · MVP · Validación · 22 h** (12 desarrollo, 5 calidad, 5 producto)

Como responsable de Romero quiero probar un campo, una casa y un lote para revisar el flujo de punta a punta.

1. En dos teléfonos de ensayo se recorre alta, aprobación, búsqueda, respuesta y reserva con tres casos anónimos y dos agencias.
2. Tras retirar, se reabre el enlace y se prueba la descarga anterior. Cualquier filtración o estado incorrecto bloquea la aceptación.

**Previas** B35, B36, B38 · **Decisiones** — · **Reglas** RN01, RN03, RN16 · **Historias** HU01, HU02 · **Requisitos** A07, A08, A09 · **Hallazgos** H47

#### B40 · Preparar la conciliación

**P1 · E09 · MVP · Asistida · 13 h** (8 desarrollo, 2 calidad, 3 producto)

Como operador de Coevo quiero acordar columnas y canales para saber qué datos trasladar.

1. Se releva una muestra anonimizada, su identificador de origen, responsables, portales usados y autorización de contacto.
2. Una columna dudosa queda mapeada como pendiente. Sin muestra válida se informa el bloqueo y no se supone una importación realizada.

**Previas** B13 · **Decisiones** D06 · **Reglas** RN02, RN43, RN45 · **Historias** HU42, HU44 · **Requisitos** A14 · **Hallazgos** H38

### S12 · Consultas y responsables

Semanas 23 a 24. Un pedido editable tiene origen, permiso y seguimiento. La baja corta los avisos.

#### B41 · Registrar una consulta

**P1 · E06 · MVP · Historia · 21 h** (14 desarrollo, 4 calidad, 3 producto)

Como operador quiero anotar persona, canal y autorización para conservar el origen de la consulta.

1. Con nombre y origen válidos se guarda la persona. El teléfono puede faltar y la consulta puede venir de la oficina.
2. Un posible duplicado se identifica para revisión. Sin permiso de contacto no se habilita un aviso.

**Previas** B17, B40 · **Decisiones** D06 · **Reglas** RN02, RN28 · **Historias** HU27 · **Requisitos** A11 · **Hallazgos** —

#### B42 · Crear y corregir una búsqueda

**P1 · E06 · MVP · Historia · 28 h** (18 desarrollo, 6 calidad, 4 producto)

Como asesor quiero registrar pedidos independientes para reflejar lo que cada persona busca.

1. Se edita tipo, zona, operación, superficie y presupuesto con moneda y base. Un alquiler de departamento sigue siendo alquiler al reabrir.
2. Un mínimo superior al máximo se rechaza. Cambiar un pedido no altera otro ni mezcla presupuestos por hectárea con totales.

**Previas** B20, B41 · **Decisiones** D06 · **Reglas** RN28, RN29, RN30, RN32 · **Historias** HU27, HU28, HU31 · **Requisitos** A11 · **Hallazgos** H04, H09, H10

#### B43 · Asignar el próximo paso

**P1 · E06 · MVP · Historia · 16 h** (10 desarrollo, 3 calidad, 3 producto)

Como coordinador quiero que cada pedido tenga responsable y próxima acción para no perder consultas.

1. El pedido activo muestra responsable de la agencia, acción y fecha. Reasignarlo deja constancia del cambio.
2. Si falta un dato de seguimiento figura como pendiente de completar. Un operador de otra agencia no es elegible.

**Previas** B42 · **Decisiones** — · **Reglas** RN02, RN28, RN33 · **Historias** HU27 · **Requisitos** A11 · **Hallazgos** —

#### B44 · Respetar la baja de contacto

**P0 · E06 · MVP · Historia · 21 h** (12 desarrollo, 5 calidad, 4 producto)

Como interesado quiero dejar de recibir avisos para que se respete mi decisión.

1. Al registrar la baja se excluyen todos sus pedidos activos y se cancelan avisos aún pendientes, incluidos los abiertos antes.
2. Un reingreso requiere autorización documentada. Se aplica la política acordada para conservar o eliminar el historial.

**Previas** B41, B42 · **Decisiones** D06 · **Reglas** RN30, RN33 · **Historias** HU29 · **Requisitos** A11 · **Hallazgos** —

### S13 · Coincidencias y novedades

Semanas 25 a 26. RN31 y RN33 pasan los casos sintéticos y se comparan sin efectos.

#### B79 · Clasificar coincidencias con RN31

**P1 · E06 · MVP · Historia · 28 h** (18 desarrollo, 6 calidad, 4 producto)

Como asesor quiero distinguir una coincidencia válida de un precio incomparable y entender el motivo.

1. Probar límites exactos, m² y ha, total y precio por ha. Con filtros equivalentes, las coincidencias aptas coinciden con el catálogo.
2. Un tope excedido excluye. Con moneda incomparable se informa revisión. Una oferta oculta o contacto dado de baja se filtra antes de ZEN.

**Previas** B34, B42, B44, B76 · **Decisiones** D04, D06 · **Reglas** RN17, RN31, RN32 · **Historias** HU30, HU31 · **Requisitos** A07, A12 · **Hallazgos** —

#### B80 · Clasificar novedades con RN33

**P1 · E06 · MVP · Historia · 23 h** (14 desarrollo, 5 calidad, 4 producto)

Como asesor quiero revisar una rebaja o reingreso sin repetir avisos por cambios de texto.

1. Con decisiones aprobadas se separan primera opción, rebaja, reingreso y edición. La edición nunca genera un pendiente. No hay envío automático.
2. Con dos trabajos y la misma clave comercial se conserva un único pendiente. La baja del contacto prevalece aun tras un reintento.

**Previas** B43, B44, B79 · **Decisiones** D06 · **Reglas** RN30, RN31, RN33 · **Historias** HU30, HU32 · **Requisitos** A12 · **Hallazgos** —

#### B81 · Revalidar trabajos y cambios de versión

**P0 · ET · MVP · Habilitador · 18 h** (12 desarrollo, 4 calidad, 2 producto)

Como responsable técnico quiero evitar decisiones obsoletas cuando cambia una política o se recupera la cola.

1. Congelar una tarea, cambiar la versión o reservar la oferta y reanudar. La API o el trabajador relee, reevalúa o anula antes del efecto.
2. Con ZEN indisponible los trabajos afectados esperan con límite y alerta. Descartar, ocultar, dar de baja y reservar siguen disponibles.

**Previas** B78, B80 · **Decisiones** — · **Reglas** RN23, RN31, RN33, RN48 · **Historias** — · **Requisitos** A12 · **Hallazgos** —

#### B82 · Comparar resultados en modo sombra

**P0 · ET · MVP · Habilitador · 15 h** (10 desarrollo, 3 calidad, 2 producto)

Como responsable de producto quiero revisar diferencias entre resultados esperados y calculados antes de habilitar una política.

1. Ejecutar una muestra sintética por agencia, modelo y versión en el adaptador. Registrar discrepancias, duración y errores sin crear efectos reales.
2. Clasificar y resolver cada discrepancia bloqueante y entregar evidencia para D12. Las pruebas integradas se repiten en B55 y B57.

**Previas** B81 · **Decisiones** — · **Reglas** RN08, RN31, RN33, RN47 · **Historias** — · **Requisitos** A06, A12 · **Hallazgos** —

### S14 · Coincidencias y avisos

Semanas 27 a 28. Explicar cada coincidencia y evitar avisos repetidos incluso tras una interrupción.

#### B45 · Explicar las coincidencias

**P1 · E06 · MVP · Historia · 30 h** (20 desarrollo, 6 calidad, 4 producto)

Como asesor quiero saber qué coincide con el pedido para justificar mi recomendación.

1. Sólo se sugieren ofertas publicadas y disponibles compatibles con zona, tipo, operación, superficie y ambas cotas económicas si existen.
2. Un precio incierto se separa para revisión. El mismo pedido obtiene idéntico conjunto elegible en catálogo y CRM con filtros equivalentes. Aplicar RN31 sobre hechos calculados por la API.

**Previas** B34, B42, B44, B79 · **Decisiones** — · **Reglas** RN31, RN32, RN33 · **Historias** HU30, HU31 · **Requisitos** A07, A12 · **Hallazgos** H02, H10, H15

#### B46 · Confirmar un aviso manualmente

**P1 · E06 · MVP · Historia · 24 h** (16 desarrollo, 5 calidad, 3 producto)

Como vendedor quiero marcar un aviso realizado para no repetirlo entre colegas.

1. Una acción explícita registra pedido, oferta, versión, autor y fecha. Abrir WhatsApp o copiar no genera la marca.
2. Dos confirmaciones sobre el mismo pedido y versión dejan una sola marca. La opción sale de la lista pendiente. Al marcar, revalidar RN31 y RN33. El descarte funciona sin ZEN.

**Previas** B38, B43, B45, B81 · **Decisiones** — · **Reglas** RN24, RN31, RN33 · **Historias** HU30, HU32 · **Requisitos** A12 · **Hallazgos** H11

#### B47 · Revisar una rebaja o reingreso

**P1 · E06 · MVP · Historia · 19 h** (12 desarrollo, 4 calidad, 3 producto)

Como asesor quiero ver qué cambió desde el aviso anterior para decidir si vuelvo a llamar.

1. Una rebaja válida muestra valor anterior y actual y pide revisión. Un cambio meramente editorial no genera aviso comercial.
2. Una reserva, retiro o baja del contacto anula el pendiente. Un reingreso se revisa según la política acordada sin envío automático. Aplicar RN33 sin modificar la clave de unicidad.

**Previas** B44, B46, B80 · **Decisiones** D06 · **Reglas** RN31, RN33 · **Historias** HU30, HU32 · **Requisitos** A12 · **Hallazgos** H11

#### B48 · Reintentar sin duplicaciones

**P0 · ET · MVP · Técnica · 16 h** (10 desarrollo, 4 calidad, 2 producto)

Como operador técnico quiero recuperar tareas interrumpidas sin duplicar efectos comerciales.

1. Al interrumpir y reanudar el procesamiento de una marca sólo queda un efecto por clave. Se registra cada intento.
2. Agotados los reintentos, la tarea queda visible para conciliación y no se informa éxito. No se envían mensajes automáticos.

**Previas** B46 · **Decisiones** — · **Reglas** RN47, RN48 · **Historias** — · **Requisitos** A12 · **Hallazgos** —

### S15 · Jornada y portales

Semanas 29 a 30. El equipo identifica pendientes, cierres incompletos y bajas por comprobar.

#### B49 · Consultar cambios y pendientes

**P1 · E08 · MVP · Historia · 25 h** (16 desarrollo, 5 calidad, 4 producto)

Como coordinador quiero ver la actividad de mi agencia para ordenar el trabajo del día.

1. El panel lista pedidos sin próximo paso, avisos pendientes y cambios recientes con autor, fecha y enlace al registro.
2. Se distingue una modificación de una consulta. Los clics y borradores de mensajes no cuentan como contactos realizados.

**Previas** B31, B43, B46 · **Decisiones** — · **Reglas** RN42 · **Historias** HU41 · **Requisitos** A13 · **Hallazgos** H20

#### B50 · Revisar cierres del período

**P1 · E08 · MVP · Historia · 24 h** (16 desarrollo, 5 calidad, 3 producto)

Como responsable quiero distinguir operaciones históricas y ventas incompletas para corregir la información.

1. Al elegir un período se cuentan cierres por fecha del hecho. Una nueva oferta no cambia las ventas del período anterior.
2. Una venta sin importe se identifica y permite abrir el registro con permiso. No suma un valor cero ni revela importes a otro rol.

**Previas** B31, B49 · **Decisiones** — · **Reglas** RN26, RN40 · **Historias** HU39 · **Requisitos** A13 · **Hallazgos** H18

#### B51 · Registrar presencia por portal

**P1 · E09 · MVP · Asistida · 19 h** (12 desarrollo, 4 calidad, 3 producto)

Como operador de Coevo quiero asociar cada aviso con su URL y responsable para verificar su vigencia.

1. La lista operativa distingue agencia, oferta, canal, enlace, versión revisada, responsable y próxima acción.
2. Se clasifican avisos sin enlace o sin respuesta como pendientes. Un cambio interno no se presenta como una actualización externa.

**Previas** B32, B40 · **Decisiones** D07 · **Reglas** RN43 · **Historias** HU42 · **Requisitos** A14 · **Hallazgos** —

#### B52 · Comprobar cada baja externa

**P1 · E09 · MVP · Asistida · 17 h** (10 desarrollo, 4 calidad, 3 producto)

Como agencia quiero saber qué avisos siguen publicados para reclamar o completar la baja.

1. Al retirar una oferta en dos canales se abren dos verificaciones. Resolver una con fecha y evidencia deja la otra pendiente.
2. Una URL inaccesible o ambigua no prueba la baja. La tarea conserva responsable y se vuelve a revisar.

**Previas** B47, B51 · **Decisiones** D07 · **Reglas** RN43 · **Historias** HU42 · **Requisitos** A14 · **Hallazgos** H05

### S16 · Conciliación y recuperación

Semanas 31 a 32. Repetir una carga sin duplicar y recuperar base y archivos en aislamiento.

#### B53 · Ensayar la carga de la planilla

**P1 · E09 · MVP · Asistida · 25 h** (16 desarrollo, 5 calidad, 4 producto)

Como operador quiero conciliar búsquedas de origen para conservar sólo datos autorizados.

1. Con una muestra anonimizada se separan altas, coincidencias y rechazos. La suma coincide con filas recibidas y se conserva la clave de origen.
2. Repetir el lote no duplica personas ni pedidos. No se habilita contacto ante permisos ausentes y existe reversión ensayada.

**Previas** B40, B42, B44 · **Decisiones** D06 · **Reglas** RN45 · **Historias** HU44 · **Requisitos** A14 · **Hallazgos** —

#### B54 · Restaurar base y archivos

**P0 · ET · MVP · Técnica · 29 h** (20 desarrollo, 6 calidad, 3 producto)

Como operador técnico quiero recuperar una copia en aislamiento para medir la pérdida real antes del piloto.

1. Se restauran base, versiones de objetos y permisos. Se cotejan conteos, importes, referencias y archivos privados por agencia.
2. Se anotan punto recuperado, duración y faltantes. Una diferencia sin explicar o una meta incumplida impide usar datos reales.

**Previas** B12, B27, B31, B48 · **Decisiones** D08 · **Reglas** RN48, RN49 · **Historias** — · **Requisitos** A01, A05, A10 · **Hallazgos** —

#### B55 · Simular fallos parciales

**P0 · ET · MVP · Técnica · 29 h** (18 desarrollo, 7 calidad, 4 producto)

Como operador quiero distinguir un fallo de un guardado incierto para no repetir una venta.

1. En pruebas se interrumpe mapa, autenticación, API y respuesta de escritura. La lista sólo sigue si dispone de datos comprobables.
2. Los registros correlacionan la petición sin datos privados. Se avisa al responsable y se concilia antes de reintentar un resultado incierto. Una falla de ZEN sólo detiene las decisiones que lo necesitan.

**Previas** B11, B15, B35, B38, B48, B82 · **Decisiones** D08 · **Reglas** RN46, RN47, RN48 · **Historias** — · **Requisitos** A01, A07, A09 · **Hallazgos** —

### S17 · Ensayo integral

Semanas 33 a 34. Repetir los ocho críticos y A01 a A14 con dos agencias. El video es opcional.

#### B56 · Ensayar la transición del inventario

**P1 · E02 · MVP · Asistida · 25 h** (16 desarrollo, 5 calidad, 4 producto)

Como responsable quiero cotejar un ensayo completo para decidir qué referencias migrar.

1. En un entorno aislado se concilian las once decisiones iniciales, estados, imágenes, ofertas y búsquedas anonimizadas con la planilla.
2. Lo dudoso permanece oculto. El ensayo de vuelta recupera la fuente anterior sin duplicar pedidos ni reactivar retiradas.

**Previas** B01, B29, B39, B53, B54 · **Decisiones** — · **Reglas** RN01, RN03, RN15, RN45 · **Historias** HU02, HU14, HU44 · **Requisitos** A02, A14 · **Hallazgos** H33, H34, H35

#### B57 · Repetir los controles del MVP

**P0 · ET · MVP · Validación · 29 h** (18 desarrollo, 7 calidad, 4 producto)

Como responsable de calidad quiero verificar los nueve módulos juntos para impedir regresiones al integrar cambios.

1. Se ejecutan los ocho críticos y A01 a A14 con dos agencias, dos teléfonos, reservas simultáneas y baja de permisos. Cada caso tiene evidencia.
2. Se comprueban enlaces antiguos, cachés, QR, descargas, avisos y lista por canal. Se registran y bloquean fallos de importe, vigencia, privacidad o aislamiento. Repetir las pruebas R2 con ambas agencias y la versión candidata.

**Previas** B17, B39, B47, B50, B52, B53, B54, B55, B82 · **Decisiones** — · **Reglas** RN47, RN48, RN49 · **Historias** — · **Requisitos** A01, A02, A03, A04, A05, A06, A07, A08, A09, A10, A11, A12, A13, A14 · **Hallazgos** H47

#### B58 · Ensayar un video vertical

**P2 · E07 · Video · Historia · 27 h** (18 desarrollo, 5 calidad, 4 producto)

Como editor quiero previsualizar una plantilla para decidir si ahorra tiempo sin alterar la ficha.

1. Con fotos permitidas y versión vigente se revisa precio, unidad, referencia y derechos. Guardar, descargar y publicar se distinguen. Un fallo de guardado queda visible.
2. Una rebaja, retiro o cambio de fotos bloquea la exportación anterior. El punto no se mueve. Si falla la prueba se desactiva la plantilla.

**Previas** B08, B27, B33, B38 · **Decisiones** D09 · **Reglas** RN34, RN35, RN36, RN38, RN39 · **Historias** HU33, HU34, HU35, HU37, HU38 · **Requisitos** A15 · **Hallazgos** H21, H22, H23, H24, H25, H31

### S18 · Versión candidata

Semanas 35 a 36. Cerrar bloqueantes, probar la vuelta al circuito manual y decidir si iniciar el piloto.

#### B59 · Aceptar la versión candidata

**P0 · ET · MVP · Validación · 31 h** (20 desarrollo, 7 calidad, 4 producto)

Como responsable de calidad quiero cerrar incidencias y repetir el ensayo para decidir si se habilita el piloto.

1. Cada defecto bloqueante tiene prueba de corrección o aislamiento validado. Se cotejan versiones y se ejecuta la batería completa tras el último cambio.
2. Si quedan fallos críticos, la versión no se habilita aunque finalice el sprint. Se identifica quién puede detenerla y cómo revertirla. Comprobar D12 y que cada réplica use el mismo lote. Ensayar la vuelta atrás.

**Previas** B56, B57, B82 · **Decisiones** D08, D12 · **Reglas** RN47, RN48, RN49 · **Historias** — · **Requisitos** — · **Hallazgos** H47

#### B60 · Preparar la operación diaria

**P1 · E09 · MVP · Asistida · 22 h** (14 desarrollo, 4 calidad, 4 producto)

Como operador de Coevo quiero una guía de alta, atención y baja para estimar el costo de asistir a Romero.

1. Un operador sigue la guía en ensayo, concilia la planilla y asigna responsables por portal. Se registran minutos por tarea y por equipo.
2. Quedan contactos de escalamiento, horario acordado y método de vuelta al circuito manual. Los canales sin responsable quedan bloqueados.

**Previas** B50, B52, B56 · **Decisiones** D07 · **Reglas** RN03, RN06, RN43, RN45 · **Historias** HU05, HU42, HU44 · **Requisitos** A14 · **Hallazgos** H40

#### B61 · Autorizar el ensayo con Romero

**P1 · ET · MVP · Validación · 19 h** (10 desarrollo, 4 calidad, 5 producto)

Como responsable de producto quiero acordar las pruebas para comparar el nuevo flujo con el actual.

1. Romero revisa doce casos anónimos, cuatro por tipo, criterios de exactitud, orden alternado y método de cronometraje. Se ensaya sin mensajes reales.
2. Se documenta decisión de iniciar o aplazar, permisos de datos y soporte. Sin aprobación se sigue en entorno sintético.

**Previas** B39, B56, B59, B60 · **Decisiones** D08 · **Reglas** RN01, RN02, RN03 · **Historias** HU01, HU02 · **Requisitos** A02, A09, A14 · **Hallazgos** —

#### B62 · Verificar el ensayo opcional

**P2 · E07 · Video · Validación · 10 h** (6 desarrollo, 2 calidad, 2 producto)

Como responsable quiero decidir si incluir una plantilla en el piloto para medir su utilidad.

1. Se prueba la pieza con datos ficticios, sin imágenes y con precio cambiado. Se verifica que exportar no publique ni cambie el mapa.
2. Sin autorización o ante un defecto se mantiene desactivada y se repite la prueba del flujo principal. El piloto puede continuar sin video.

**Previas** B58, B59 · **Decisiones** D09 · **Reglas** RN34, RN35, RN36 · **Historias** HU33, HU35 · **Requisitos** A15 · **Hallazgos** —

### S19 · Piloto con Romero

Semanas 37 a 38. Comparar doce casos en diez días hábiles y decidir si se justifica ampliar el servicio.

#### B63 · Comparar doce respuestas

**P1 · E04 · Piloto · Validación · 25 h** (12 desarrollo, 7 calidad, 6 producto)

Como responsable de Romero quiero comparar resultados equivalentes para comprobar el ahorro de tiempo.

1. Durante diez días hábiles se miden desde lectura hasta respuesta correcta, repeticiones, fallos y minutos de asistencia en ambos métodos.
2. Se informa la mediana de casos resueltos por ambos, sus exclusiones y los errores. Si faltan casos se amplía la muestra sin declarar éxito.

**Previas** B61 · **Decisiones** D10 · **Reglas** RN01, RN02, RN03, RN47 · **Historias** HU01, HU02 · **Requisitos** A07, A08, A09 · **Hallazgos** —

#### B64 · Decidir la continuidad

**P1 · E09 · Piloto · Validación · 18 h** (8 desarrollo, 4 calidad, 6 producto)

Como responsable de producto quiero conocer el costo y la disposición a pagar para decidir si conviene ampliar el servicio.

1. Se cotejan tiempos de ambos equipos, pendientes, demoras por canal y decisión de pago sobre alta, abono y soporte por separado.
2. Se registra avanzar, ajustar o detener, con evidencia y responsable. Una opinión favorable sola no habilita producción.

**Previas** B63, B60 · **Decisiones** D10 · **Reglas** RN03, RN43, RN45 · **Historias** HU42, HU44 · **Requisitos** A11, A12, A13, A14 · **Hallazgos** H40

#### B65 · Medir la pieza de prueba

**P2 · E07 · Video · Validación · 8 h** (4 desarrollo, 2 calidad, 2 producto)

Como editor quiero comparar el trabajo manual y la plantilla para decidir si seguir invirtiendo.

1. Se registran minutos y correcciones por pieza aprobada, manteniendo idénticos material y versión comercial.
2. La prueba se detiene ante exposición o precio incorrecto. Sin evidencia suficiente se mantiene fuera de la versión principal.

**Previas** B61, B62 · **Decisiones** D09 · **Reglas** RN34, RN35, RN36 · **Historias** HU33, HU35 · **Requisitos** A15 · **Hallazgos** —

### S20 · Carga y distribución

Semanas 39 a 40. Aceptar objetivos y presupuesto antes de probar la pérdida de una máquina.

#### B66 · Dimensionar la demanda

**P1 · ET · Producción · Validación · 24 h** (14 desarrollo, 5 calidad, 5 producto)

Como responsable del servicio quiero acordar carga y objetivos para dimensionar la operación fuera del piloto.

1. Se documenta demanda prevista, presupuesto, guardia, jurisdicción de datos y límites de interrupción. Se registra la validación adicional con otras dos agencias o la decisión de aplazar.
2. Un ensayo repetible de búsquedas y escrituras registra latencias, errores y saturación. Se exige aprobación antes de contratar.

**Previas** B64 · **Decisiones** D11 · **Reglas** RN48, RN50 · **Historias** — · **Requisitos** — · **Hallazgos** —

#### B67 · Distribuir los servicios

**P0 · ET · Producción · Técnica · 50 h** (38 desarrollo, 10 calidad, 2 producto)

Como responsable técnico quiero réplicas en máquinas distintas para sostener el servicio al perder una.

1. La entrada y las réplicas de web y API conservan capacidad tras perder un host. Las pruebas de salud apartan las instancias no aptas.
2. Se mide la vuelta a servicio normal con carga acordada. La referencia propuesta es menos de 60 segundos sin rutas a datos de prueba.

**Previas** B66 · **Decisiones** D11 · **Reglas** RN46, RN50 · **Historias** — · **Requisitos** — · **Hallazgos** —

### S21 · Continuidad de datos

Semanas 41 a 42. Ensayar conmutación y recuperación de objetos y datos en dominios distintos.

#### B68 · Conmutar PostgreSQL y PostGIS

**P0 · ET · Producción · Técnica · 44 h** (32 desarrollo, 9 calidad, 3 producto)

Como operador quiero un único escritor tras una falla para proteger cierres y reservas confirmados.

1. Se aísla el primario anterior y se comprueba un único escritor, extensión espacial y recuento de operaciones confirmadas.
2. En la pérdida de un nodo se ensaya conmutación en hasta cinco minutos con cero confirmadas perdidas. Sin garantías se suspenden escrituras.

**Previas** B67, B54 · **Decisiones** D11 · **Reglas** RN48, RN50 · **Historias** — · **Requisitos** — · **Hallazgos** —

#### B69 · Recuperar datos y objetos

**P0 · ET · Producción · Técnica · 30 h** (20 desarrollo, 6 calidad, 4 producto)

Como operador quiero restaurar fuera del dominio afectado para recuperarme de corrupción o pérdida del clúster.

1. Se ensaya recuperar la base hasta un punto con pérdida máxima propuesta de 15 minutos y reponer el servicio en hasta cuatro horas.
2. Se cotejan fotos y permisos bajo la meta propia acordada para objetos. Una inconsistencia impide reabrir las descargas.

**Previas** B67, B54 · **Decisiones** D11 · **Reglas** RN48, RN49, RN50 · **Historias** — · **Requisitos** — · **Hallazgos** —

### S22 · Fallas y reversión

Semanas 43 a 44. Medir incidentes bajo carga y probar la vuelta a la ruta anterior.

#### B70 · Probar fallos bajo carga

**P0 · ET · Producción · Técnica · 39 h** (28 desarrollo, 8 calidad, 3 producto)

Como operador quiero comprobar el comportamiento degradado antes de cambiar el tráfico real.

1. Con carga aceptada se retira un componente por vez y se comprueban conmutación, alertas, tiempos y conciliación de comandos inciertos.
2. Se registran interrupciones y escrituras detenidas. Cualquier duplicación, acceso cruzado o pérdida de confirmadas bloquea el cambio.

**Previas** B68, B69, B55 · **Decisiones** — · **Reglas** RN47, RN48, RN50 · **Historias** — · **Requisitos** — · **Hallazgos** —

#### B71 · Ensayar migración y vuelta

**P0 · ET · Producción · Técnica · 35 h** (24 desarrollo, 7 calidad, 4 producto)

Como responsable técnico quiero revertir el cambio de tráfico sin perder datos para limitar el impacto de errores.

1. Se ensaya con copia controlada, se detienen escrituras conflictivas, se comparan referencias y se revierte la ruta de entrada.
2. Se reconcilian cambios recibidos durante la transición y se documentan punto de corte y autoridad de reversión.

**Previas** B68, B69, B56 · **Decisiones** — · **Reglas** RN46, RN48, RN50 · **Historias** — · **Requisitos** — · **Hallazgos** —

### S23 · Salida por grupos

Semanas 45 a 46. Obtener autorización y habilitar sólo al grupo acordado.

#### B72 · Aceptar la salida restringida

**P0 · ET · Producción · Validación · 39 h** (26 desarrollo, 9 calidad, 4 producto)

Como responsable de la entrega quiero evidencias de recuperación y negocio para autorizar el primer grupo.

1. Se reejecutan los controles de B57 con el entorno distribuido. Hay evidencia de tiempos, presupuesto, guardia y plan de vuelta.
2. La decisión humana queda fechada. Un umbral incumplido o una revisión pendiente mantiene el tráfico anterior.

**Previas** B70, B71 · **Decisiones** D11 · **Reglas** RN47, RN50 · **Historias** — · **Requisitos** — · **Hallazgos** —

#### B73 · Habilitar por grupos

**P0 · ET · Producción · Técnica · 35 h** (26 desarrollo, 6 calidad, 3 producto)

Como operador quiero activar primero un grupo autorizado para contener el impacto de un incidente.

1. Se habilita sólo el grupo aprobado y se reconcilian operaciones, latencia, descargas y consultas con la fuente de referencia.
2. Ante un criterio de parada se interrumpe el despliegue y se ejecuta la vuelta ensayada antes de sumar agencias.

**Previas** B72 · **Decisiones** D11 · **Reglas** RN46, RN48, RN50 · **Historias** — · **Requisitos** — · **Hallazgos** —

### S24 · Observación operativa

Semanas 47 a 48. Tras dos semanas observadas, decidir si expandir o volver atrás.

#### B74 · Observar y decidir la expansión

**P0 · ET · Producción · Validación · 26 h** (12 desarrollo, 7 calidad, 7 producto)

Como titular del servicio quiero revisar dos semanas de operación para decidir si incorporo más agencias.

1. Se revisan diez días hábiles de incidentes, tiempos de recuperación, costos y pendientes sin extrapolar a una caída regional.
2. Se firma ampliar, mantener limitado o revertir. Una falla crítica reabre su control y pospone la expansión.

**Previas** B73 · **Decisiones** D11 · **Reglas** RN47, RN48, RN50 · **Historias** — · **Requisitos** — · **Hallazgos** —

## Reglas y controles

| ID | Titular | Alcance | Regla | Tratamiento | Trabajo |
| --- | --- | --- | --- | --- | --- |
| RN01 | E04 | MVP | Preparar una respuesta desde la ficha vigente. La agencia revisa antes de enviar. | Backend / equipo | B18, B25, B33, B34, B35, B37, B39, B56, B61, B63 |
| RN02 | E06 | MVP | Registrar el origen real, incluso fuera de la web. Una consulta no prueba que el mensaje se haya entregado. | Backend / equipo | B40, B41, B43, B61, B63 |
| RN03 | E09 | MVP | Acordar alcance, soporte y responsable por escrito. Medir el tiempo de la agencia y de Coevo por separado. | Backend / equipo | B01, B13, B18, B25, B34, B35, B39, B56, B60, B61, B63, B64 |
| RN04 | E01 | MVP | Identificador y dirección de agencia únicos. Una membresía vincula a una persona con una agencia concreta. | Backend / equipo | B13, B14, B15, B16 |
| RN05 | E01 | MVP | La API verifica pertenencia activa y permiso para cada recurso y acción. El soporte sólo actúa donde fue asignado. | Backend / equipo | B13, B15, B16, B17, B76 |
| RN06 | E01 | MVP | Invitar no concede permisos. La persona necesita sesión verificable y membresía activa. La muestra queda fuera del entorno público. | Backend / equipo | B02, B13, B14, B15, B60 |
| RN07 | E02 | MVP | Tipo y operación son explícitos. El texto pegado propone valores sin confirmarlos. No asumir casa o venta ante la duda. | Backend / equipo | B19, B20, B28 |
| RN08 | E02 | MVP | Permitir borradores incompletos. Publicar requiere referencia, tipo, operación, zona permitida, estado, precio o consulta explícita y permisos. Acordar fotos y medidas obligatorias por tipo. | Compartida | B18, B19, B20, B28, B29, B77, B78, B82 |
| RN09 | E02 | MVP | Conservar tipos de origen y venta o alquiler. Para el piloto probar campo, casa y lote. Título y zona de 1 a 80 caracteres al aprobar. | Backend / equipo | B18, B25 |
| RN10 | E03 | MVP | Distinguir punto privado y precisión pública. Los radios orientativos nunca certifican acceso o superficie. | Backend / equipo | B22, B35 |
| RN11 | E03 | MVP | Registrar fuente y revisión del contorno. Si falla la búsqueda, permitir ubicación manual. El dibujo privado queda fuera de la vista pública. | Backend / equipo | B22, B24 |
| RN12 | E03 | MVP | Habilitar indicaciones únicamente si el acceso fue confirmado y autorizado como exacto. Ningún centroide equivale al acceso. | Backend / equipo | B23, B35 |
| RN13 | E02 | MVP | La referencia es única por agencia y oferta. Conflictos de versión exigen revisión y recarga. Evitar referencias reservadas o reutilizadas. | Backend / equipo | B18, B21, B29 |
| RN14 | E07 | MVP | Admitir hasta 30 fotos y 12 datos destacados como límites iniciales. Sólo difundir archivos autorizados de esa oferta. Desvincular corta nuevas descargas. | Backend / equipo | B26, B27 |
| RN15 | E02 | MVP | Aprobar la versión concreta con usuario y fecha. La edición posterior queda en borrador. Ocultar o retirar prevalece sobre el estado comercial. | Backend / equipo | B01, B06, B28, B29, B32, B56, B77 |
| RN16 | E05 | MVP | Ofrecer sólo versiones aprobadas, publicadas y disponibles. Sin estado fiable, frenar toda nueva oferta. Reservas y cierres sólo informan su estado. | Backend / equipo | B01, B02, B06, B32, B34, B39 |
| RN17 | E04 | MVP | Usar límites literales. «Más de» excluye igualdad, «desde» y «hasta» la incluyen. Comparar la misma clase de superficie en m² o ha. | Backend / equipo | B34, B35, B79 |
| RN18 | E04 | Diferida | Diferir propiedades similares. Si existe un acceso residual, desactivarlo o exigir la misma elegibilidad comercial. | Backend / equipo | — |
| RN19 | E02 | MVP | «A consultar» requiere elección explícita. Omitir financiación no informada. Sin fotos, permitir una alternativa textual según la política de publicación. | Backend / equipo | B05, B20, B26, B33, B77 |
| RN20 | E04 | MVP | Consultar una oferta disponible incluye su referencia. Una consulta es actividad y no reemplaza disponibilidad. | Backend / equipo | B33 |
| RN21 | E04 | MVP | El QR de una ficha mantiene la identidad de la oferta. La impresión nueva sólo contiene datos públicos y respeta la baja. Una copia anterior queda fuera de control. | Backend / equipo | B36 |
| RN22 | E04 | MVP | Armar el mensaje con operación, estado, precio y base, zona autorizada, referencia y enlace. Revisar antes de salir al canal. | Backend / equipo | B06, B07, B33, B37, B38 |
| RN23 | E04 | MVP | Usar la misma verificación de elegibilidad en panel, catálogo, interesados, enlaces y preparación de mensajes. Reconsultar justo antes de compartir. | Backend / equipo | B06, B07, B38, B81 |
| RN24 | E04 | MVP | Revisar destinatario y dejarlo vacío si es dudoso. Abrir el canal, enviar, marcar aviso y recibir respuesta son hechos diferentes. | Backend / equipo | B37, B38, B46 |
| RN25 | E05 | MVP | Reservar bloquea la oferta. Liberar requiere confirmación. Sólo se admite vender una venta o alquilar un alquiler mediante cambio único y versionado. | Backend / equipo | B04, B30, B31 |
| RN26 | E05 | MVP | Registrar por separado el cierre histórico, fecha y monto privado. En ventas el monto opcional debe ser positivo e inferior a USD 1.000 millones. Otro negocio crea otra oferta. | Backend / equipo | B03, B04, B31, B50 |
| RN27 | E05 | MVP | Interpretar importes argentinos con precisión decimal. Mostrar el valor antes de guardar. Ante ambigüedad rechazar y cotejar antecedentes de forma individual. | Backend / equipo | B03, B31 |
| RN28 | E06 | MVP | Nombre obligatorio hasta 80 caracteres, teléfono opcional hasta 30. Límites positivos y coherentes cuando existan. Asignar origen, responsable y siguiente acción. | Backend / equipo | B41, B42, B43 |
| RN29 | E06 | MVP | Guardar tipo, operación y zona de cada pedido explícitamente. Permitir corregirlos sin cambiar búsquedas ajenas. | Backend / equipo | B42 |
| RN30 | E06 | MVP | Una hectárea equivale a 10.000 m². Respetar decimales. La baja del contacto cancela los avisos. Definir retención antes de usar datos reales. | Backend / equipo | B42, B44, B80 |
| RN31 | E06 | MVP | Cruzar sólo ofertas elegibles con pedido activo y contacto permitido. Comprobar tipo, operación, zona y superficie homóloga antes del precio. | Compartida | B45, B46, B47, B79, B80, B81, B82 |
| RN32 | E06 | MVP | Comparar importes en la misma moneda y base. Total rural igual a hectáreas por precio unitario. Aplicar ambos topes si existen. Separar lo incomparable sin conversión implícita. | Backend / equipo | B05, B20, B34, B42, B45, B79 |
| RN33 | E06 | MVP | Distinguir pedido, oferta y versión comercial. Una sola marca explícita por combinación. Revisar rebajas y reingresos sin avisar automáticamente. | Compartida | B43, B44, B45, B46, B47, B80, B81, B82 |
| RN34 | E07 | MVP | Sólo usar fotos autorizadas y hechos confirmados. Un cambio de precio, estado o material invalida una pieza comercial anterior. | Backend / equipo | B26, B58, B62, B65 |
| RN35 | E07 | Video opcional | Limitar la prueba a una plantilla vertical vinculada a su versión. No exportar con permisos pendientes ni publicar automáticamente. | Backend / equipo | B58, B62, B65 |
| RN36 | E07 | Video opcional | Confirmar por separado guardado y exportación. Un conflicto o fallo conserva el aviso y exige nueva revisión. | Backend / equipo | B58, B62, B65 |
| RN37 | E03 | Sólo lote individual | Diferir disponibilidad agregada por loteo. Cada lote ofrecido tiene su propia referencia y estado. Una imagen ilustrativa no determina inventario. | Backend / equipo | B02 |
| RN38 | E03 | MVP | Guardar un contorno o generar una pieza nunca cambia el destino de llegada. Cambiarlo requiere acción expresa y confirmación. | Backend / equipo | B08, B23, B27, B58 |
| RN39 | E03 | MVP | La parcela sugerida es tentativa. Confirmar fracción, superficie y autorización de imagen antes de publicarlas. No deducir área comercial a partir del dibujo. | Backend / equipo | B08, B24, B25, B58 |
| RN40 | E08 | MVP | Contar cierres por fecha histórica y tipo. Una venta sin monto se identifica como incompleta. Una oferta posterior no borra la venta. | Backend / equipo | B50 |
| RN41 | E08 | Diferida | Diferir comparaciones generales de demanda hasta acordar períodos, estados y población comparable. | Backend / equipo | — |
| RN42 | E08 | MVP | Ordenar actividad por fecha, identificar actor y registro. Diferenciar estado actual, evento histórico y tarea pendiente. | Backend / equipo | B49 |
| RN43 | E09 | MVP | Controlar actualización y baja por canal mediante enlace, responsable, fecha y evidencia. La baja interna no acredita la externa. | Backend / equipo | B40, B51, B52, B60, B64 |
| RN44 | E06 | Diferida | Diferir el formulario público de interesados hasta acordar autorización, atención y baja. No mostrar una simulación como captura real. | Backend / equipo | — |
| RN45 | E09 | MVP | Conciliar la planilla por clave de origen, permisos y recuento. El reintento no duplica. Sin autorización no se habilita contacto. | Backend / equipo | B40, B53, B56, B60, B64 |
| RN46 | ET | MVP | NGINX deriva el tráfico a web y API separadas. Empaquetar los servicios propios en Docker. El navegador no accede a la base. | Backend / equipo | B10, B11, B12, B55, B67, B71, B73, B75 |
| RN47 | ET | MVP | Cada control bloqueante requiere caso, versión y evidencia. Un resultado incierto o un defecto crítico sin aislar impide el avance. | Backend / equipo | B09, B11, B17, B48, B55, B57, B59, B63, B70, B72, B74, B75, B76, B78, B82 |
| RN48 | ET | MVP | Verificar el resultado antes de reintentar escrituras. Recuperar datos y archivos en aislamiento y conciliar antes de reabrir. | Backend / equipo | B12, B48, B54, B55, B57, B59, B66, B68, B69, B70, B71, B73, B74, B76, B78, B81 |
| RN49 | E07 | MVP | Los originales son privados. La copia autorizada excluye metadatos de ubicación. Revocar acceso impide recuperarla por rutas antiguas bajo control del sistema. | Backend / equipo | B27, B54, B57, B59, B69 |
| RN50 | ET | Salida condicional | La salida distribuida depende de pruebas de fallo, objetivos aceptados, reversión y aprobación. La pérdida regional exige otra estrategia. | Backend / equipo | B66, B67, B68, B69, B70, B71, B72, B73, B74 |

## Historias de origen

| HU | Proceso | Alcance | Historia | Trabajo |
| --- | --- | --- | --- | --- |
| HU01 | P01 | MVP | Como integrante de Romero quiero reutilizar la ficha para responder sin volver a reunir fotos y datos. | B33, B37, B39, B61, B63 |
| HU02 | P01 | MVP | Como integrante de la inmobiliaria quiero ubicar y clasificar mi inventario para poder mostrarlo en conjunto. | B18, B25, B34, B35, B39, B56, B61, B63 |
| HU03 | P02 | MVP | Como miembro invitado quiero abrir el panel de mi agencia para operar su inventario. | B13, B15 |
| HU04 | P02 | MVP | Como integrante de una agencia quiero que cada equipo trabaje con su propia cartera. | B16 |
| HU05 | P02 | Asistida | Como operador de Coevo quiero incorporar una inmobiliaria para preparar su sitio. | B13, B14, B60 |
| HU06 | P03 | MVP | Como operador quiero pegar el aviso existente para aprovechar su información. | B19 |
| HU07 | P03 | MVP | Como operador quiero iniciar la carga aunque todavía no tenga una descripción preparada. | B18 |
| HU08 | P03 | MVP | Como operador quiero distinguir lo confirmado de lo supuesto para evitar publicar datos falsos. | B19, B20, B28, B77 |
| HU09 | P04 | MVP | Como operador quiero indicar un paraje para mostrar la zona sin entregar el punto privado. | B22 |
| HU10 | P04 | MVP | Como visitante quiero reconocer si puedo usar la ubicación para llegar. | B23 |
| HU11 | P04 | MVP | Como operador quiero continuar la localización si falla la fuente externa. | B22 |
| HU12 | P05 | MVP | Como operador quiero retirar una ficha para que deje de verse en el catálogo. | B06, B29, B32 |
| HU13 | P05 | MVP | Como operador quiero detectar una edición simultánea de la misma ficha. | B21, B29 |
| HU14 | P05 | MVP | Como agencia quiero identificar quién autorizó publicar el inmueble. | B28, B29, B56, B77 |
| HU15 | P06 | MVP | Como comprador quiero encontrar propiedades de un grupo en el mapa. | B34, B35 |
| HU16 | P06 | Después | Como visitante quiero consultar alternativas desde el detalle. | — |
| HU17 | P06 | MVP | Como comprador quiero saber qué significa superar una superficie. | B34 |
| HU18 | P07 | MVP | Como visitante quiero iniciar una consulta sin tener que describir el inmueble. | B33 |
| HU19 | P07 | Parcial | Como comprador quiero llevar una copia de la propiedad. | B36 |
| HU20 | P07 | MVP | Como interesado quiero saber cuándo debo preguntar el valor. | B05, B20, B33 |
| HU21 | P08 | MVP | Como vendedor quiero responder con los datos y el enlace ya reunidos. | B07, B37 |
| HU22 | P08 | MVP | Como vendedor quiero evitar mandar como oferta una propiedad ya cerrada. | B06, B07, B38 |
| HU23 | P08 | MVP | Como operador quiero revisar el destinatario antes del envío. | B37, B38 |
| HU24 | P09 | MVP | Como vendedor quiero registrar una reserva para informar al equipo. | B04, B30 |
| HU25 | P09 | MVP | Como integrante de la agencia quiero registrar correctamente la venta para consultar el total. | B03, B31 |
| HU26 | P09 | MVP | Como operador quiero conocer el efecto de volver a ofrecer una propiedad. | B04, B31 |
| HU27 | P10 | MVP | Como operador quiero anotar una llamada para encontrar opciones más tarde. | B41, B42, B43 |
| HU28 | P10 | MVP | Como operador quiero registrar qué tipo de operación pide el interesado. | B42 |
| HU29 | P10 | MVP | Como miembro del equipo quiero retirar un interesado que pide dejar de figurar. | B44 |
| HU30 | P11 | MVP | Como asesor quiero ver los avisos pendientes para organizar mi trabajo. | B45, B46, B47, B79, B80 |
| HU31 | P11 | MVP | Como asesor quiero interpretar bien el presupuesto al ofrecer campos. | B05, B20, B34, B42, B45, B79 |
| HU32 | P11 | MVP | Como vendedor quiero marcar a quién ya avisé para quitar un pendiente. | B46, B47, B80 |
| HU33 | P12 | Prueba | Como operador quiero reutilizar la propiedad para armar un post. | B58, B62, B65 |
| HU34 | P12 | Parcial | Como responsable de la agencia quiero evitar anuncios comerciales incorrectos. | B26, B58 |
| HU35 | P12 | Prueba | Como editor quiero saber si mis cambios quedaron guardados. | B58, B62, B65 |
| HU36 | P13 | Después | Como visitante quiero ver cuántos lotes figuran disponibles. | — |
| HU37 | P13 | Parcial | Como operador quiero preparar material sin modificar por accidente las indicaciones de llegada. | B08, B23, B58 |
| HU38 | P13 | Parcial | Como integrante de la agencia quiero confirmar el terreno antes de difundirlo. | B08, B24, B25, B58 |
| HU39 | P14 | MVP | Como integrante de la inmobiliaria quiero saber qué ventas carecen de importe. | B50 |
| HU40 | P14 | Después | Como responsable quiero interpretar la demanda por tipo. | — |
| HU41 | P14 | MVP | Como integrante del equipo quiero revisar lo último que se cambió. | B49 |
| HU42 | P15 | Asistida | Como operador de Coevo quiero mantener alineados los avisos de portales con las fichas de la inmobiliaria. | B40, B51, B52, B60, B64 |
| HU43 | P15 | Después | Como visitante quiero dejar mis preferencias para que me contacten si aparece algo adecuado. | — |
| HU44 | P15 | Asistida | Como inmobiliaria quiero conservar las búsquedas de mi planilla al cambiar de herramienta. | B40, B53, B56, B60, B64 |

## Procesos de referencia

| Proceso | Nombre |
| --- | --- |
| P01 | El trabajo comercial de Romero |
| P02 | Agencia, invitación y entrada al panel |
| P03 | Alta a partir de texto o carga manual |
| P04 | Ubicación, contorno y precisión pública |
| P05 | Guardar, publicar y retirar una ficha |
| P06 | Encontrar inmuebles en el catálogo |
| P07 | Leer, consultar e imprimir la ficha |
| P08 | Responder enviando una ficha |
| P09 | Reservar, cerrar y volver a ofrecer |
| P10 | Registrar y eliminar interesados |
| P11 | Cruzar oferta y demanda y marcar avisos |
| P12 | Preparar publicaciones y videos |
| P13 | Loteos y pieza «Desde arriba» |
| P14 | Interpretar el resumen de actividad |
| P15 | Portales y seguimiento fuera del sistema |

## Requisitos de producto

| ID | Tema | Alcance | Prueba | Trabajo |
| --- | --- | --- | --- | --- |
| A01 | Aislar las inmobiliarias | Invitar a un miembro, resolver la agencia y permitir únicamente las acciones autorizadas. El visitante sólo accede a la vista pública. | Usar la misma referencia en dos agencias de ensayo. Una cuenta revocada pierde el acceso. Ninguna consulta, descarga o cambio cruza agencias. | B13, B14, B15, B16, B17, B54, B55, B57, B76 |
| A02 | Validar la cartera inicial | Conciliar las once referencias del proyecto con Romero. Confirmar propietario o fuente, vigencia, permiso de difusión y datos aptos para publicar. | Toda referencia queda validada u oculta. Las rutas y los datos de demostración quedan fuera de la publicación real, también ante un error de conexión. | B01, B02, B18, B29, B56, B57, B61 |
| A03 | Cargar y revisar una oferta | Ingresar datos a mano o aprovechar un texto. Separar lo detectado de lo confirmado. Registrar tipo, operación, zona, precio, moneda, unidad, medidas y financiación informada. | Un precio ambiguo queda pendiente. Si se marca «a consultar», la ficha lo indica. Dos operadores que editan la misma versión reciben un aviso de conflicto. | B05, B18, B19, B20, B21, B25, B28, B57, B77 |
| A04 | Ubicar sin revelar el acceso | Guardar por separado zona pública, punto privado, entrada confirmada y contorno. Permitir corrección manual si falla la búsqueda geográfica. | Al elegir zona aproximada, la web, las descargas y el mensaje omiten el punto privado. Confirmar el contorno no modifica la entrada. Sin acceso confirmado no se ofrece navegación exacta. | B08, B22, B23, B24, B25, B57 |
| A05 | Preparar material autorizado | Seleccionar fotos, ordenar la portada y revisar qué se mostrará. Vincular cada pieza con la oferta publicada que le dio origen. | Un archivo privado queda fuera de la ficha y sus descargas públicas. Un cambio de precio invalida el borrador de una pieza con el precio anterior. | B08, B26, B27, B54, B57 |
| A06 | Autorizar la publicación | Mostrar una vista previa y registrar fecha, persona y versión aprobada. La agencia define quién puede aprobar. Un borrador nunca reemplaza al contenido vigente. | El visitante ve sólo la versión confirmada. Una edición pendiente no modifica lo compartido. Al retirar la oferta, el enlace viejo deja de ofrecerla. | B06, B21, B28, B29, B32, B57, B77, B78, B82 |
| A07 | Encontrar desde el mapa o la lista | Buscar por zona, tipo, operación, superficie y presupuesto. Aplicar la misma comparación en la web y en los avisos a interesados. Mantener la lista si falla el mapa. | Un campo de 50 ha a USD 2.000/ha queda fuera de un tope total de USD 5.000. Con USD 100.000 entra si los demás filtros coinciden. | B05, B20, B34, B35, B39, B45, B55, B57, B63, B79 |
| A08 | Abrir una ficha de marca | Compartir una dirección estable por oferta. Mostrar estado, precio y unidad, medidas, fotos, financiación comunicada y ubicación permitida. El comprador consulta con la referencia incluida. | La dirección abre desde un teléfono sin cuenta. Una baja no redirige a otra oferta. Si ya hay material impreso con QR, apunta a la misma referencia y respeta el retiro. | B32, B33, B36, B39, B57, B63 |
| A09 | Preparar la respuesta en WhatsApp | Armar texto y enlace con la versión vigente. Antes de abrir el canal, volver a consultar disponibilidad. Revisar destinatario y texto. Permitir copiar para otros canales. | Reservar desde otro dispositivo mientras se redacta. El sistema frena la oferta anterior antes de salir a WhatsApp. Cancelar en el canal no marca entrega ni aviso realizado. | B06, B07, B37, B38, B39, B55, B57, B61, B63 |
| A10 | Reservar, cerrar y volver a ofrecer | Guardar reserva, liberación, venta o alquiler con autor y fecha. Mantener el importe de cierre privado y separado del precio público. Reabrir con historial. | Dos cambios simultáneos no se pisan. Al cerrar por USD 12.500,00 se conserva ese monto exacto. El nuevo alquiler no borra la venta ni cambia el enlace anterior a una oferta distinta. | B03, B04, B30, B31, B54, B57 |
| A11 | Registrar un pedido y su responsable | Anotar persona, canal de entrada, operación pedida, tipo, zona, tamaño, presupuesto con base y autorización para volver a contactar. Asignar responsable y próxima acción. | Un pedido de alquiler no se interpreta como compra. La baja excluye a la persona de la lista activa y detiene los avisos. Acordar el tratamiento de su historial. El equipo puede identificar qué sigue pendiente y quién debe actuar. | B41, B42, B43, B44, B57, B64 |
| A12 | Explicar coincidencias y evitar repeticiones | Ofrecer sólo inmuebles elegibles. Mostrar el motivo de la sugerencia, cuándo se avisó y quién lo marcó. Separar las opciones sin precio comparable. | Una ficha oculta no se sugiere. La misma versión marcada no vuelve a aparecer. Una rebaja queda para revisión humana según el criterio acordado con Romero. | B05, B06, B45, B46, B47, B48, B57, B64, B79, B80, B81, B82 |
| A13 | Revisar la jornada | Mostrar pedidos pendientes, actividad reciente y cierres sin importe. Distinguir actividad, estado actual y hechos históricos. Cada cifra permite volver a su registro. | Al reofrecer un inmueble, la operación anterior permanece en su período. Una venta sin monto sigue identificada como incompleta y jamás se interpreta como venta por cero. | B31, B49, B50, B57, B64 |
| A14 | Controlar la planilla y los portales | Realizar una única conciliación asistida de la planilla. Registrar por portal la referencia externa, el enlace, el encargado y si debe actualizarse o retirarse. | Repetir la carga de prueba sin duplicar pedidos. Una baja queda pendiente por canal hasta verificar la URL. Si no hay confirmación, se informa la tarea abierta. | B40, B51, B52, B53, B56, B57, B60, B61, B64 |
| A15 | Probar un video con datos de la ficha | En el piloto, generar un formato vertical con fotos permitidas, precio con unidad y referencia. Previsualizar y descargar para revisión humana. Desactivar el ensayo si compromete la operación. | Comparar el tiempo y las correcciones contra la tarea habitual. Cambiar precio o estado exige revisar la pieza antes de exportar. La prueba no mueve el punto de llegada. | B58, B62, B65 |

## Fuera de la base

Quedan diferidos los similares, comparaciones generales de demanda, el formulario público y el inventario agregado de loteos. Se mantienen fuera los envíos automáticos, editor de políticas, servicio independiente para reglas y facturación. La producción distribuida requiere D11. Las 44 historias originales y las 50 reglas incluyen elementos diferidos para preservar su trazabilidad.

## Uso de la planilla

Completar horas, responsable, estado y evidencia en Backlog. En Decisiones registrar persona, estado y evidencia. La hoja Previas verifica requisitos directos. Sprints calcula carga y trabajos aceptados según los datos ingresados. Los cambios de orden exigen revisar manualmente el calendario y las dependencias. La hoja ZEN permite filtrar el reparto por regla y módulo.
