# Auditoría documental R14-S2 · Piloto Romero

R14-S2 incorpora cambios para los 20 hallazgos de S1. Al contrastarlos con la observación original, 19 corrigen el problema de diseño y S05 queda parcial. Los cuatro P0 tienen respuesta de diseño. La aceptación en el sistema sigue pendiente.

**Recomendación.** Mantener R14-S2 como base de trabajo interna. Antes de autorizar el piloto, resolver S05 y los seis P1, completar las pruebas de los casos afectados y obtener las dos conformidades D17 para la misma candidata. Ninguna simulación sustituye esas firmas.

Revisión independiente de los entregables de R14-S2 contra Hallazgos.csv de la auditoría S1. El alcance incluye nueve módulos, servicios transversales ET, perfil de arquitectura R3, contratos, datos, estados, pruebas, reglas, planilla y 14 sprints. Se conservaron los originales.

[Informe PDF](Auditoria-R14-S2.pdf) · [Revisión de los 20](Revision-20.csv) · [11 hallazgos](Hallazgos-11.csv) · [14 sprints](Sprints-14.csv)

## Qué se comprobó

Corregido significa que S2 resuelve la contradicción concreta de S1 y permite definir su verificación. Parcial significa que una condición original aún tiene un contraejemplo. Un hallazgo adicional puede afectar el mismo módulo por un caso distinto. Los hallazgos N son nuevos en este informe, incluso cuando el antecedente ya existía.

P1 indica que la diferencia puede cambiar una decisión de publicación, seguridad funcional, aceptación o medición. P2 señala una ambigüedad de implementación, secuencia o evidencia acotada. Las prioridades nuevas son recomendaciones de auditoría.

| Ámbito | Resultado |
| --- | --- |
| Paquete y versiones | 97 archivos idénticos al ZIP, 96 huellas del inventario y su propio CSV. Coinciden 79 huellas de S1, ocho fuentes de procedencia y las 100 transiciones históricas R3. |
| Documentación | 22 Markdown, 30 CSV, ocho JSON, 17 fuentes Mermaid y sus 17 SVG, un DBML, un PDF y un XLSX. Se resolvieron 325 referencias locales. Las 56 aristas de estado coinciden con la tabla. |
| PDF de S2 | 38 páginas y 38 marcadores. Cotejo normalizado de las 50 reglas, 20 correcciones, 11 supuestos y 67 criterios específicos. La coincidencia textual no demuestra corrección funcional. |
| Backlog | 66 trabajos de origen producen 67 líneas al separar B60a y B60b. Se comprobaron 195 dependencias entre tareas, 47 requisitos de decisión, 44 historias, 54 preguntas y 14 sumas por sprint. |
| API y permisos | 49 operaciones activas de 80. Se cotejaron ruta, método, perfiles, condiciones, respuestas y sprints. Swagger Parser y Ajv validaron 84 esquemas, 354 ejemplos incluidos errores y 38 casos del perfil. Se añadieron 20 sondas Q. |
| Aceptación | 43 de 61 casos aplican al piloto. AC1 comprueba exclusiones. Los 150 enlaces directos cubren las 49 operaciones. No se hallaron pruebas que citen expresamente una ruta de un sprint posterior. |
| Persistencia | DBML analizado con @dbml/core. Coinciden 19 tablas, 198 columnas por nombre, tipo y nulabilidad, y 55 relaciones por extremos y orden. Los seis índices parciales son comentarios para implementar en B12. |
| ZEN | Dos instancias locales, 18 casos publicados y ocho combinaciones válidas por instancia. Se contrastaron hechos, decisión y faltantes. Cuatro entradas negativas fueron rechazadas. |
| Libro | Reimportación con Artifact Tool y recálculo en memoria. 16 hojas, 3.698 celdas de 11 hojas cotejadas con CSV. Las 16 simulaciones publicadas se reprodujeron dentro de 50 escenarios de control. |

Las once decisiones continúan pendientes. No hay evidencia de ejecución de las 43 pruebas de aceptación, los ocho críticos de origen ni la campaña real con Romero. El libro original arroja Pendiente y Faltan pares. Se ensayaron documentos, un modelo aislado y la planilla en memoria, sin desplegar servicios ni ejecutar operaciones reales.

## Los 20 hallazgos originales

Se cotejaron los 20 títulos, prioridades y criterios de cierre contra la auditoría de S1. Los ocho críticos H de la cartera son otro conjunto. La columna de ejecución se conserva pendiente en la matriz descargable.

### S01 · P0 · Revocación en curso — Corregido

R puede revocar en Pendiente, Listo o Autorizado. El cambio de versión invalida la confirmación del trabajador. La copia técnica y el permiso son distintos.

**Evidencia.** Transiciones E07 · E07_05 · B88 · PR39, PR46.

**Siguiente verificación.** Pausar y reanudar los dos intentos. Denegar toda descarga incluso después de restaurar y conciliar bajas.

