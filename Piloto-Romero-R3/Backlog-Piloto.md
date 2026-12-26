# Llegar antes al piloto de Romero · Alternativas sobre R3

[Informe de decisión](Piloto-Romero-R3.pdf) · [Excel con costos, capacidad y registro de casos](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Coevo-Piloto-Romero.xlsx) · [Calendarios](Calendarios.csv) · [Trabajos](Trabajos.csv) · [Pruebas](Pruebas.csv) · [Decisiones](Decisiones.csv) · [101 trabajos de origen](Trazabilidad.csv)

**Recomiendo el plan P con la capacidad actual.** Empezar la comparación con Romero en la semana 35 y decidir en la 36. Si el equipo confirma 80 h de desarrollo, 28 h de calidad y 20 h de producto por sprint, el mismo alcance puede evaluarse en las semanas 27 y 28 del plan R. Son calendarios alternativos de dos semanas por sprint. Las letras P y R delante del número de sprint pertenecen a esta propuesta y se diferencian de los sprints S de R3 y de las prioridades P0 y P1.

## Decisión que habilita el recorte

La encuesta de Romero priorizó preparar y enviar la ficha. Propongo medir cuánto tarda el asesor en responder correctamente sobre un campo, una casa y un lote individual de un loteo. Usar una prueba supervisada, con casos anonimizados y sin envíos reales ni datos de potenciales compradores. Se llega hasta el texto revisado y el enlace listo para compartir.

Romero y Producto deben aceptar este límite antes de adoptar el calendario. El piloto anterior también validaba seguimiento, avisos y portales. Si se necesita esa evidencia ahora, conservar S01–S23 de R3. Este plan no demuestra adopción del CRM, entrega de mensajes, conversión de compradores ni operación distribuida.

## Tiempo y costo comparables

| Alternativa | Sprints | Inicio del ensayo | Fin | Horas | Equipo USD | Entorno USD | Total USD | Menor gasto inicial USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R3 inicial | 23 | Semana 45 | 46 | 1.868 | 56.610,00 | 1.201,83 | 57.811,83 | 0,00 |
| P · misma capacidad | 18 | Semana 35 | 36 | 1.514 | 45.865,00 | 915,68 | 46.780,68 | 11.031,15 |
| R · mayor dedicación | 14 | Semana 27 | 28 | 1.514 | 45.865,00 | 743,99 | 46.608,99 | 11.202,84 |

El plan P adelanta 10 semanas el ensayo y reduce 19,1 % la inversión inicial. Se desplazan USD 10.745 de trabajo y se ahorran USD 286,15 de entorno. El plan R adelanta 18 semanas y reduce 19,4 % bajo el supuesto de iguales tarifas. La diferencia de USD 171,69 a favor de R desaparece con un recargo de aproximadamente 0,37 % en el equipo. A modo de sensibilidad, con 10 % de recargo R costaría USD 51.195,49. Ambos planes conservan 966 h de desarrollo y operaciones, 329 de calidad y 219 de producto.

**Por qué los plazos tienen sentido.** Hasta la autorización hay 946 h de desarrollo, 318 de calidad y 207 de producto. Con los máximos de R3 la calidad exige por sí sola 16 sprints de preparación antes del ensayo. P utiliza 17 y mantiene una ventana propia para los diez días de prueba. En R los tres máximos permiten un mínimo aritmético de 12 sprints de preparación. Se proponen 13 y la prueba. Estas cotas no consideran esperas. La carga por perfil y el orden se comprobaron por sprint, sin simular disponibilidad diaria de cada integrante.

**Riesgo de calendario.** En P02, P06, P08, P15 y P17 calidad utiliza las 20 horas previstas. En R05 se agota desarrollo y R12 concentra 26 h de calidad. Si falta una decisión, no trasladar la prueba al siguiente tramo para mantener la fecha. Un sprint extra de ensayo cuesta USD 57,23 de entorno más las horas efectivamente utilizadas. Si se consumiera toda la capacidad de P se sumarían hasta USD 2.957,23. Reestimar en B09, tras la primera ficha que abre en móvil y al terminar B39.

## Qué postergar y qué queda en su lugar

| Bloque | Tareas | Horas | Equipo USD | Alternativa temporal | Cuándo retomarlo |
| --- | --- | --- | --- | --- | --- |
| Sugerencias desde texto | B19 | 21 | 645,00 | Ingreso manual con campos obligatorios y aprobación. | Medir minutos por alta y correcciones. Recuperar si la carga manual impide operar. |
| Contactos y búsquedas | B40, B41, B42, B43, B44 | 99 | 2.995,00 | Sólo consultas anonimizadas. Sin altas, pedidos guardados ni contacto saliente. | Antes de tratar personas, completar D06 y probar B44. No abrir el CRM por partes en vivo. |
| Coincidencias y avisos | B79, B80, B45, B46, B47 | 124 | 3.770,00 | El asesor filtra en mapa y lista. No hay recomendaciones, avisos ni recontacto. | Cuando el volumen de búsquedas repetidas lo justifique, validar RN31 y RN33, baja, reintento y marca única. |
| Panel comercial | B49, B50 | 49 | 1.495,00 | Planilla con responsables, demoras y pendientes. Se conserva el monitoreo técnico B92. | Si el cierre diario manual consume el ahorro o quedan pendientes sin dueño. |
| Portales e importación | B51, B52, B53 | 61 | 1.840,00 | Cotejo manual del inventario y de cada canal por su responsable. No hay sincronización ni cargas masivas. | Antes de ampliar cartera o canales, probar origen, deduplicación, permisos y comprobantes por canal. |

**B44 sigue siendo P0 para contactos.** Sólo se difiere junto con toda la capacidad de guardar pedidos, usar datos de personas, importar, marcar o contactar. Comprobar por API y en los trabajadores que las funciones están deshabilitadas. E04_04 y E04_06 sólo ejercitan el recorrido sin pedido ni destinatario real. Rechazar vías excluidas. Si Romero requiere contactos, detener ese uso hasta completar D06, B40–B44 y sus pruebas, incluidas las de baja. No reemplazar B44 por una advertencia.

Video B58, B62, B65, distribución B66–B74 y B95–B97, y PgBouncer, CDN y Redis B98–B101 ya estaban fuera de la base de USD 57.811,83. Su postergación no aporta ahorro adicional. Los 101 trabajos de R3 se distribuyen en 66 retenidos para el piloto, 16 diferidos, 3 de video, 12 de producción y 4 de opciones.

## Qué permanece en R3

- **E01 y ET.** Clerk, membresía y autorización en la API, dos agencias de ensayo, Docker, NGINX, frontend separado, PostgreSQL y PostGIS. Se conservan los ocho críticos y el bloqueo B09. B83–B85 mantienen entrega reversible, presupuesto de conexiones y trazas.
- **E02, E03, E05 y E07.** Alta manual con tipo explícito, precio total o por hectárea, moneda y medidas confirmadas. Zona pública y acceso privado separados. Revisiones, aprobación, reservas concurrentes, cierre, reoferta, retiro y archivos revocables. B86–B88 mantienen objetos privados, cola transaccional, intentos y derivados.
- **E04.** Mapa y lista con filtros exactos, RN32 reutilizable aunque E06 esté apagado, detalle por referencia, QR y relectura antes de copiar. B89–B91 conservan SQL, GiST, paginación y cupos por agencia. Un QR retirado nunca ofrece otra propiedad. Si falla el mapa usar la lista y si no hay vigencia comprobada frenar la respuesta.
- **ZEN.** B75–B78 mantienen el motor embebido en API y trabajador, versiones por agencia y retorno. B81–B82 validan RN08 en sombra y vigencia de efectos. RN31 y RN33 esperan contactos. Una falla del motor no impide ocultar o retirar.
- **ET y monitoreo.** B54, B55 y B92–B94 preservan restauración conjunta de SQL, objetos y lote JDM, pruebas de fallas parciales, telemetría, Prometheus y Grafana, cola y saturación. El panel comercial E08 puede esperar. Redis permanece opcional y PostGIS es la vía normal. No se presupone conmutación productiva verificada.

**Cambio de cobertura.** Mantener A01–A10 en su recorrido aplicable. A03 queda manual, A05 cubre fotos sin pieza de video, A07 compara mapa y lista sin recomendaciones, A09 llega hasta la respuesta revisada. Los importes privados de A10 se verifican por su consulta autorizada. A11–A14 quedan pendientes como funcionalidad, A15 sigue siendo opcional. B57 y B59 certifican únicamente la versión acotada.

## Camino al piloto

```mermaid
flowchart TB
    A["Acordar una prueba de respuesta sin contactos"] --> B["Ocho críticos y evidencia B09"]
    B --> C["API, datos, acceso y controles R3"]
    C --> D["Inventario, RN08, fotos y disponibilidad"]
    D --> E["Catálogo y respuesta en dos teléfonos · B39"]
    E --> F["Recuperación, carga y regresión · B54, B55, B92–94 y B57"]
    F --> G["Candidata B59 y guía B60b"]
    G --> H{"Romero autoriza D17"}
    H -->|Sí| I["Piloto · P18 o R14 · 12 comparaciones"]
    H -->|Pendiente| J["Sólo ensayo interno"]
    I --> K{"B64 · Ahorro, calidad y compromiso de pago"}
    K -->|Evidencia suficiente| L["Priorizar funciones con valor comprobado"]
    K -->|Evidencia insuficiente| M["Ajustar, ampliar la muestra o detener"]
```