### S02 · P0 · Origen y reutilización de fotos — Corregido

La cabecera y la clave foránea compuesta fijan el origen. Una copia técnica por encargo y archivo puede asociarse a revisiones de la misma oferta. La baja las alcanza a todas.

**Evidencia.** E07_01 · archivo.revision_origen_id · B86/B88 · PR36.

**Siguiente verificación.** Medir objetos reales tras reintentos. Aclarar cómo preparar las dos revisiones en R07 y el nombre del vínculo en datos. Ver N07.

### S03 · P0 · Mínimos de publicación — Corregido

Coincidieron los 18 casos y las 16 evaluaciones adicionales. Z05 pide cubierta, Z06 admite texto sin foto, Z08 pide dos datos y Z09 sólo superficie.

**Evidencia.** Publicacion.md · zen/RN08.json · B77/B82 · PR21/23/30/32.

**Siguiente verificación.** Comparar la misma asignación en réplicas de API y trabajador. Ensayar reversión, indisponibilidad y ocultación. Corregir el escenario PR22 de N02.

### S04 · P0 · Retiro de ubicación exacta — Corregido

Proteger oculta y registra una barrera sin consultar ZEN. Se prohíbe mostrar la revisión anterior. La sucesora aproximada requiere aprobación y una orden para mostrar. O y S escalan a R.

**Evidencia.** E03.md · E02_13 · publicacion · PR08, AC7 y PR46.

**Siguiente verificación.** Repetir en dos dispositivos, con caída de ZEN y restauración. Revisar QR, descarga, mapa, ficha y preparación, incluso la ya habilitada de N03.

### S05 · P1 · Evidencia de la candidata — Parcial

B94 bloqueado, V8 con actas V7, firma vacía y lote aislado incorrecto frenan. Cambiar A1 por A2 en la asignación y las nueve filas, conservando actas y conformidades, deja el resultado favorable.

**Evidencia.** Control C15/C24 · Candidata D9, E9, D15:D16 · RN08 I7:I15.

**Siguiente verificación.** Vincular el acta a versión y lotes aceptados con un valor independiente. Normalizar referencias. Exigir pendiente hasta renovar D12, B59 y D17. Ver X31 y X43.

### S06 · P1 · Intentos de la comparación — Corregido

Sin intentos, con código repetido, tiempo cero o método ausente el libro no recomienda evaluar. Tras repetir el primer par se conservan 200 y 140 s y un error. Se revisan cuatro casos por tipo.

**Evidencia.** Intentos L y M · Casos E:J y P · Control C16:C24 · B63.

**Siguiente verificación.** Conservar el registro temporal exigido en B63 y normalizar las referencias antes de comprobar unicidad. Ver N06. Ratificar sustituciones con D10.

### S07 · P1 · Previa incompleta — Corregido

Con faltantes se prohíbe ficha. Se exige cubierta en casa y ofrecida en campo o lote. El 422 conserva el estado editorial. Q04 y Q06 rechazaron los ejemplos incompatibles.

**Evidencia.** VistaPrevia · Ficha · B28 · PR21.

**Siguiente verificación.** Ejecutar el circuito completo de Z05 y Z06, desde guardar hasta decidir. Q05 expone una rama inversa sin definir. Ver C01.

### S08 · P1 · Secuencia y capacidad — Corregido

Las horas coinciden por perfil. R04 y R13 caben en diez días con dedicación variable y sin holgura en los bloques. B64 añade una jornada tras el corte y sus USD 510 ya están incluidos.

**Evidencia.** Plan.md · control/Agenda.csv · B17/B18 · B60b/B57/B59/B61 · B64.

**Siguiente verificación.** Reservar personas y firmas. Verificar que la regresión cabe en siete horas de QA de B57. Desplazar fechas si el ensayo lleva más.

### S09 · P1 · Prueba de carga — Corregido

Cinco filas definen carga, umbral, versión, responsable y evidencia. B93 exige aprobación previa y alertas. La aceptación contempla 429, 503, trabajo vencido y continuidad de la otra agencia.

**Evidencia.** D02 · Carga-D02.csv · B92/B93 · PR43/44/45.

**Siguiente verificación.** Acordar y medir los límites. Ejecutar retiro además de ocultación durante la saturación. Las fichas vacías mantienen el resultado pendiente.

### S10 · P1 · Texto y enlace obligatorios — Corregido

Preparada y Habilitada exigen texto y url. La copia emplea enlace. Cancelada y Caducada los excluyen. El cronómetro termina con ambos datos correctos. Q14 y Q15 rechazaron respuestas inválidas.

**Evidencia.** Preparacion y Habilitacion · RN01/22/23 · B37/B38 · PR10.

**Siguiente verificación.** Cambiar el precio entre teléfonos y repetir hasta habilitación correcta. Resolver la lectura posterior a la habilitación en N03.

### S11 · P1 · Saludo local — Corregido