[Fuente editable](Plan.mmd) · [Versión vectorial](Plan.svg)

## P · Backlog con la capacidad original

Carga máxima por sprint de 60 h de desarrollo, 20 h de QA y 16 h de producto. Prioridad expresada en cantidad de líneas P0 y P1. Una P0 bloquea el tramo. Las P1 incluidas se requieren para el objetivo. Cada total incluye equipo y el entorno aplicable. Comenzar por esta alternativa si no está confirmada la reasignación.

| Sprint | Sem. | Resultado | IDs en orden | P0 / P1 | Previas y decisiones | Dev / QA / Prod. | Horas | USD total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | 1–2 | Contener riesgos de cartera | B01, B02, B03, B04 | 4 / 0 | D01, D02 | 42 / 14 / 15 | 71 | 2.125,00 |
| P02 | 3–4 | Cerrar ocho críticos | B05, B06, B07, B08, B09 | 5 / 0 | P01, D02 | 58 / 20 / 13 | 91 | 2.755,00 |
| P03 | 5–6 | Docker, API y PostGIS | B10, B11, B12, B13 | 3 / 1 | P02, D02, D03, D06 | 56 / 18 / 15 | 89 | 2.752,23 |
| P04 | 7–8 | CI/CD, conexiones y trazas | B83, B84, B85 | 3 / 0 | P03, D02 | 56 / 18 / 8 | 82 | 2.577,23 |
| P05 | 9–10 | Clerk y aislamiento | B14, B15, B16, B17 | 3 / 1 | P03, P04, D03 | 56 / 19 / 12 | 87 | 2.697,23 |
| P06 | 11–12 | Alta manual y ZEN local | B18, B20, B21, B75 | 1 / 3 | P02, P03, P04, P05, D02, D04 | 60 / 20 / 12 | 92 | 2.857,23 |
| P07 | 13–14 | Mapa, acceso y lotes | B22, B23, B24, B25 | 1 / 3 | P02, P03, P06, D04 | 56 / 18 / 13 | 87 | 2.702,23 |
| P08 | 15–16 | RN08 y cola transaccional | B76, B77, B78, B87 | 4 / 0 | P03, P04, P06, P07, D04 | 58 / 20 / 13 | 91 | 2.812,23 |
| P09 | 17–18 | Objetos y reintentos | B86, B88, B81, B48 | 3 / 1 | P04, P05, P06, P08, D02, D04 | 56 / 19 / 9 | 84 | 2.622,23 |
| P10 | 19–20 | Fotos y vista previa | B26, B27, B28 | 1 / 2 | P05, P06, P07, P08, P09, D04 | 54 / 18 / 12 | 84 | 2.607,23 |
| P11 | 21–22 | Publicación y disponibilidad | B29, B30, B31, B32 | 4 / 0 | P01, P02, P08, P10, D04, D05 | 58 / 19 / 14 | 91 | 2.817,23 |
| P12 | 23–24 | Catálogo, mapa y QR | B33, B34, B35, B36 | 0 / 4 | P02, P05, P06, P07, P11, D05 | 56 / 19 / 12 | 87 | 2.697,23 |
| P13 | 25–26 | Índices y cupos por agencia | B89, B90, B91 | 3 / 0 | P04, P05, P12 | 54 / 18 / 8 | 80 | 2.507,23 |
| P14 | 27–28 | Respuesta y validación RN08 | B37, B38, B39, B82 | 2 / 2 | P02, P09, P11, P12, P13, D05 | 56 / 19 / 14 | 89 | 2.747,23 |
| P15 | 29–30 | Restauración y transición | B54, B55, B56, B60a | 2 / 2 | P01, P03, P04, P05, P08, P09, P10, P11, P12, P13, P14, D07, D08 | 60 / 20 / 13 | 93 | 2.882,23 |
| P16 | 31–32 | Alertas, carga y recuperación | B92, B93, B94 | 3 / 0 | P04, P08, P09, P13, P14, P15, D08 | 54 / 19 / 9 | 82 | 2.552,23 |
| P17 | 33–34 | Regresión y permiso de piloto | B57, B59, B60b, B61 | 2 / 2 | P05, P09, P14, P15, P16, D07, D08, D10, D12, D17 | 56 / 20 / 15 | 91 | 2.792,23 |
| P18 | 35–36 | Prueba con Romero | B63, B64 | 0 / 2 | P17, D10 | 20 / 11 / 12 | 43 | 1.277,23 |

## R · Backlog con dedicación adicional

Requiere reservar hasta 20 h más de desarrollo, 8 h más de calidad y 4 h más de producto por sprint que en P. Revisar dedicación, costos de coordinación y costo de oportunidad antes de comprometer la fecha. Los tiempos parten de trabajo efectivo a la misma tarifa y dependen de la disponibilidad simultánea de quienes revisan. En R02, B10 sólo comienza después del cierre B09.

| Sprint | Sem. | Resultado | IDs en orden | P0 / P1 | Previas y decisiones | Dev / QA / Prod. | Horas | USD total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | 1–2 | Cartera, precio y acceso | B01, B02, B03, B04, B05, B08 | 6 / 0 | D01, D02 | 70 / 22 / 20 | 112 | 3.390,00 |
| R02 | 3–4 | Cerrar críticos y preparar base | B06, B07, B09, B10, B12 | 5 / 0 | R01, D02 | 66 / 22 / 13 | 101 | 3.132,23 |
| R03 | 5–6 | API, roles, CI/CD y trazas | B11, B13, B83, B84, B85 | 4 / 1 | R02, D02, D03, D06 | 76 / 26 / 18 | 120 | 3.687,23 |
| R04 | 7–8 | Clerk, aislamiento y alta | B14, B15, B16, B17, B18 | 3 / 2 | R02, R03, D03, D04 | 76 / 25 / 16 | 117 | 3.617,23 |
| R05 | 9–10 | Precio, edición, mapa y lotes | B20, B21, B22, B23, B24, B25 | 1 / 5 | R01, R02, R04, D04 | 80 / 27 / 19 | 126 | 3.872,23 |
| R06 | 11–12 | ZEN y cola transaccional | B75, B76, B77, B78, B87 | 5 / 0 | R02, R03, R04, R05, D02, D04 | 74 / 25 / 15 | 114 | 3.522,23 |
| R07 | 13–14 | Objetos y fotos privadas | B86, B88, B26, B27 | 2 / 2 | R03, R04, R05, R06, D02, D04 | 72 / 23 / 11 | 106 | 3.312,23 |
| R08 | 15–16 | Revisión y disponibilidad | B28, B29, B30, B31, B32 | 4 / 1 | R01, R02, R05, R06, R07, D04, D05 | 74 / 25 / 20 | 119 | 3.647,23 |
| R09 | 17–18 | Catálogo y QR por referencia | B33, B34, B35, B36, B89 | 1 / 4 | R01, R03, R04, R05, R08, D05 | 70 / 24 / 14 | 108 | 3.337,23 |
| R10 | 19–20 | PostGIS, cupos y respuesta | B90, B91, B37, B38 | 3 / 1 | R02, R03, R04, R08, R09, D05 | 74 / 24 / 13 | 111 | 3.452,23 |
| R11 | 21–22 | Prueba comercial y restauración | B39, B81, B82, B48, B54, B60a | 4 / 2 | R02, R06, R07, R08, R09, R10, D07, D08 | 70 / 24 / 16 | 110 | 3.387,23 |
| R12 | 23–24 | Fallas, alertas y recuperación | B55, B92, B93, B94 | 4 / 0 | R03, R04, R06, R07, R09, R10, R11, D08 | 72 / 26 / 13 | 111 | 3.422,23 |
| R13 | 25–26 | Transición, regresión y permiso | B56, B57, B59, B60b, B61 | 2 / 3 | R01, R04, R08, R11, R12, D07, D08, D10, D12, D17 | 72 / 25 / 19 | 116 | 3.552,23 |
| R14 | 27–28 | Prueba con Romero | B63, B64 | 0 / 2 | R13, D10 | 20 / 11 / 12 | 43 | 1.277,23 |

## Cómo se resolvieron las dependencias

Siete trabajos tenían dependencia directa de una tarea diferida. Las sustituciones que siguen son condiciones propuestas para la prueba reducida. Se conservan sus horas para ejecutar controles de alcance equivalente en los recorridos habilitados. B60 se divide en dos partes con las mismas 22 horas. Por eso hay 67 líneas de ejecución para 66 identificadores originales.