El único campo es accion. Q16 y Q17 rechazaron saludo tanto al copiar como al cancelar. AC2 requiere comprobar también trazas, canal y destinatario.

**Evidencia.** Salida · RN24 · B37 · AC2.

**Siguiente verificación.** Inspeccionar peticiones y telemetría de la aplicación. La validación del esquema por sí sola no acredita ausencia en los registros.

### S12 · P1 · Seis tipos de inventario — Corregido

Campo, casa y lote individual pueden difundirse. Loteo se conserva sin oferta. Local y departamento son privados. Se distinguen error de formato, tipo no difundible y fallo de política.

**Evidencia.** E02.md · RN09 · B28 · AC6.

**Siguiente verificación.** Aplicar cada prueba sólo a estados alcanzables. Documentar datos previos de prueba si se intenta mostrar una publicación histórica de tipo privado.

### S13 · P2 · Cobertura por operación — Corregido

Hay 150 vínculos directos entre casos y operaciones. Las 49 activas están citadas y 31 quedan fuera. PR34 incorpora E02_06 y PR08 incorpora E03_01. Los sprints declarados son compatibles.

**Evidencia.** api/Cobertura-80.csv · Aceptacion-43.csv · AC4–AC9.

**Siguiente verificación.** Adjuntar resultado por acción sensible, identidad y versión. Una mención de ruta no comprueba el escenario. Ver N02, N07 y N09.

### S14 · P2 · Aceptación pública en R09 — Corregido

Las tres tareas de origen ahora separan comprobación interna y lectura pública. B33 y B89 recogen el seguimiento. PR40 exige expresamente 410 tras retirar.

**Evidencia.** B27/B29/B32 · B33/B89 · PR03/04/14/39/40.

**Siguiente verificación.** Repetir con la candidata de B57. Completar el índice del retiro y distinguir las pruebas de reserva y cierre de R08 y R09. Ver N09.

### S15 · P2 · Importe de venta rectificado — Corregido

Se conserva la venta sin importe, se completa y se rectifica con motivo. Se verifica historia, versión obsoleta, denegación a O y exclusión del alquiler.

**Evidencia.** RN26 · B31 · E05_06/07 · PR07.

**Siguiente verificación.** Ejecutar simultaneidad, cambios con y sin motivo y lectura del valor anterior. Conservar el respaldo externo del cierre directo.

### S16 · P2 · Reactivación y denegación — Corregido

Activar cubre alta y reactivación. Revocar cubre denegación y salida definitiva. La prueba contempla nueva invitación y protección del último responsable.

**Evidencia.** E01_13 · RN06 · AC5 y PR02.

**Siguiente verificación.** Ejecutar dos cambios concurrentes y pérdida de acceso en la petición siguiente. La acción perfil requiere completar la máquina. Ver N10.

### S17 · P2 · Cálculo y topes — Corregido

15.000 × 100,01 / 10.000 da 150,015. Excluye el tope 150,01 e incluye 150,02. Se muestra 150,02. Se omite el subcentavo. Ambos topes se aplican sin conversión ni redondeo previo.

**Evidencia.** RN17/30/32 · E04.md · PR11/24 · B90.

**Siguiente verificación.** Verificar mapa y lista con los mismos datos. Precisar la base por hectárea para casa sin superficie ofrecida. Ver N05.

### S18 · P2 · Reserva, retiro y cierre — Corregido

La reserva impide el retiro aun estando oculta. El cierre directo exige publicación, disponibilidad y respaldo. Liberar o consumir una reserva no levanta la ocultación.

**Evidencia.** Matriz-comercial.csv · E02 y E05 · RN25 · AC9.

**Siguiente verificación.** Probar cada fila con ambos tipos de operación, incluidos intentos incompatibles. Resolver por separado el descarte de una oferta sin revisión en N04.

### S19 · P2 · Integridad de horas y costo — Corregido

En memoria tanto G7 vacía como R99 activaron revisión. Al restaurar la referencia se obtuvieron 1.514 h y USD 46.608,99. El control diferencia número y vacío.

**Evidencia.** Trabajo C7/G7 · Integridad G7:G73 · Control C7:C11.

**Siguiente verificación.** Recalcular agenda y presupuesto si se reestima. Ninguna de las 67 líneas actuales usa cero horas en un perfil. No se ensayó una futura línea base con cero.

### S20 · P2 · Vigencia de las fuentes — Corregido

El índice distingue archivo histórico y diseño vigente. Las 100 transiciones de origen coinciden con R3. Las 56 activas concuerdan con las aristas de los gráficos de estado. E04 admite copiar o cancelar.

**Evidencia.** LEEME.md · Procedencia.csv · Origen-R3-100.csv · Transiciones.csv.

**Siguiente verificación.** Mantener los antecedentes separados. Revisar el alcance de RN50 y RN28 dentro de las propias reglas vigentes. Ver N01.

## Once hallazgos adicionales

Se identificaron seis P1 y cinco P2. No se detectó un P0 nuevo. S05 se registra una vez como cierre parcial y queda fuera de estos once. La procedencia identifica antecedentes cuando hay evidencia, sin atribuir todas las diferencias al cambio de versión.

### N01 · P1 · Controles obligatorios rotulados como postergados

**Contradicción de alcance** · Heredada y ampliada · ET, E06, E01 · B13, B17, B57, B59, B61

RN50 figura como Postergada y Sin ejecución, pero obliga a verificar B94, B60b, D08, D12, D10 y D17. B59 y B61 la incluyen en sus comprobaciones. RN28 también mezcla la postergación del CRM con la custodia obligatoria de muestras.

Un listado filtrado por reglas activas pierde condiciones de inicio y de protección de datos que sí exige el plan.

**Cambio propuesto.** Separar el control manual del piloto de la fase de producción D18. Distinguir en RN28 la protección actual de los datos del futuro CRM. Preservar la numeración de origen.

**Comprobación de cierre.** Filtrar por controles vigentes. Deben quedar visibles el tratamiento de muestras y las dos conformidades. Sin una de ellas B61 no permite B63. D18 y CRM quedan fuera.

**Responsable propuesto.** Producto y QA.

**Fuentes.** Reglas-50 RN28/RN50 · Reglas.md · ET.md · Backlog-14 B17/B59/B61 · D06/D17.

### N02 · P1 · PR22 intenta mostrar una oferta ya publicada

**Prueba con origen incompatible** · Heredada · E02, ET · B29, B32, B78

PR22 exige 503 al mostrar con el lote de ZEN ilegible. Su único estado inicial es Publicada. Transiciones sólo permite mostrar desde Oculta. Indicar casos independientes no modifica ese origen.

Una implementación puede rechazar por estado sin ejercer la falla de ZEN. El resultado no prueba el comportamiento buscado.

**Cambio propuesto.** Preparar tres ofertas equivalentes, una Oculta para mostrar y dos Publicadas sin reserva para ocultar y retirar. Agregar protección de ubicación como cuarto control.

**Comprobación de cierre.** Con versión y permisos válidos, mostrar devuelve 503 y conserva Oculta. Ocultar, proteger y retirar completan sus cambios sin consultar el motor. Registrar estado antes y después.

**Responsable propuesto.** QA y responsable de API.

**Fuentes.** Aceptacion-43 PR22 · Transiciones E02 · Matriz-80 E02_13 · RN15 · B32/B78.

### N03 · P1 · La recuperación tras habilitar no tiene transición

**Vacío de estados** · Máquina heredada, contrato revisado · E04, E02, E07 · B37, B38

RN23 y E04_05 obligan a releer y caducar ante cambios. Preparacion exige texto y url si está Habilitada. La máquina sólo permite caducar desde Preparada. PR10 cambia la oferta antes de copiar.

Tras habilitar y luego revocar o cambiar el precio, dos equipos pueden responder de modo distinto al recuperar la preparación. No se observó una fuga real.

**Cambio propuesto.** Definir Habilitada a Caducada en la fuente de estados, o especificar una proyección caducada sin mutar el historial. Fijar respuesta para repetición idempotente tras perder vigencia.

**Comprobación de cierre.** Preparar, habilitar, cambiar precio y recuperar. Repetir con permiso revocado y vencimiento. E04_05 nunca devuelve texto ni URL obsoletos. Una copia que ya salió no puede recuperarse.

**Responsable propuesto.** Responsables de E04 y QA.

**Fuentes.** Transiciones E04 · RN22/RN23 · E04_05/06 · Preparacion · PR10/AC7 · B38.

#### Recuperación y caducidad en E04

Los enlaces continuos resumen Transiciones E04 y las reglas de respuesta de E04_05. La línea discontinua marca la decisión que falta documentar. No representa un cambio ya aprobado. [Fuente editable](diagramas/Caducidad.mmd) · [Vista SVG](diagramas/Caducidad.svg)

```mermaid
flowchart TD
    P["Preparada"] -->|copiar y revalidar| H["Habilitada"]
    P -->|cancelar| C["Cancelada"]
    P -->|cambio o vencimiento| V["Caducada"]
    H -.->|N03 · falta definir| V
    H -->|vigente según E04_05| T["Texto y URL"]
    V --> S["Sin texto ni URL"]
    C --> S
```

### N04 · P1 · Descartar una oferta sin revisión carece de contrato

**Vacío entre acción y persistencia** · Heredada, visible en AC9 · E02, E05 · B18, B29, B32

La matriz permite descartar un Borrador. CambioVisibilidad sólo admite ocultar, mostrar, retirar o proteger_ubicacion. Oferta puede omitir ambas revisiones. EventoEditorial y publicacion exigen revision_id. Q01–Q03 muestran el límite.

Tras E02_04 y antes de E02_08 no queda definido qué acción enviar ni cómo preservar el rastro sin inventar una revisión. No se afirma que toda baja falle.