| Trabajo | Requisitos originales B | Requisitos propuestos B | Motivo y control |
| --- | --- | --- | --- |
| B28 | B19, B20, B21, B23, B24, B25, B27, B78 | B20, B21, B23, B24, B25, B27, B78 | Sin extracción desde texto. La revisión sigue exigiendo todos los hechos y permisos. |
| B81 | B78, B80 | B78, B87, B88 | Sustituir B80 con trabajo sobre una copia en vuelo y una evaluación RN08. La versión se valida en el adaptador y se repite al integrar. |
| B48 | B46, B87 | B87, B88, B81 | Probar idempotencia con derivados privados. La marca de aviso recuperará su prueba al habilitar E06. |
| B93 | B48, B53, B55, B87, B88, B91 | B48, B55, B87, B88, B91 | Cambiar la importación por carga concurrente de objetos. Comprobar la misma presión, interrupción y recuperación. |
| B56 | B01, B29, B39, B53, B54 | B01, B29, B39, B54 | Conciliación manual del inventario. Sin importar clientes ni pedidos. |
| B57 | B17, B39, B47, B50, B52, B53, B54, B55, B82, B92, B93, B94 | B17, B39, B48, B54, B55, B82, B92, B93, B94 | Aceptar expresamente el protocolo de respuesta acotado. Mantener pendientes los requisitos excluidos del MVP completo. |
| B60a | B50, B52, B56 | B39, B48 | Preparar la guía con el circuito demostrado, sin esperar al panel o los portales. |
| B60b | B50, B52, B56 | B56, B60a | Validar la guía sobre el inventario conciliado. Las dos partes de B60 conservan 22 horas en total. |
| B82 | B81 | B81, B29 | Comparar RN08 en sombra en ambas agencias. RN31 y RN33 permanecen inactivas. |
| B61 | B39, B56, B59, B60 | B39, B56, B59, B60b | D10 se anticipa para acordar casos y método. D17 requiere el acta de B59, el límite de alcance y la guía probada. |
| B64 | B63, B60 | B63, B60b | Decidir avance sólo respecto de la respuesta comercial. Seguimiento, portales y producción requieren evidencia aparte. |

El archivo [Trabajos.csv](Trabajos.csv) conserva prioridad, origen, esfuerzo por rol, condiciones B y D, historia, dos criterios por línea y ajustes. Las referencias a pruebas anteriores no acreditan la implementación futura. Los caminos postergados deben probarse al volver a habilitarlos.

## Decisiones humanas

| ID | Responsable | Plan P | Plan R | Acuerdo mínimo |
| --- | --- | --- | --- | --- |
| D01 | Producto y Romero | P01 | R01 | Vigencia de cada referencia, formato monetario, reservas, permisos de cierre y cambio de operación. |
| D02 | Responsable técnico | P01 | R01 | Entorno aislado, copia sintética, muestra geográfica, restauración y autorización técnica de cambios sensibles. |
| D03 | Romero y Coevo | P03 | R03 | Roles y permisos aprobados, marca, canal, agencia de ensayo, configuración de Clerk y autorización de implementación de acceso. |
| D06 | Romero y Coevo | P03 | R03 | Para la muestra, exigir anonimización, permiso de uso y custodia. La parte de CRM de D06 queda pendiente. Sin datos de personas ni recontacto. |
| D04 | Romero y producto | P06 | R04 | Campos mínimos por tipo, superficie comparable, moneda, límites, derechos de fotos, precisión pública y quién aprueba. |
| D05 | Responsable comercial | P11 | R08 | Qué se ve al reservar, cuándo liberar, cierres directos admitidos, impresión y texto de respuesta por estado. |
| D07 | Operación de Coevo | P15 | R11 | Identificar responsable, comprobante y plazo por canal en la planilla actual. Bloquear cada canal sin responsable. |
| D08 | Responsable del servicio | P15 | R11 | Acordar copias, objetos, soporte y criterio de retorno antes del ensayo de restauración. No afirmar recuperación sin medición. |
| D10 | Producto y Romero | P17 | R13 | Antes de B61, definir doce pedidos y método de comparación, asistencia y condiciones de pago. Sin muestra suficiente, extender y registrar costo. |
| D12 | Producto, Romero y técnica | P17 | R13 | Aceptar únicamente el lote RN08, evidencia por agencia, reversión y límites. RN31 y RN33 inactivos. |
| D17 | Romero y titular del servicio | P17 | R13 | Romero y titular aceptan el alcance reducido tras B59 y la operación manual verificada. Requiere evidencia de D08 y D12. Sin permiso, sólo ensayos internos. |

**D17.** La autorización de Romero sólo alcanza esta prueba con inventario controlado. Verificar la guía B60b y el acta B59 antes de la firma. D11 y D18 conservan las condiciones de R3 para distribución y tráfico. La validación con otras agencias, la prueba de pérdida de host, el retorno de base y la habilitación por grupos siguen fuera del piloto.

## Registro de aceptación

Los 52 casos de origen quedan clasificados en 21 íntegros, 13 con variante para la prueba, 11 diferidos, 2 de distribución y 5 opcionales. Se agregan tres controles del alcance reducido. Son 37 comprobaciones propuestas antes de iniciar, además de los criterios de tarea y los ocho críticos. Cada variante sólo cubre el tramo indicado. Los originales pendientes se retoman al activar su recorrido. [Registro de pruebas y evidencia](Pruebas.csv).

| Caso | Situación | Prueba aplicable |
| --- | --- | --- |
| PR03 | Cambios sin publicar | Rechazar la nueva revisión. El enlace conserva el precio publicado y no se genera aviso. |
| PR05 | Dos reservas | Dos reservas simultáneas. Una sola reserva y evento, el segundo intento recibe 409. Verificar sin panel comercial. |
| PR07 | Nueva oferta e historial | Reofertar con otra referencia. Conservar el cierre y el importe exacto, privado mediante E05_06. El informe mensual queda pendiente. |
| PR10 | Reserva durante la respuesta | Bloquear la preparación abierta tras reservar desde otro dispositivo. No permitir salida ni crear un aviso. |
| PR11 | Precio por hectárea | Comprobar 50 ha por USD 2.000/ha en mapa y lista. Se excluye con tope 5.000 y entra con 100.000. Las sugerencias esperan. |
| PR24 | Paridad del filtro | Contrastar límites, moneda y base de precio entre mapa y lista. Repetir contra coincidencias cuando E06 esté disponible. |
| PR30 | Modo sombra | Provocar divergencia RN08 en sombra. Debe quedar sólo registro técnico, sin actividad de negocio. |
| PR32 | Promoción y reversión | Paquete RN08 incompatible. Detener promoción y volver al lote anterior. Repetir con los otros modelos al reincorporarlos. |
| PR35 | Exportador fuera de servicio | Detener el exportador y verificar escritura con ET_01. Sin datos personales ni efectos duplicados. Repetir con el panel y Loki al incorporarlos. |
| PR37 | Atomicidad | Abortar la transacción que registra una carga y su tarea de copia. Repetir con éxito una sola vez. Verificar también la atomicidad de publicación y actividad. |
| PR38 | Concesión vencida | Reclamar dos veces el trabajo de una imagen tras vencer la concesión. El primer intento no confirma y queda una sola copia. |
| PR45 | Carga interrumpida | Interrumpir una tanda de copias privadas en dos agencias. Conciliar salida incierta y garantizar capacidad de baja durante la carga. |
| PR46 | Restauración conjunta | Recuperar SQL, objetos y ZEN. Verificar permisos, ofertas, trabajos y copias revocadas. Repetir con avisos al activar E06. |
| AC1 | Acceso a funciones aplazadas | Probar accesos directos y tareas de seguimiento, importación, avisos y video. No se aceptan, ni se guardan contactos ni se envían mensajes. |
| AC2 | Salida sin pedido | Intentar asociar un pedido o un teléfono de cliente. Rechazar el camino excluido. La simulación sin datos personales revalida la ficha y no contacta. |
| AC3 | Planilla y canal manual | Cruzar once referencias, responsable, momento, baja y constancia por canal. Un canal sin prueba queda pendiente. Ensayar retorno sin reactivar ofertas. |

## Medición y decisión comercial

1. En B13, obtener tres ejemplos anonimizados y documentar el circuito actual. En B39, hacer una demostración en dos teléfonos con esos ejemplos. Es una oportunidad de corregir antes de la medición, sin habilitar uso real.
2. Para D10 reservar doce casos, cuatro de campo, cuatro de casa y cuatro de loteo, con oferta individual por lote. Alternar en el mismo teléfono qué método empieza. No enviar mensajes ni usar datos de clientes. Medir desde la lectura hasta la respuesta correcta, revisada y lista para compartir.
3. Contar intentos, fallos y segundos por método. Comparar la mediana de los mismos pares correctos. Informar exclusiones. Si la base vale cero, informar segundos absolutos. Completar o ampliar la muestra si faltan casos. Registrar trabajo de alta, cambios, consultas y conciliación en minutos de Romero y Coevo sin duplicarlos.
4. Discutir en D10 la meta propuesta del 30 % de reducción de mediana sin aumentar errores. Un importe incorrecto, exposición privada, acceso entre agencias o retiro presentado como vigente obliga a parar, corregir y repetir. Una mejora de velocidad jamás compensa ese fallo.
5. B64 registra avanzar, ajustar o detener. Para avanzar, exigir calidad, menos trabajo total y evidencia de disposición a pagar por alta, abono y soporte. Si sólo mejora la presentación o el ahorro depende de soporte gratuito, revisar el alcance antes de escalar. No extrapolar doce casos al mercado.

## Después del piloto, sólo si se justifica

Esta secuencia recupera todos los diferidos con la capacidad P. Priorizar sólo el problema que aparezca en la prueba, junto con sus dependencias. Las horas extra son una **provisión nueva y orientativa** para integrar y repetir pruebas. No pertenecen al costo de llegada. El detalle por perfil está en la hoja Retorno.

| Sprint | Entrega | Tareas | h R3 | h extra | Horas | USD con entorno | Condición |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C01 | Carga y búsquedas | B19, B40, B41, B42 | 83 | 6 | 89 | 2.777,23 | Restituir sugerencias sin aprobar automáticamente. B40 requiere D06. Datos de prueba hasta B44. |
| C02 | Consentimiento y políticas | B43, B44, B79, B80 | 88 | 0 | 88 | 2.702,23 | Aprobar D06 íntegra. Probar baja y permiso de contacto antes de RN31 y RN33. Sin activación comercial. |
| C03 | Avisos y revalidación | B45, B46, B47 | 73 | 21 | 94 | 2.907,23 | Tras B80 y antes de B46, completar B81 y B82 con ambos modelos. Tras B46, repetir B48 para la marca única. |
| C04 | Panel y portales | B49, B50, B51, B52 | 85 | 7 | 92 | 2.837,23 | Revisar permisos de informes, origen y constancias externas. D07 completa y revisión de tiempos. |
| C05 | Importación y regresión | B53 | 25 | 41 | 66 | 2.032,23 | Probar duplicados y repetir B54–B57, B59–B61, B93 y B94 con pedidos y canales. Aceptar A01–A14, D12 y nuevo permiso antes de uso. |

Los 16 trabajos suman 354 h y USD 10.745. La integración propuesta suma 75 h y USD 2.225. Cinco ventanas de ensayo añaden USD 286,15. Volver a incorporar todo supondría USD 13.256,15 adicionales. El acumulado de P más esa ampliación sería USD 60.036,83 en 46 semanas, USD 2.225 por encima de la referencia. En R más ampliación serían USD 59.865,14 en 38 semanas. No se incluye una segunda ronda comercial ni el costo de producción. Si se sabe de antemano que todo es indispensable, el plan completo R3 evita esa reintegración.

## Bases de cálculo y fuentes

- Tarifas internas de R3 en USD por hora de desarrollo, calidad y producto de 35, 20 y 25 respectivamente. Se pagan horas efectivas. La planificación toma el equipo original como supuesto, sin afirmar disponibilidad. Entorno de USD 124 mensuales desde B10, multiplicado por 12 y dividido por 26, redondeado a USD 57,23 por ventana. R3 original usa 21 ventanas pagas, P usa 16, R usa 13.
- Las cifras excluyen pagos adicionales por dedicación, contratación, impuestos, gastos variables, costos comerciales y horas de Romero. La hoja Supuestos permite simular un recargo en R. Si se cambia capacidad, revisar los sprints marcados y reprogramar el trabajo. El modelo no mueve tareas por sí solo.
- Base documental de Coevo 21a9866. Propuesta-MVP/Propuesta-MVP-Coevo.md para el problema de Romero y la meta de prueba. Revision-R3/Backlog-MVP/Backlog-MVP-Coevo.csv y Decisiones-R3.csv para horas, alcance y condiciones. Revision-R3/Especificacion-funcional/Infraestructura.md y Pruebas-de-integracion.csv para controles y cobertura. Se validaron aritmética y dependencias del plan. No se hicieron cambios a la aplicación, a la referencia R3 ni a la infraestructura.

## Historias y criterios de la entrega propuesta

Las horas por línea se indican en orden de desarrollo, calidad y producto. Los costos por trabajo son sólo equipo. Los sprints R de la alternativa rápida remiten a las mismas líneas y criterios.

### P01 · Contener riesgos de cartera

Tomar decisión sobre las once referencias. Ocultar lo dudoso y separar muestras. Probar importes y cierres.

#### B01 · Decidir las once referencias

**P0 · E02 · P01 o R01** · 17 h (6 / 2 / 9) · USD 475,00 de equipo.

Como responsable de Romero quiero revisar la cartera inicial para publicar sólo ofertas autorizadas.

- Requiere D01.
- Las once referencias tienen fuente, fecha, responsable, vigencia, precio y permiso o motivo de bloqueo.
- El campo de 188 ha y cualquier dato contradictorio quedan ocultos hasta confirmación, incluso tras una carga incompleta.

#### B02 · Aislar las muestras

**P0 · E04 · P01 o R01** · 10 h (6 / 3 / 1) · USD 295,00 de equipo.

Como agencia quiero separar la demostración para que nadie consulte inventario ficticio.

- Requiere D02.
- En una compilación pública, /romero/lote y /romero/muestra responden 404 con y sin base.
- El paquete público excluye la geometría de ejemplo. Sin conexión jamás reaparece el catálogo de prueba.

#### B03 · Interpretar importes argentinos

**P0 · E05 · P01 o R01** · 18 h (12 / 4 / 2) · USD 550,00 de equipo.

Como vendedor quiero ver el importe interpretado antes de guardar para evitar alterar el valor de una venta.

- Requiere D01.
- USD 12.500,00 se lee igual en el detalle y en el resumen autorizado después de recargar.
- Se rechazan formatos ambiguos antes de escribir. Los históricos dudosos se listan para cotejo individual.

#### B04 · Impedir cierres incompatibles

**P0 · E05 · P01 o R01** · 26 h (18 / 5 / 3) · USD 805,00 de equipo.

Como operador quiero que la operación limite los cambios de estado para preservar cada negocio.

- Requiere D01.
- Una venta cerrada rechaza el cambio directo a alquiler. Una oferta nueva no hereda reservas.
- Dos cambios simultáneos sobre la misma versión dejan un único cierre y un conflicto visible.

### P02 · Cerrar ocho críticos

B09 exige evidencia de los ocho críticos. Distinguir total y valor por ha, proteger bajas y ubicación.

#### B05 · Distinguir total y precio por hectárea

**P0 · E02 · P02 o R01** · 24 h (16 / 5 / 3) · USD 735,00 de equipo.

Como asesor quiero comparar el presupuesto en la unidad pedida para descartar ofertas fuera de rango.

- Requiere B03.
- 50 ha a USD 2.000/ha equivalen a USD 100.000. Tanto el buscador como el cruce rechazan un tope total de USD 5.000.
- Sin superficie o moneda confirmada, el total queda pendiente. Un precio a consultar no se convierte en cero.

#### B06 · Bloquear fichas ocultas

**P0 · E02 · P02 o R02** · 16 h (10 / 4 / 2) · USD 480,00 de equipo.

Como editor quiero que ocultar una oferta corte su difusión desde cualquier pantalla.

- Requiere B01, B04.
- Tras ocultarla, desaparece de Propiedades para envío, Mandar y sugerencias a interesados. Sigue en administración.
- Abrir una selección previa exige revalidarla. Si continúa oculta, el sistema bloquea el mensaje y el enlace comercial.

#### B07 · Frenar ofertas cerradas

**P0 · E04 · P02 o R02** · 16 h (10 / 4 / 2) · USD 480,00 de equipo.

Como vendedor quiero conocer el estado antes de enviar para evitar ofrecer algo ya cerrado.

- Requiere B06.
- La reserva, venta o alquiler interrumpe la preparación comercial en mapa, lista y vista previa.
- Una ficha histórica permitida indica el estado y omite el importe privado. Quedan deshabilitadas las acciones de oferta.

#### B08 · Proteger el destino de llegada

**P0 · E03 · P02 o R01** · 17 h (12 / 3 / 2) · USD 530,00 de equipo.

Como editor quiero trabajar sobre un contorno sin desplazar el acceso que recibe el comprador.

- Requiere D02.
- Con puntos distintos, editar el contorno deja intactos el destino y su enlace público.
- Si no se puede aislar la escritura, se deshabilita la función y se prueba su inaccesibilidad. Reactivarla exige repetir el ensayo.

#### B09 · Aceptar la contención inicial

**P0 · ET · P02 o R02** · 18 h (10 / 4 / 4) · USD 530,00 de equipo.

Como responsable de calidad quiero evidencias de los ocho críticos antes de ampliar el sistema.

- Requiere B01, B02, B03, B04, B05, B06, B07, B08.
- La matriz contiene versión, entrada, resultado y evidencia por hallazgo. Se repiten los ocho escenarios sobre datos de prueba.
- Un fallo abierto bloquea el avance a la versión siguiente. La contención sólo vale si la ruta afectada queda inaccesible.

### P03 · Docker, API y PostGIS

Levantar NGINX, web, API, PostgreSQL y PostGIS por separado. Acordar perfiles y muestra anónima.

#### B10 · Arrancar los servicios en Docker

**P0 · ET · P03 o R02** · 27 h (20 / 5 / 2) · USD 850,00 de equipo.

Como desarrollador quiero levantar la aplicación desde cero para reproducir un fallo de forma aislada.

- Requiere B09, D02.
- En un entorno limpio arrancan NGINX, web, API y PostgreSQL con PostGIS. La guía explica cómo preparar datos sintéticos.
- Al reiniciar la API los datos persisten. Las pruebas distinguen servicio iniciado de servicio listo y no exponen la base al navegador.