**Cambio propuesto.** Explicitar si retirar desde Borrador equivale a descartar y qué hecho interno registra el caso sin revisión. Otra opción es exigir una revisión inicial y garantizarla al crear.

**Comprobación de cierre.** Crear, descartar antes de editar y repetir con una revisión. Conservar referencia y trazabilidad, sin publicación ni FK ficticia. Repetir con la misma clave sin duplicar el hecho.

**Responsable propuesto.** Producto, API y datos.

**Fuentes.** Matriz-comercial Borrador · Transiciones E02 · E02_04/13/14 · EventoEditorial · Diccionario publicacion.revision_id · AC9.

### N05 · P1 · Precio por hectárea sin superficie ofrecida

**Decisión funcional incompleta** · Combinación admitida en S2 · E02, E04 · B20, B28, B34, B90

Q10 es una casa con 50 m² cubiertos, precio por ha y sin ofrecida_m2. Ficha la admite. RN08 sólo pide cubierta para casa. RN32 necesita la superficie ofrecida para el total. No se define si esta base está permitida por tipo.

La publicación puede parecer elegible sin que exista un total comparable. No corresponde multiplicar por la superficie cubierta ni por el terreno.

**Cambio propuesto.** Validar en D04 si la base ha se permite para casa. Si se admite, exigir superficie ofrecida confirmada y explicitar qué ocurre con max_total. Si se excluye, bloquear su difusión.

**Comprobación de cierre.** Probar guardar, previa, envío y búsqueda de la misma casa con y sin superficie ofrecida. Mapa y lista deben coincidir. Dejar evidencia de la opción aprobada por Romero.

**Responsable propuesto.** Producto con Romero y backend.

**Fuentes.** RN08/RN30/RN32 · E02.md · E04.md · Ficha/Monto · D04-01/02/04/05 · PR11/24.

### N06 · P1 · El registro no acredita el período de B63

**Evidencia incompleta** · Criterio heredado, libro S2 · E04, E08, ET · B61, B63, B64

B63 exige inicio y fin por intento. Intentos tiene segundos y referencia, pero carece de día, inicio y fin. Tarifas C16 es un agregado manual. Con 10,5 el libro permite evaluar. X44 permite dos referencias de par iguales salvo un espacio final.

Sin anexos verificables no se reconstruye la duración ni se acreditan diez días hábiles completos. Una referencia podría apuntar a esa evidencia, pero el formato mínimo no se exige.

**Cambio propuesto.** Registrar día hábil, inicio y fin o exigir una bitácora externa con esas columnas por código, ronda y método. Conciliar segundos, fechas y días completos. Normalizar códigos de evidencia.

**Comprobación de cierre.** Con sólo nueve días documentados y C16 en diez, impedir cierre favorable. Validar repetición y sustitución conservando el historial. Rechazar duplicados tras recortar espacios.

**Responsable propuesto.** Producto y coordinación del piloto.

**Fuentes.** Backlog-14 B63 · RN01/RN02 · Plan.md pasos 1–5 · Intentos B:N · Casos S · Tarifas C16 · X19/20/44.

### N07 · P2 · Falta preparar dos revisiones en R07

**Dependencia de prueba** · Ampliación S2 de PR36 · E07, E02 · B12, B26, B86, B88

PR36 exige vincular dos revisiones de una oferta en R07. El índice parcial sólo permite una en borrador o revisión. Resolver la primera con E02_12 llega en R08. El diccionario llama de origen también a foto_revision.revision_id.

Desde una base vacía y con las rutas listadas no se explica cómo obtener ese segundo estado. Un conjunto previamente preparado sería válido.

**Cambio propuesto.** Precargar una revisión histórica y un borrador válido, o diferir la segunda asociación al integrar R08. Distinguir origen inmutable de archivo y revisión asociada de foto_revision.

**Comprobación de cierre.** Documentar datos iniciales. Reutilizar una copia en dos revisiones, impedir otro negocio y revocar ambas asociaciones. PR39 verifica las rutas públicas en R09.

**Responsable propuesto.** QA, datos y E07.

**Fuentes.** PR36/39 · Transiciones E02R · Modelo-Coevo.dbml índice de revision · E02_08/12 · Diccionario archivo y foto_revision.

### N08 · P2 · Error de formato o de permiso en ubicación

**Precedencia sin precisar** · Redacción S2 · E03, ET · B22, B23, B29

E03_02 anuncia 422 para precisión exacta sin permiso confirmado. Lugar ya invalida exacta con confirmar_entrada falso. Las reglas comunes prescriben 400 para cuerpo inválido. Q12 falla por esquema y Q13 admite entrada confirmada sin permitir navegación.

La expresión permiso confirmado puede referirse al punto, al permiso de difusión o a la navegación. Un mismo caso de QA puede esperar códigos distintos.

**Cambio propuesto.** Separar formato inválido, actor sin permiso, permiso de difusión ausente y navegación desactivada. Acordar cuándo es válida la precisión exacta sin indicaciones.

**Comprobación de cierre.** Fijar una tabla por cuerpo, rol y permiso con 400, 403, 422 o éxito justificado. Comprobar que sin permitir_llegada no hay navegación. Agregar los ejemplos al contrato.

**Responsable propuesto.** API, E03 y QA.

**Fuentes.** api/Contratos.md reglas comunes · E03_02 · Lugar · RN10/12/38 · Q12/13.

### N09 · P2 · R09 no enumera todas las evidencias públicas

**Trazabilidad de aceptación** · Seguimiento S2 incompleto · E02, E04, E05 · B30, B31, B33, B89

R09 y B89 citan PR03/04/14/39 para cerrar la parte pública. PR04 comprueba ocultación con 404. El 410 por retiro está en PR40, fuera de esa lista. B30 y B31 todavía hablan de enlaces en R08, antes de E04_02.

Los casos existen. Quien siga sólo el criterio resumido puede cerrar sin referenciar la prueba correcta de retiro o intentar abrir un enlace un sprint antes.

**Cambio propuesto.** Añadir PR40 a B89 y al criterio de R09. Declarar proyección interna para B30/B31 y referenciar en R09 los estados reservado, cerrado y nueva referencia.

**Comprobación de cierre.** Retirar una de dos ofertas homónimas. Exigir 410 en A y contenido vigente en B. Repetir con 404 oculta y antecedente mínimo tras reserva y cierre. Adjuntar evidencia en B57.

**Responsable propuesto.** QA y planificación.

**Fuentes.** Calendario-14 R09 · B30/31/33/89 · PR04/40 · E04_02 · RN16/21.

### N10 · P2 · Falta el cambio de perfil en la máquina

**Diferencia de representación** · Tabla de acciones S2 · E01 · B13, B16, B17

El contrato funcional permite Activa a Activa con accion perfil y exige proteger al último R. CambiarMiembro admite el verbo. Transiciones y E01.mmd no incluyen ese arco aunque otras máquinas sí muestran acciones sin cambio de estado.

Si se generan pruebas a partir del diagrama, se omite el cambio de perfil. Los verbos activar y revocar de S16 sí concuerdan.

**Cambio propuesto.** Incluir el bucle en la fuente única y regenerar el gráfico o identificar explícitamente las operaciones sin transición y su matriz de permisos.

**Comprobación de cierre.** Probar cambio válido, falta de perfil, versión vieja y degradación concurrente del último responsable. Conservar al menos un R activo.

**Responsable propuesto.** Responsable de E01 y QA.

**Fuentes.** E01.md tabla de acciones · E01_13 · CambiarMiembro · Transiciones E01 · AC5/PR02.

### N11 · P2 · AC3 no demuestra los controles que se le atribuyen

**Evidencia mal referenciada** · Resolución S2 · E09, ET, E04 · B60b, B61, B63, B64

Resolucion-20 asigna AC3 a S06 y S08. AC3 prueba once referencias, dos canales y retorno manual. No mide doce pares ni capacidad diaria. De modo análogo, PR46 aporta recuperación a S05, sin probar las firmas.

La matriz de cierre conduce a pruebas de producto ajenas a parte del hallazgo. La evidencia complementaria existe en Agenda y Simulaciones.

**Cambio propuesto.** Vincular S06 con los ensayos del libro, S08 con Agenda y disponibilidad ratificada, y S05 con los ensayos de candidata. Mantener AC3 y PR46 como evidencia parcial.

**Comprobación de cierre.** Desde cada hallazgo llegar al control específico con su resultado y versión. Un AC3 superado no debe completar D10 ni reservar recursos.

**Responsable propuesto.** QA y coordinación.

**Fuentes.** Resolucion-20 S05/06/08 · AC3/PR46 · control/Agenda.csv · control/Simulaciones.csv.

## Reproducción de S05

1. En una copia de ensayo, mantener los datos de referencia. Usar V7, diez días, compromiso y acta comercial, sin incidentes. Simular aceptaciones, acuerdos y pruebas con evidencia, incluidas B63 y las 18 comprobaciones. Asignar A1 y B1. Usar Acta9 y Acta10 como referencias de lotes, Acta13 para B59 y Tarifas C21, Acta15 y Acta16 para las dos conformidades.

2. Cargar C01 a C12 con referencias distintas. En los impares comenzar con planilla y en los pares con Coevo. Cada método tiene una ronda correcta, 100 s y 3 min frente a 70 s y 2 min, sin errores ni incidentes. El resultado sintético es una reducción del 30 % y 12 minutos ahorrados.

3. Cambiar sólo Candidata E9 de A1 a A2. X42 exige evidencia. Cambiar también RN08 I7:I15 a A2, manteniendo las referencias, resultados, versión y firmas anteriores. X43 vuelve a Evaluar con Romero. Vaciar D9 lo frena en X50.