#### B11 · Separar la API del frontend

**P0 · ET · P03 o R03** · 26 h (18 / 6 / 2) · USD 800,00 de equipo.

Como equipo técnico quiero un contrato versionado para evolucionar web y backend de forma independiente.

- Requiere B10.
- Una lectura de prueba recorre NGINX, Next.js y la API por rutas diferenciadas. Se comprueban respuesta válida y error conocido.
- La web no requiere acceso directo a la base. Si la API no responde, muestra indisponibilidad sin datos simulados.

#### B12 · Ensayar el esquema de datos

**P0 · ET · P03 o R02** · 24 h (16 / 5 / 3) · USD 735,00 de equipo.

Como operador técnico quiero migraciones repetibles para poder reconstruir una instalación de prueba.

- Requiere B10, D02.
- Sobre una base limpia se verifican la extensión espacial, referencias por agencia, versiones y relación inmueble-oferta.
- Una segunda ejecución no duplica registros. Ante una migración interrumpida se recupera el estado comprobado y se concilian recuentos.

#### B13 · Acordar roles y casos de referencia

**P1 · E01 · P03 o R03** · 12 h (2 / 2 / 8) · USD 310,00 de equipo.

Como responsable de agencia quiero distribuir atribuciones para saber quién prepara, autoriza, cierra y retira.

- Requiere B09, D03, D06.
- Romero y Coevo revisan una matriz de acciones por rol. Las decisiones sin resolver siguen denegadas.
- Quedan tres ejemplos anonimizados de campo, casa y lote, el circuito actual y las personas que validarán las pruebas.
- **Ajuste.** D06 se limita aquí a anonimización y custodia de la muestra. Para contactos se exigirá la decisión íntegra.

### P04 · CI/CD, conexiones y trazas

Probar reversión de entrega, límite de conexiones, trazas sin datos personales y disponibilidad real.

#### B83 · Automatizar entregas y reversión

**P0 · ET · P04 o R03** · 28 h (20 / 6 / 2) · USD 870,00 de equipo.

Como responsable de entrega quiero promover la misma imagen comprobada entre entornos.

- Requiere B10, B11, B12, D02.
- En CI/CD validar contrato, migración compatible, pruebas y versión de imagen de web, API y trabajador. Tras B75, comprobar también el lote JDM.
- Una versión deliberadamente defectuosa no recibe tráfico. Volver a la versión sana y comprobar una lectura y una escritura de ensayo.

#### B84 · Limitar conexiones y separar capacidad

**P0 · ET · P04 o R03** · 27 h (18 / 6 / 3) · USD 825,00 de equipo.

Como operador quiero preservar bajas y escrituras cuando se saturan las búsquedas.

- Requiere B11, B12, D02.
- Documentar conexiones máximas al pico de réplicas, incluidas las de transición, reserva de administración y cupos de lectura, escrituras y trabajos.
- Agotar el cupo de lectura. La cola tiene límite y plazo. Rechazar exceso sin agotar la reserva de escritura. Medir la espera de conexión.

#### B85 · Instrumentar rutas y estado de las réplicas

**P0 · ET · P04 o R03** · 27 h (18 / 6 / 3) · USD 825,00 de equipo.

Como equipo de soporte quiero localizar la etapa que origina una demora o un error.

- Requiere B11, B83, D02.
- OpenTelemetry correlaciona petición, SQL y trabajo por identificador opaco sin registrar teléfono, token, mensaje o coordenada privada. Separar vida y disponibilidad.
- Desconectar el exportador. Las operaciones independientes continúan, los búferes tienen límite y una réplica incapaz de usar SQL sale del tráfico que lo requiera.

### P05 · Clerk y aislamiento

Dos agencias con igual referencia no se cruzan. Sesión revocada y funciones excluidas quedan bloqueadas.

#### B14 · Configurar dos agencias de ensayo

**P1 · E01 · P05 o R04** · 20 h (12 / 4 / 4) · USD 600,00 de equipo.

Como operador de Coevo quiero dar de alta agencias y sus marcas para preparar el piloto.

- Requiere B12, B13, B84, D03.
- Cada agencia tiene identificador, dirección propia, nombre y canal de contacto confirmados. Se acepta igual referencia en agencias diferentes.
- Una dirección de agencia repetida se rechaza. Repetir la carga no mezcla cartera, contacto ni identidad visual.

#### B15 · Entrar al panel con Clerk

**P0 · E01 · P05 o R04** · 29 h (20 / 6 / 3) · USD 895,00 de equipo.

Como miembro invitado quiero iniciar sesión para trabajar únicamente con una membresía vigente.

- Requiere B11, B14, D03.
- Con sesión verificable y membresía activa se abre el panel de la agencia asignada. El catálogo público sigue sin pedir cuenta.
- Una invitación sola, una sesión inválida o la imposibilidad de verificarla impiden el acceso privado.

#### B16 · Autorizar en la API por agencia

**P0 · E01 · P05 o R04** · 27 h (18 / 6 / 3) · USD 825,00 de equipo.

Como administrador quiero limitar cada acción y revocar permisos para proteger la cartera.

- Requiere B15, D03.
- Con la misma referencia en dos agencias, sólo se lee o modifica lo permitido. El soporte requiere asignación explícita.
- Tras la baja local, la siguiente petición privada se deniega aun con sesión previa. El cambio conserva autor y fecha.

#### B17 · Probar el aislamiento de forma continua

**P0 · E01 · P05 o R04** · 11 h (6 / 3 / 2) · USD 320,00 de equipo.

Como responsable de calidad quiero probar las dos agencias con cada entrega para detectar cruces de datos.

- Requiere B16, B84, B85.
- La prueba automática compara lectura, escritura y sesión revocada con identidades de ensayo.
- Probar denegación por agencia y que los caminos de contactos, avisos, importación, portales y video no estén habilitados ni por API ni por tareas. Una fuga detiene la entrega.
- **Ajuste.** Ampliar la regresión de aislamiento a las funciones excluidas. Repetir al añadir cada recurso.

### P06 · Alta manual y ZEN local

Alta manual y edición concurrente. Mismo lote local de ZEN en API y trabajador.

#### B18 · Crear un inmueble y su primera oferta

**P1 · E02 · P06 o R04** · 30 h (20 / 6 / 4) · USD 920,00 de equipo.

Como operador quiero iniciar una ficha manual para registrar un inmueble aunque falten datos.

- Requiere B12, B17, D04.
- Se guarda un borrador con agencia, referencia única, tipo y operación explícitos. Al reabrir se distinguen inmueble y oferta.
- Una referencia ya usada en la agencia produce una alternativa o un error identificable. El borrador no figura en el catálogo.

#### B20 · Normalizar precios y medidas

**P1 · E02 · P06 o R05** · 25 h (16 / 5 / 4) · USD 760,00 de equipo.

Como asesor quiero capturar moneda, base, medidas y financiación para comunicar el mismo valor en todos los canales.

- Requiere B05, B18, D04.
- 28,5 ha equivalen a 285.000 m². Se distinguen superficie cubierta, terreno y superficie ofrecida. Las cifras ambiguas requieren confirmación.
- El vendedor elige precio informado o a consultar. Sólo se guarda financiación declarada. Faltantes críticos bloquean aprobación.

#### B21 · Detectar ediciones simultáneas

**P1 · E02 · P06 o R05** · 14 h (8 / 4 / 2) · USD 410,00 de equipo.

Como editor quiero comparar mi versión con la guardada para no pisar el trabajo del equipo.

- Requiere B18.
- Al guardar dos ediciones de la misma versión sólo la primera modifica la ficha. La otra muestra el conflicto.
- El segundo editor puede recargar y revisar sus cambios sin publicarlos. La versión confirmada sigue identificable.

#### B75 · Empaquetar ZEN en la API y el trabajador

**P0 · ET · P06 o R06** · 23 h (16 / 5 / 2) · USD 710,00 de equipo.

Como responsable técnico quiero validar las tablas en cada imagen para evitar diferencias entre réplicas.

- Requiere B10, B11, B17, B83, D02.
- En la imagen Linux objetivo, API y trabajador cargan el mismo paquete y superan casos conocidos sin red. Se fijan SDK, arquitectura y versiones.
- Un archivo alterado, nodo no admitido o dependencia nativa ausente frena la nueva versión. Sigue disponible la última versión sana.

### P07 · Mapa, acceso y lotes

Separar zona, punto y entrada. Conservar lote individual y superficie comercial verificada.

#### B22 · Separar punto privado y zona pública

**P1 · E03 · P07 o R05** · 27 h (18 / 5 / 4) · USD 830,00 de equipo.

Como operador quiero ubicar el inmueble por paraje o manualmente para mantenerlo localizable aun sin buscador geográfico.

- Requiere B12, B18, D04.
- Se persisten en PostGIS punto privado y representación pública diferenciados. Al fallar la búsqueda se admite corrección manual.
- Una zona aproximada sólo entrega la representación autorizada. El centro de localidad nunca habilita por sí solo la llegada exacta.

#### B23 · Verificar la entrada real

**P0 · E03 · P07 o R05** · 19 h (12 / 5 / 2) · USD 570,00 de equipo.