4. Volver a la base favorable. Duplicar exactamente Acta15 en D16 bloquea en X21. Añadir un espacio al final en D16 permite avanzar en X31. La misma diferencia aparece en Casos S7:S8 con X30 y X44.

5. Usar una referencia de aprobación que identifique de forma independiente el lote realmente aceptado en cada agencia. Si cambia, exigir evidencias nuevas. Recortar espacios y rechazar duplicados. Verificar a mano vigencia, contenido y autoridad. C15 y C24 son orientativos.

[50 simulaciones del libro](evidencia/Libro-50.csv). X04–X39 son variantes independientes sobre X03. X40 suma una repetición y X41 continúa desde esa prueba. X42–X50 parten de una importación nueva. X49 comprueba el momento previo a resolver B64.

## Comprobaciones complementarias

Estos puntos refuerzan la validación en dominio. No se cuentan como cuatro defectos adicionales.

| Punto | Interpretación |
| --- | --- |
| C01 · Previa | Q05 acepta faltantes vacíos sin ficha. S07 sí prohíbe ficha cuando hay faltantes. Definir si una previa válida debe incluirla siempre, incluso para una oferta no disponible. |
| C02 · Proyección | Q07 y Q08 admiten 31 imágenes o 13 destacados en Ficha aunque Edicion los limita. Q09 admite USD 1 de total en un campo de 50 ha a USD 2.000/ha. Verificar topes y cálculo en backend, con pruebas de respuesta. |
| C03 · Salida ZEN | Salida.json acepta COMPLETAR con cubierta_m2 y fraccion_confirmada juntas. Ningún tipo usa ambos. El modelo no produjo esa mezcla. Inyectarla en el adaptador y exigir el rechazo de salida incoherente previsto en Publicacion.md. |
| C04 · Revisión humana | X18 admite el texto observado COMPLETAR en Z01 cuando el revisor señala Conforme. X15–X17 cambian rótulos fijos fuera del uso prescrito. Protegerlos y comprobar contenido y autoría antes de firmar. |

## Módulos y arquitectura

Se conserva el perfil R3. NGINX separa web y API en Docker. Clerk identifica, la API comprueba agencia y permisos, PostgreSQL con PostGIS conserva el estado, y el trabajador opera sobre objetos privados y tareas persistidas. RN08 es la única decisión activa de ZEN. Redis B100/B101 sigue siendo opcional. La pérdida de nodo PR48 queda fuera del piloto.

| Área | Módulo | Revisión | Referencias |
| --- | --- | --- | --- |
| E01 | Agencias y permisos | Activación, revocación y protección del último R son coherentes. Añadir perfil al mapa y separar controles de custodia. | N01, N10 |
| E02 | Inventario y publicación | Seis tipos y tres difundibles. Faltan precisar el descarte, el origen de PR22 y el tratamiento del precio por ha. | N02, N04, N05 |
| E03 | Ubicación y lotes | La barrera permite cortar la exposición sin ZEN. Acordar prioridad entre validación estructural y permiso de acceso. | N08 |
| E04 | Catálogo y respuesta | La copia exige datos vigentes. Resolver caducidad posterior, filtros de precio y evidencia de tiempo y enlaces. | N03, N05, N06, N09 |
| E05 | Disponibilidad | Reserva, liberación y cierre están delimitados. Falta enlazar descarte temprano y prueba pública de estados. | N04, N09 |
| E06 | Seguimiento | Sin rutas activas, contactos ni avisos. Distinguir esta exclusión de la protección vigente de las muestras. | N01 |
| E07 | Fotos privadas | Existe baja en curso y revisión de origen. Aclarar el segundo vínculo y su efecto tras habilitar una salida. | N03, N07 |
| E08 | Panel | Se difiere el panel. Registro técnico interno y medición externa son distintos. Completar trazabilidad de tiempos. | N06 |
| E09 | Portales y retorno | Operación manual sobre once referencias y dos canales. AC3 sólo evidencia el proceso de retorno. | N11 |
| ET | Servicios | Mantener límites de agencia, recuperación, control de candidata y separación de producción. Preparar pruebas y evidencias. | S05, N01, N02, N06, N08, N11 |

## Presupuesto y sprints

El total coincide con 966 h de desarrollo a USD 35, 329 h de QA a USD 20 y 219 h de producto a USD 25. Equipo USD 45.865 más 13 períodos de entorno a USD 57,23. Total USD 46.608,99. Es el presupuesto documental de S2. No incluye una estimación nueva de las correcciones de esta revisión.

La capacidad máxima por sprint es 80/28/20 h. R05 consume el 100 % de desarrollo. R04 y R13 requieren bloques de diez días sin demoras. B57 reserva siete horas de QA para regresión. Confirmar automatización y duración real. B64 está presupuestado en USD 510 después del décimo día y puede desplazar el cierre más allá de la semana 28.