Como visitante quiero distinguir una referencia aproximada de un acceso válido para organizar la visita.

- Requiere B22, B08, D04.
- Sólo un acceso confirmado y autorizado como exacto genera indicaciones. Un cambio de contorno no cambia la entrada.
- Al reducir la precisión desaparecen el destino exacto, el enlace de navegación y sus coordenadas de la respuesta pública.

#### B24 · Revisar el terreno

**P1 · E03 · P07 o R05** · 25 h (16 / 5 / 4) · USD 760,00 de equipo.

Como operador quiero confirmar el contorno para diferenciar el predio de la fracción ofrecida.

- Requiere B20, B22, D04.
- Se conserva la fuente del dibujo y su condición tentativa hasta revisión. El cálculo geométrico no reemplaza la medida comercial.
- Un polígono dudoso o repetido no duplica el área publicada. Un dibujo en píxeles no se usa como parcela georreferenciada.

#### B25 · Cargar un lote individual

**P1 · E03 · P07 o R05** · 16 h (10 / 3 / 3) · USD 485,00 de equipo.

Como vendedor quiero identificar el lote y su superficie dentro de un conjunto para evitar anunciar todo el predio.

- Requiere B20, B22, D04.
- Dos lotes de un conjunto conservan referencias, medidas y ofertas separadas. Una reserva posterior sólo afectará al lote elegido.
- Si falta confirmar qué fracción se vende, se bloquea la publicación. No se calcula stock global del loteo.

### P08 · RN08 y cola transaccional

RN08 bloquea faltantes. Ensayar reversión de ZEN y reclamo atómico de tareas.

#### B76 · Aislar y versionar las decisiones

**P0 · ET · P08 o R06** · 23 h (14 / 5 / 4) · USD 690,00 de equipo.

Como operador de Coevo quiero identificar la política aplicada por agencia para poder explicar y revertir un resultado.

- Requiere B75, B12.
- Dos agencias con el mismo identificador de oferta usan sus políticas asignadas. Falta de asignación, tipo inválido o salida inesperada bloquean la decisión.
- Persistir sólo versión, huella y códigos en el comando o aviso. Un reintento confirmado devuelve el mismo resultado sin ejecutar la regla otra vez.

#### B77 · Modelar mínimos por tipo en RN08

**P0 · E02 · P08 o R06** · 22 h (14 / 4 / 4) · USD 670,00 de equipo.

Como responsable quiero saber qué falta según el tipo antes de aprobar una ficha.

- Requiere B20, B24, B76, D04.
- Con ejemplos acordados de campo, casa y lote, la tabla informa el faltante preciso. Un borrador incompleto sigue editable y privado.
- Los permisos, la zona, la referencia y el precio se verifican por separado. Un resultado conforme jamás publica ni autoriza por sí solo.

#### B78 · Ensayar fallas y reversión del paquete

**P0 · ET · P08 o R06** · 16 h (10 / 4 / 2) · USD 480,00 de equipo.

Como responsable de calidad quiero demostrar que una falla de decisión no impide retirar una oferta.

- Requiere B77.
- En el adaptador, forzar error, demora y paquete inválido. Las acciones obligatorias se detienen. La ruta de ocultación queda independiente.
- Restaurar el paquete aprobado anterior, comprobar huellas y repetir casos. Registrar divergencias en modo sombra sin efectos ni entradas privadas.

#### B87 · Reclamar trabajos pendientes en forma atómica

**P0 · ET · P08 o R06** · 30 h (20 / 7 / 3) · USD 915,00 de equipo.

Como operador quiero que dos trabajadores no confirmen la misma tarea.

- Requiere B12, B84, B85.
- Usar trabajo como bandeja transaccional. Probar reversión de negocio y tarea juntos. Reclamar con vencimiento y un número de intento creciente.
- Al vencer la concesión otro trabajador reclama. El anterior no puede confirmar después. Probar reintento acotado y paso a revisión ante efecto incierto.

### P09 · Objetos y reintentos

Probar copia privada, intento vencido y reanudación sin efecto duplicado.

#### B86 · Preparar almacenamiento privado de objetos

**P0 · E07 · P09 o R07** · 29 h (20 / 6 / 3) · USD 895,00 de equipo.

Como agencia quiero conservar originales separados de las copias aptas para difusión.

- Requiere B17, B18, B83, D02, D04.
- Probar el adaptador compatible con S3 en ensayo, claves por agencia y revisión, control de tamaño y conciliación de cargas interrumpidas.
- Un original no se sirve por la ruta pública. Si falta el objeto se informa la falla. Identificar huérfanos y conservar evidencia antes de retirarlos.

#### B88 · Preparar derivados en segundo plano

**P1 · E07 · P09 o R07** · 21 h (14 / 5 / 2) · USD 640,00 de equipo.

Como asesor quiero seguir trabajando mientras se prepara una imagen.

- Requiere B86, B87, D04.
- Procesar la copia autorizada fuera de la petición, con límite de concurrencia y una sola salida por revisión y encargo. El estado pendiente no cuenta como foto apta.
- Revocar entre lectura y confirmación. Revalidar, impedir difusión de la copia, controlar reintentos y mantener disponible el texto permitido.

#### B81 · Revalidar trabajos y cambios de versión

**P0 · ET · P09 o R11** · 18 h (12 / 4 / 2) · USD 550,00 de equipo.

Como responsable del piloto quiero revalidar trabajos y cambios de versión para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B78, B87, B88.
- Congelar una copia, revocar el permiso o cambiar la versión y reanudar. El intento antiguo no confirma. Una decisión RN08 anterior no habilita una nueva revisión.
- Probar caída de ZEN y vuelta atrás. Se bloquea sólo la acción dependiente. Retirar, ocultar y reservar siguen disponibles al integrar el circuito en B55 y B57.
- **Ajuste.** Sustituir B80 con trabajo sobre una copia en vuelo y una evaluación RN08. La versión se valida en el adaptador y se repite al integrar.

#### B48 · Recuperar tareas sin repetir efectos

**P0 · ET · P09 o R11** · 16 h (10 / 4 / 2) · USD 480,00 de equipo.

Como responsable del piloto quiero recuperar tareas sin repetir efectos para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B87, B88, B81.
- Interrumpir, expirar y reclamar dos veces una copia. Sólo queda un efecto válido por clave y ningún intento vencido confirma.
- Agotados los reintentos, la tarea queda visible para conciliación y no se informa éxito. No se envían mensajes automáticos.
- **Ajuste.** Probar idempotencia con derivados privados. La marca de aviso recuperará su prueba al habilitar E06.

### P10 · Fotos y vista previa

Revalidar la descarga y la portada. Una edición o revocación invalida la aprobación anterior.

#### B26 · Preparar fotos y portada

**P1 · E07 · P10 o R07** · 26 h (18 / 5 / 3) · USD 805,00 de equipo.

Como editor quiero ordenar las imágenes autorizadas para elegir la portada de cada oferta.

- Requiere B17, B18, B86, B88.
- Se registra autorización, orden y portada. El panel vuelve a abrir sin fotos y muestra qué falta.
- Una carga interrumpida identifica los archivos pendientes. Reintentar no duplica imágenes ni sustituye la portada aceptada.

#### B27 · Restringir la descarga de archivos

**P0 · E07 · P10 o R07** · 30 h (20 / 7 / 3) · USD 915,00 de equipo.

Como responsable de agencia quiero controlar cada descarga para preservar fotos privadas y ubicaciones.

- Requiere B23, B26, B86.
- Sólo se entrega la copia pública autorizada sin metadatos de ubicación. El original y los archivos de otra agencia quedan restringidos.
- Revocar permiso corta nuevas descargas por enlace anterior. Se comprueba el tratamiento de cachés y se registra el resultado.

#### B28 · Revisar la vista previa

**P1 · E02 · P10 o R08** · 28 h (16 / 6 / 6) · USD 830,00 de equipo.

Como aprobador quiero ver exactamente lo que se difundirá para decidir la publicación.

- Requiere B20, B21, B23, B24, B25, B27, B78, D04.
- Vista previa manual con zona, medidas, importe y base, permisos y fotos. No se acepta texto inferido ni se habilitan sugerencias automáticas.
- Una falta obligatoria o un cambio posterior invalida el visto bueno de esa versión. El contenido vigente no se altera. La previa presenta los faltantes de RN08.
- **Ajuste.** Sin extracción desde texto. La revisión sigue exigiendo todos los hechos y permisos.

### P11 · Publicación y disponibilidad

Publicar sólo la revisión aprobada. Resolver reserva simultánea, liberar, cerrar, reofertar y retirar.

#### B29 · Publicar una versión aprobada

**P0 · E02 · P11 o R08** · 28 h (18 / 6 / 4) · USD 850,00 de equipo.

Como responsable quiero dejar constancia de qué autoricé para poder explicar cada publicación.

- Requiere B01, B28, B77, B87, D04.
- Con permiso y versión vigente se registra aprobador, fecha y versión. Se presenta sólo esa instantánea en la consulta pública.
- Un borrador posterior o una aprobación concurrente obsoleta no reemplaza lo ya publicado. Una referencia sin confirmar sigue oculta. Reevaluar RN08 al aprobar o mostrar. Rechazar u ocultar sigue posible ante fallo del motor.