| Sprint | Objetivo | Dev / QA / P | Horas | USD | N por tareas |
| --- | --- | --- | --- | --- | --- |
| R01 | Cartera, precio y acceso | 70 / 22 / 20 | 112 | 3.390,00 | — |
| R02 | Cerrar críticos y preparar base | 66 / 22 / 13 | 101 | 3.132,23 | N07 |
| R03 | API, roles, CI/CD y trazas | 76 / 26 / 18 | 120 | 3.687,23 | N01, N10 |
| R04 | Clerk, aislamiento y alta | 76 / 25 / 16 | 117 | 3.617,23 | N01, N04, N10 |
| R05 | Precio, edición, mapa y lotes | 80 / 27 / 19 | 126 | 3.872,23 | N05, N08 |
| R06 | ZEN y cola transaccional | 74 / 25 / 15 | 114 | 3.522,23 | N02 |
| R07 | Objetos y fotos privadas | 72 / 23 / 11 | 106 | 3.312,23 | N07 |
| R08 | Revisión y disponibilidad | 74 / 25 / 20 | 119 | 3.647,23 | N02, N04, N05, N08, N09 |
| R09 | Catálogo y QR por referencia | 70 / 24 / 14 | 108 | 3.337,23 | N05, N09 |
| R10 | PostGIS, cupos y respuesta | 74 / 24 / 13 | 111 | 3.452,23 | N03, N05 |
| R11 | Prueba comercial y restauración | 70 / 24 / 16 | 110 | 3.387,23 | — |
| R12 | Fallas, alertas y recuperación | 72 / 26 / 13 | 111 | 3.422,23 | — |
| R13 | Transición, regresión y permiso | 72 / 25 / 19 | 116 | 3.552,23 | N01, N06, N11 |
| R14 | Prueba con Romero | 20 / 11 / 12 | 43 | 1.277,23 | N06, N11 |

Los hallazgos se ubican por tareas relacionadas, sin asignar horas nuevas. Una fila sin N sigue sujeta a las pruebas de producto y las decisiones del piloto.

## Orden propuesto

| Paso | IDs | Equipo sugerido | Condición de salida |
| --- | --- | --- | --- |
| 1. Evidencia de salida | S05, N01 y N11 | Producto y QA | Fijar controles vigentes y la combinación candidata, lotes y actas. Repetir X31, X41–X43 y X50. Bloquear cambios sin aceptación. |
| 2. Estados y API | N02, N03, N04, N08 y N10 | API, datos y QA | Acordar estados y errores, revisar OpenAPI y regenerar diagramas. Ejecutar PR22, PR10 ampliada, AC9 y AC5 con orígenes válidos. |
| 3. Validar con Romero | N05 y N06 | Producto y Romero | Documentar en D04 qué bases admite cada tipo y en D10 la bitácora, los días y las sustituciones. No interpretar las propuestas como respuesta. |
| 4. Completar integración | N07 y N09 | QA y planificación | Preparar revisiones para R07 y R08. En R09 comprobar descargas y enlaces con 404, 410 y antecedente mínimo. Repetir en B57. |
| 5. Decidir el inicio | B94, B60b, B57, B59, D17 y B61 | Responsables de ambas partes | Medir D02 y D08, acreditar D12 y D10, verificar regreso manual y misma versión, obtener ambas firmas. B61 verifica el permiso antes de B63. |

## Evidencia y límites

[Índice de 327 referencias para los 31 hallazgos](evidencia/Fuentes-31.csv). Indica la línea de inicio o la celda en S2. Las filas de resolución y sus citas reflejan lo declarado en S2, que debe contrastarse con las observaciones de auditoría.

La columna Tareas relacionadas propuestas de Reglas-50 contiene 264 pares. Los 208 de Reglas que comprobar en Backlog-14 están incluidos. Los 56 restantes son relaciones de contexto o pendientes de clasificar. No se presumió que todos deban convertirse en criterios de aceptación.

Las referencias abreviadas de esta auditoría se resuelven en el paquete Especificacion-MVP-R14-S2. Las siglas identifican las filas de trazabilidad, los módulos, los componentes de api/openapi.json y los registros del diccionario. El CSV de las 20 correcciones reproduce los criterios de cierre originales. Las filas de origen incluyen la cabecera.

SHA-256 del ZIP fuente Coevo-Piloto-R14-S2.zip  f0483913bce378cbc6ec364d1faf9a97258e4b5a45256a1236259fefff9b462a

- [Casos-43.csv](evidencia/Casos-43.csv)

- [Contrato-20.json](evidencia/Contrato-20.json)

- [Fuentes-31.csv](evidencia/Fuentes-31.csv)

- [Inventario-97.csv](evidencia/Inventario-97.csv)

- [Libro-50.csv](evidencia/Libro-50.csv)

- [Operaciones-80.csv](evidencia/Operaciones-80.csv)

- [Reglas-tareas-264.csv](evidencia/Reglas-tareas-264.csv)

- [RN08-local.json](evidencia/RN08-local.json)

- [Trabajo-67.csv](evidencia/Trabajo-67.csv)