#### B30 · Reservar y liberar

**P0 · E05 · P11 o R08** · 25 h (16 / 5 / 4) · USD 760,00 de equipo.

Como vendedor quiero reservar o liberar una oferta para mantener al equipo actualizado.

- Requiere B04, B29, D05.
- La reserva confirmada la retira de disponibles y mantiene el estado en su enlace. La liberación exige permiso y confirmación.
- Dos reservas simultáneas dejan un solo cambio. Liberar una oferta oculta no habilita su publicación.

#### B31 · Cerrar y reofertar

**P0 · E05 · P11 o R08** · 25 h (16 / 5 / 4) · USD 760,00 de equipo.

Como responsable quiero registrar venta o alquiler y conservar su historial si el inmueble vuelve al mercado.

- Requiere B03, B04, B30, D05.
- La operación admite sólo su cierre compatible. El importe de venta es privado y opcional. La ausencia de monto sigue identificada.
- Un nuevo alquiler tiene otra referencia y enlace. La venta, importe y fecha permanecen en el registro anterior.

#### B32 · Retirar la publicación

**P0 · E02 · P11 o R08** · 13 h (8 / 3 / 2) · USD 390,00 de equipo.

Como editor autorizado quiero retirar una oferta para detener la difusión en los canales propios.

- Requiere B06, B27, B29, D05.
- Retirar conserva el historial, bloquea enlaces de oferta y descargas nuevas y deja una respuesta neutra en la dirección anterior.
- Si el guardado es incierto se informa pendiente, se bloquea el reenvío y se consulta el estado antes de repetir.

### P12 · Catálogo, mapa y QR

Ficha desde celular, mapa y lista equivalentes, precio por hectárea correcto y QR vigente.

#### B33 · Abrir una ficha con marca propia

**P1 · E04 · P12 o R09** · 28 h (18 / 6 / 4) · USD 850,00 de equipo.

Como comprador quiero abrir el enlace sin cuenta para consultar el inmueble correcto desde mi teléfono.

- Requiere B14, B29, B30, B31, B32, D05.
- Muestra marca, estado, precio con unidad, medidas, financiación informada, fotos y zona permitida. Consultar incluye la referencia y el contacto de la agencia.
- Un enlace reservado informa la reserva y uno retirado sólo la baja. Ninguno expone precio de cierre, coordenadas privadas ni otra oferta.

#### B34 · Filtrar el catálogo

**P1 · E04 · P12 o R09** · 28 h (18 / 6 / 4) · USD 850,00 de equipo.

Como comprador quiero buscar por tipo, operación, zona, superficie y presupuesto para encontrar opciones comparables.

- Requiere B05, B20, B29, B30, B31, B32.
- «Más de 30 ha» excluye 30 y «hasta 30 ha» lo incluye. USD 100.000 incluye el campo de 50 ha a USD 2.000/ha.
- Un máximo numérico excluye precios incomparables. Si la selección desaparece al filtrar, no se puede compartir desde la selección anterior.

#### B35 · Alternar entre mapa y lista

**P1 · E04 · P12 o R09** · 20 h (14 / 4 / 2) · USD 620,00 de equipo.

Como visitante quiero ver el mismo conjunto en mapa y lista para continuar la búsqueda si falla el mapa.

- Requiere B22, B23, B34.
- Cambiar de vista conserva filtros y referencias. El mapa sólo sitúa resultados con geometría pública y explica cualquier omisión.
- Si falla el proveedor cartográfico, la lista confirmada y la ficha siguen accesibles. Si los datos fallan se informa indisponibilidad.

#### B36 · Conservar QR e impresión existentes

**P1 · E04 · P12 o R09** · 11 h (6 / 3 / 2) · USD 320,00 de equipo.

Como interesado quiero abrir una referencia impresa para comprobar si sigue disponible.

- Requiere B33, D05.
- El QR de ficha existente abre su oferta. La impresión desde el navegador sólo usa información pública autorizada.
- Tras un retiro, el QR antiguo informa la baja y se impide generar una nueva impresión comercial. No se genera un PDF nuevo.

### P13 · Índices y cupos por agencia

Probar consulta directa y espacial, cursor y límite. La saturación permite retiros y no cruza agencias.

#### B89 · Demostrar acceso puntual y vigencia del QR

**P0 · E04 · P13 o R09** · 21 h (14 / 5 / 2) · USD 640,00 de equipo.

Como visitante quiero abrir una ficha sin descargar la cartera completa.

- Requiere B33, B36, B84, B85.
- Obtener agencia y referencia por clave existente. Comparar planes, bytes y filas con dos tamaños de inventario. La lectura no agrega otras ofertas.
- Repetir con oculta, retirada, reservada y cerrada. Comprobar 404, 410 neutro o antecedente mínimo según corresponda. No devolver fotos revocadas.

#### B90 · Validar índices, paginado y costo espacial

**P0 · E04 · P13 o R10** · 32 h (22 / 7 / 3) · USD 985,00 de equipo.

Como asesor quiero navegar por zonas sin descargar todos los inmuebles.

- Requiere B34, B35, B84.
- Probar GiST sobre geometría pública y consulta de ventana con ST_Intersects. Registrar planes y tiempos con agencias desiguales y filtros rurales.
- Con datos estables, página de 25 y límite de 100 sin huecos ni repetidos. Cursor ajeno o filtros alterados dan 400. Descartar respuestas de movimientos anteriores.

#### B91 · Controlar presión por agencia y ruta

**P0 · ET · P13 o R10** · 27 h (18 / 6 / 3) · USD 825,00 de equipo.

Como responsable quiero que la actividad de otra agencia no impida retirar una oferta.

- Requiere B17, B84, B89, B90.
- Limitar solicitudes y tareas caras por agencia y operación en la API. Usar NGINX para control grueso. Una cuota superada produce 429 y referencia de reintento.
- Saturar mapas y cargas en A. Probar consultas y baja en B y retiro en A con capacidad separada. Una dependencia obligatoria caída da 503.

### P14 · Respuesta y validación RN08

Revalidar antes de copiar. Demostrar tres casos en dos teléfonos, sin envío real. Comparar RN08 en sombra.

#### B37 · Armar la respuesta

**P1 · E04 · P14 o R10** · 27 h (18 / 5 / 4) · USD 830,00 de equipo.

Como vendedor quiero revisar texto, enlace y destinatario para contestar sin reunir la ficha otra vez.

- Requiere B07, B33, B34, D05.
- La vista previa incluye referencia, operación, estado, precio con unidad, zona permitida y enlace estable. Permite editar el saludo o copiar.
- No aceptar un pedido ni destinatario real. Sólo texto y enlace vigentes. Cancelar no genera actividad de contacto. El operador controla la copia sin enviar.
- **Ajuste.** Preparación sin pedido, destinatario de prueba y salida manual. Medir hasta el texto listo.

#### B38 · Comprobar vigencia al salir

**P0 · E04 · P14 o R10** · 25 h (16 / 6 / 3) · USD 755,00 de equipo.

Como vendedor quiero una última verificación para evitar enviar una oferta que acaba de cambiar.

- Requiere B30, B31, B32, B37, B89, B91.
- Desde otro teléfono se reserva, retira o cambia el precio. Antes de copiar o abrir WhatsApp se bloquea la versión vieja.
- Si los datos no se pueden verificar, detener. Cambio de versión exige nueva revisión. No generar entrega, contacto ni seguimiento. Rechazar todo pedido recibido por una vía excluida.
- **Ajuste.** Probar salida sin pedido. Conservar relectura y bloqueo de datos obsoletos.

#### B39 · Demostrar el circuito comercial

**P1 · E04 · P14 o R11** · 22 h (12 / 5 / 5) · USD 645,00 de equipo.

Como responsable de Romero quiero probar un campo, una casa y un lote para revisar el flujo de punta a punta.

- Requiere B35, B36, B38, B90.
- En dos teléfonos de ensayo se recorre alta, aprobación, búsqueda, respuesta y reserva con tres casos anónimos y dos agencias.
- Tras retirar, se reabre el enlace y se prueba la descarga anterior. Cualquier filtración o estado incorrecto bloquea la aceptación.

#### B82 · Comparar resultados en modo sombra

**P0 · ET · P14 o R11** · 15 h (10 / 3 / 2) · USD 460,00 de equipo.

Como responsable del piloto quiero comparar resultados en modo sombra para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B81, B29.
- Contrastar los faltantes de RN08 con los casos acordados por agencia, tipo y versión, sin publicar ni generar avisos. Registrar discrepancias y duración.
- Clasificar y resolver cada discrepancia bloqueante y entregar evidencia para D12. Las pruebas integradas se repiten en B55 y B57.
- **Ajuste.** Comparar RN08 en sombra en ambas agencias. RN31 y RN33 permanecen inactivas.

### P15 · Restauración y transición

Restaurar base y objetos. Ensayar falla parcial y vuelta a la planilla. Definir responsables.

#### B54 · Restaurar base y archivos

**P0 · ET · P15 o R11** · 29 h (20 / 6 / 3) · USD 895,00 de equipo.

Como operador técnico quiero recuperar una copia en aislamiento para medir la pérdida real antes del piloto.

- Requiere B12, B27, B31, B48, B86, B87, D08.
- Se restauran base, versiones de objetos y permisos. Se cotejan conteos, importes, referencias y archivos privados por agencia.
- Se anotan punto recuperado, duración y faltantes. Una diferencia sin explicar o una meta incumplida impide usar datos reales.

#### B55 · Simular fallos parciales

**P0 · ET · P15 o R12** · 29 h (18 / 7 / 4) · USD 870,00 de equipo.

Como operador quiero distinguir un fallo de un guardado incierto para no repetir una venta.

- Requiere B11, B15, B35, B38, B48, B82, B84, B85, B91, D08.
- En pruebas se interrumpe mapa, autenticación, API y respuesta de escritura. La lista sólo sigue si dispone de datos comprobables.
- Los registros correlacionan la petición sin datos privados. Se avisa al responsable y se concilia antes de reintentar un resultado incierto. Una falla de ZEN sólo detiene las decisiones que lo necesitan.
- **Ajuste.** Ensayar el circuito comercial con las variantes B48 y B82. Mantener todos los fallos técnicos del tramo.

#### B56 · Ensayar la transición del inventario

**P1 · E02 · P15 o R13** · 25 h (16 / 5 / 4) · USD 760,00 de equipo.

Como responsable del piloto quiero ensayar la transición del inventario para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B01, B29, B39, B54.
- Conciliar en aislamiento las once referencias, sus fuentes, importes, permisos, fotos, estados y responsables con la planilla. No migrar personas ni búsquedas.
- Probar vuelta a la fuente anterior, mantener ocultas las dudas y registrar las bajas para impedir reactivar retiradas.
- **Ajuste.** Conciliación manual del inventario. Sin importar clientes ni pedidos.

#### B60a · Preparar guía y planilla de control

**P1 · E09 · P15 o R11** · 10 h (6 / 2 / 2) · USD 300,00 de equipo.

Como responsable del piloto quiero preparar guía y planilla de control para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B39, B48, D07.
- Acordar con D07 quién conserva la planilla, verifica cada canal externo y documenta la baja. Identificar responsable y tiempo de revisión.
- Sin responsable no se usa el canal. Preparar registro de tiempos, soporte y vuelta atrás.
- **Ajuste.** Preparar la guía con el circuito demostrado, sin esperar al panel o los portales.

### P16 · Alertas, carga y recuperación

Alertas, tareas interrumpidas, restauración de ZEN y comparación integral por agencia.

#### B92 · Crear paneles y alertas operativas

**P0 · ET · P16 o R12** · 24 h (16 / 6 / 2) · USD 730,00 de equipo.

Como guardia quiero detectar y diagnosticar demoras sin leer datos de clientes.

- Requiere B48, B55, B85, B87.
- Con Prometheus y Grafana visualizar p95, p99, errores, espera del pool, profundidad y edad de cola, intentos, retraso de réplica si existe y versión de ZEN.
- Provocar demora y fallo de exportación. Adjuntar alerta con responsable, procedimiento, tiempos y evidencia de normalización. Excluir datos personales y etiquetas ilimitadas.

#### B93 · Ensayar saturación y recuperación de colas

**P0 · ET · P16 o R12** · 30 h (20 / 7 / 3) · USD 915,00 de equipo.

Como responsable del piloto quiero ensayar saturación y recuperación de colas para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B48, B55, B87, B88, B91.
- Saturar con imágenes sintéticas de dos agencias, pausar un consumidor y reanudar tras el vencimiento. Un intento antiguo no confirma. Verificar una copia válida por clave.
- Forzar respuesta incierta del almacén y conciliar antes de repetir. Verificar que una revocación impide servir la copia y que siguen funcionando retiros y operaciones de la otra agencia.
- **Ajuste.** Cambiar la importación por carga concurrente de objetos. Comprobar la misma presión, interrupción y recuperación.

#### B94 · Verificar una recuperación integral del piloto

**P0 · ET · P16 o R12** · 28 h (18 / 6 / 4) · USD 850,00 de equipo.

Como titular quiero comprobar que datos, objetos y decisiones pertenecen a la misma versión recuperada.

- Requiere B54, B78, B82, B92, B93, D08.
- Sobre la restauración de ensayo de B54, recuperar manifiesto JDM, conciliar trabajos y comprobar permisos, imágenes, referencias y versiones por agencia.
- Verificar ausencia de datos obsoletos sin caché, medir puntos y tiempos de recuperación y registrar faltantes. Cualquier diferencia sin explicar bloquea B57.

### P17 · Regresión y permiso de piloto

B57 y B59 exigen repetir controles. Validar guía y obtener D17 tras B59, antes de iniciar.

#### B57 · Regresión del piloto de respuestas

**P0 · ET · P17 o R13** · 29 h (18 / 7 / 4) · USD 870,00 de equipo.

Como responsable del piloto quiero regresión del piloto de respuestas para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B17, B39, B48, B54, B55, B82, B92, B93, B94.
- Repetir ocho críticos, criterios aplicables de A01–A10 y pruebas de este plan en dos agencias y dos teléfonos. Conservar evidencia de concurrencia, permisos, versión y recuperación.
- Bloquear precio incorrecto, retiro obsoleto, exposición privada, falta de aislamiento, reintentos duplicados y caminos diferidos accesibles. No declarar aprobados A11–A14.
- **Ajuste.** Aceptar expresamente el protocolo de respuesta acotado. Mantener pendientes los requisitos excluidos del MVP completo.

#### B59 · Aceptar la candidata del piloto acotado

**P0 · ET · P17 o R13** · 31 h (20 / 7 / 4) · USD 940,00 de equipo.

Como responsable de calidad quiero cerrar incidencias y repetir el ensayo para decidir si se habilita el piloto.

- Requiere B56, B57, B82, B94, D08, D12.
- Repetir tras el último cambio en la versión candidata. Cada defecto bloqueante está corregido o aislado y verificado. Adjuntar evidencia B57, mismos lotes por réplica y retorno probado.
- Si quedan fallos críticos, la versión no se habilita aunque finalice el sprint. Se identifica quién puede detenerla y cómo revertirla. Comprobar D12 y que cada réplica use el mismo lote. Ensayar la vuelta atrás.
- **Ajuste.** D12 valida RN08 y la versión acotada. Separar el acta del piloto de la aceptación integral de R3.

#### B60b · Ensayar operación y vuelta al circuito manual

**P1 · E09 · P17 o R13** · 12 h (8 / 2 / 2) · USD 370,00 de equipo.

Como responsable del piloto quiero ensayar operación y vuelta al circuito manual para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Requiere B56, B60a, D07.
- Un operador repite alta, cambio y baja en ensayo. Anotar tiempos separados de Romero y Coevo y constancia de los canales externos aplicables.
- Verificar escalamiento, horario y retorno al proceso manual. Sin constancia, dejar pendiente. No conectar portales.
- **Ajuste.** Validar la guía sobre el inventario conciliado. Las dos partes de B60 conservan 22 horas en total.

#### B61 · Autorizar el ensayo con Romero

**P1 · ET · P17 o R13** · 19 h (10 / 4 / 5) · USD 555,00 de equipo.

Como responsable de producto quiero acordar las pruebas para comparar el nuevo flujo con el actual.

- Requiere B39, B56, B59, B60b, D08, D10, D17.
- Romero revisa doce casos anónimos, cuatro por tipo, criterios de exactitud, orden alternado y método de cronometraje. Se ensaya sin mensajes reales.
- Sin autorización expresa de alcance y soporte, detener. Prohibir datos de contactos y envíos reales. El piloto no equivale a una autorización de tráfico.
- **Ajuste.** D10 se anticipa para acordar casos y método. D17 requiere el acta de B59, el límite de alcance y la guía probada.

### P18 · Prueba con Romero

Comparar doce pedidos en diez días hábiles. Registrar errores, minutos y decisión de pago.

#### B63 · Comparar doce respuestas

**P1 · E04 · P18 o R14** · 25 h (12 / 7 / 6) · USD 710,00 de equipo.

Como responsable de Romero quiero comparar resultados equivalentes para comprobar el ahorro de tiempo.

- Requiere B61, D10.
- Durante diez días hábiles se miden desde lectura hasta respuesta correcta, repeticiones, fallos y minutos de asistencia en ambos métodos.
- Se informa la mediana de casos resueltos por ambos, sus exclusiones y los errores. Si faltan casos se amplía la muestra sin declarar éxito.

#### B64 · Decidir la continuidad

**P1 · E09 · P18 o R14** · 18 h (8 / 4 / 6) · USD 510,00 de equipo.

Como responsable de producto quiero conocer el costo y la disposición a pagar para decidir si conviene ampliar el servicio.

- Requiere B63, B60b, D10.
- Comparar calidad, mediana, fallos, intervención manual y costos de ambos equipos. Separar alta, abono y soporte y registrar condiciones de pago. No inferir resultados de funciones ausentes.
- Se registra avanzar, ajustar o detener, con evidencia y responsable. Una opinión favorable sola no habilita producción.
- **Ajuste.** Decidir avance sólo respecto de la respuesta comercial. Seguimiento, portales y producción requieren evidencia aparte.

