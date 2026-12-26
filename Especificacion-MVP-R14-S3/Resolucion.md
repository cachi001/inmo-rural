# Resolución de auditoría · R14-S3

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

La aceptación de D01, D02, D03, D04, D05, D06, D07, D08, D10, D12 y D17 permanece pendiente. Los cierres de esta edición son de diseño y de pruebas locales del material entregado.

[Registro de S3](trazabilidad/Cierre-12.csv) · [20 hallazgos de S1](trazabilidad/Resolucion-20.csv) · [Evidencia por tipo](control/Evidencias.csv) · [Libro y protocolo](Control.md)

## S05 · P1 · Evidencia de versión y lotes

**Problema detectado.** En S2, cambiar el lote declarado junto con las nueve observaciones de una agencia devolvía la señal favorable aun conservando las actas anteriores. Dos referencias con espacio final podían parecer distintas.

**Resolución.** En una copia por candidata, registrar en Actas las referencias externas de D12 A y B, B59, D17 Romero y D17 titular con la versión y los lotes que cada acta acepta. Comparar contra Candidata y las 18 observaciones de RN08. Las referencias de las dos firmas deben ser distintas tras normalizar. Un cambio de versión o lote exige nueva copia, repetir evidencia y renovar actas antes de B61. El libro orienta la revisión humana.

**Prueba de cierre.** Cambiar lote A tanto en la asignación como en resultados. Sin actas nuevas C15 queda pendiente. Bloquear dos firmas equivalentes, V8 con V7 y B94 bloqueado.

- Referencias de prueba y control · X04–X10, X31, X41–X44, X50, X51–X54 · PR46 sólo recuperación
- Tareas · B57, B59, B61, B94 · R12, R13
- Reglas · RN47, RN48, RN50
- Responsable propuesto · Producto, QA y titular

## N01 · P1 · Custodia y autorización vigentes

**Problema detectado.** RN50 figura como Postergada y Sin ejecución, pero obliga a verificar B94, B60b, D08, D12, D10 y D17. B59 y B61 la incluyen en sus comprobaciones. RN28 también mezcla la postergación del CRM con la custodia obligatoria de muestras.

**Resolución.** RN28 y RN50 son controles manuales vigentes del piloto. RN28 exige custodio, acceso por función y retiro documentado de muestras anónimas. RN50 exige la misma candidata y actas vigentes hasta B61. Sólo el CRM B44 y la habilitación de tráfico D18 se mantienen diferidos en estas dos reglas.

**Prueba de cierre.** Filtrar reglas Manual. Ver RN28 y RN50. Sin custodio no aceptar B17. Sin segundo firmante no aceptar B61.

- Referencias de prueba y control · Filtro de reglas y X06–X07
- Tareas · B13, B17, B57, B59, B61 · R03, R04, R13
- Reglas · RN28, RN50
- Responsable propuesto · Producto y QA

## N02 · P1 · Origen correcto ante caída de ZEN

**Problema detectado.** PR22 exige 503 al mostrar con el lote de ZEN ilegible. Su único estado inicial es Publicada. Transiciones sólo permite mostrar desde Oculta. Indicar casos independientes no modifica ese origen.

**Resolución.** En PR22 usar cuatro ofertas independientes de tipo admitido, con versión vigente, sin reserva, con R habilitado y sin barrera previa. Una oculta para mostrar y tres publicadas para ocultar, retirar y proteger ubicación. Con lote ilegible sólo mostrar consulta RN08 y devuelve 503 sin cambio. Las otras tres devuelven 200 y quedan oculta, retirada y oculta con barrera.

**Prueba de cierre.** Comprobar los cuatro estados iniciales, códigos 503 y 200, estados finales y llamadas al motor.

- Referencias de prueba y control · PR22
- Tareas · B29, B32, B78 · R06, R08
- Reglas · RN08, RN15
- Responsable propuesto · QA y responsable de API

## N03 · P1 · Caducidad después de copiar

**Problema detectado.** RN23 y E04_05 obligan a releer y caducar ante cambios. Preparacion exige texto y url si está Habilitada. La máquina sólo permite caducar desde Preparada. PR10 cambia la oferta antes de copiar.

**Resolución.** Una preparación habilitada caduca ante vencimiento o pérdida de vigencia por versión, disponibilidad, precisión o derechos. E04_05 autorizado devuelve 200 con estado caducada sin texto ni url. El GET proyecta ese estado sin escribir. La mutación invalidante registra la caducidad y aumenta versión cuando corresponde. E04_06 no reproduce una copia vencida ni al reintentar la misma clave. Requiere nueva preparación. Una copia local anterior no puede retirarse.

**Prueba de cierre.** Después de habilitar cambiar precio, revocar, reservar o vencer. Releer y reintentar sin contenido previo.

- Referencias de prueba y control · PR10, AC7, T-S3-04/05
- Tareas · B37, B38 · R10
- Reglas · RN01, RN22, RN23, RN24
- Responsable propuesto · Responsables de E04 y QA

## N04 · P1 · Descarte sin revisión ficticia

**Problema detectado.** La matriz permite descartar un Borrador. CambioVisibilidad sólo admite ocultar, mostrar, retirar o proteger_ubicacion. Oferta puede omitir ambas revisiones. EventoEditorial y publicacion exigen revision_id. Q01–Q03 muestran el límite.

**Resolución.** Descartar significa E02_13 con accion retirar y motivo desde Borrador disponible. Sólo R, con versión y clave. Puede no existir revisión. Cambiar a Retirada y conservar referencia, comando y actividad de oferta descartada en una transacción. Sin revisión no insertar publicacion ni simular una FK. Si hay borrador, conservarlo inmutable y registrar retirar con su ID. Con revisión enviada, resolverla antes o devolver 422. Repetir la misma intención no duplica el hecho. La referencia retirada responde 410 neutro.

**Prueba de cierre.** Descartar antes de E02_08 y con borrador. Verificar una actividad por comando, historial y referencia ocupada.

- Referencias de prueba y control · AC9, PR40, T-S3-06/07
- Tareas · B18, B29, B32 · R04, R08
- Reglas · RN13, RN15, RN25, RN42
- Responsable propuesto · Producto, API y datos

## N05 · P1 · Base monetaria de casa

**Problema detectado.** Q10 es una casa con 50 m² cubiertos, precio por ha y sin ofrecida_m2. Ficha la admite. RN08 sólo pide cubierta para casa. RN32 necesita la superficie ofrecida para el total. No se define si esta base está permitida por tipo.

**Resolución.** Supuesto D04 pendiente. En casa admitir total informado o consulta expresa. Con base ha, aun con ofrecida_m2, conservar borrador y devolver previa con base_no_admitida sin ficha. Enviar, aprobar o mostrar falla con 422. Campo y lote pueden usar ha con ofrecida confirmada. El backend calcula, sin sustituir cubierta ni terreno. max_ha excluye casas y bases no comparables, max_total compara importes conocidos. Mapa y lista comparten resultado.

**Prueba de cierre.** Probar una casa con y sin ofrecida. Excluir ha. Comparar total y consulta en ambos recorridos. Ratificar D04.

- Referencias de prueba y control · PR11, PR24, PR21, T-S3-01/02/03
- Tareas · B20, B28, B34, B90 · R05, R08, R09, R10
- Reglas · RN08, RN19, RN30, RN32
- Responsable propuesto · Producto con Romero y backend

## N06 · P1 · Cronometraje y jornadas

**Problema detectado.** B63 exige inicio y fin por intento. Intentos tiene segundos y referencia, pero carece de día, inicio y fin. Tarifas C16 es un agregado manual. Con 10,5 el libro permite evaluar. X44 permite dos referencias de par iguales salvo un espacio final.

**Resolución.** Supuesto D10 pendiente. Completar diez días hábiles distintos y verificados, con fecha y evidencia diaria. Registrar inicio y fin de cada intento, método, ronda, acierto, errores, segundos, minutos de ambos equipos y motivo si se repite o sustituye. Conciliar duración y jornada. Repetir ambos métodos, conservar errores y esfuerzo. Referencias de par únicas tras normalización. Un agregado manual sin fechas no acredita la muestra.

**Prueba de cierre.** Con nueve días aunque se declaren diez, impedir recomendación favorable. Repetir, sustituir y preservar el historial. Ratificar D10.

- Referencias de prueba y control · X11–X22, X44, X55–X57
- Tareas · B61, B63, B64 · R13, R14
- Reglas · RN01, RN02, RN03, RN47
- Responsable propuesto · Producto y coordinación del piloto

## N07 · P2 · Preparación de dos revisiones

**Problema detectado.** PR36 exige vincular dos revisiones de una oferta en R07. El índice parcial sólo permite una en borrador o revisión. Resolver la primera con E02_12 llega en R08. El diccionario llama de origen también a foto_revision.revision_id.

**Resolución.** PR36 usa en R07 datos sintéticos precargados en B12 con una revisión histórica aprobada y un solo borrador de la misma oferta. La foto histórica ya autorizada se asocia al borrador, sin alterar la histórica. Probar la carga nueva en el borrador por separado. En R08 completar el ciclo real de aprobación y copia por E02_12 y E02_08. En R09 comprobar PR39. El origen de archivo es inmutable y foto_revision identifica cada destino.

**Prueba de cierre.** Comprobar una revisión abierta como máximo, una copia, dos vínculos, un rechazo cruzado y baja en ambos destinos.

- Referencias de prueba y control · PR36, PR39, AC8, PR21
- Tareas · B12, B26, B28, B86, B88 · R02, R07, R08
- Reglas · RN14, RN49
- Responsable propuesto · QA, datos y E07

## N08 · P2 · Prioridad de errores de ubicación

**Problema detectado.** E03_02 anuncia 422 para precisión exacta sin permiso confirmado. Lugar ya invalida exacta con confirmar_entrada falso. Las reglas comunes prescriben 400 para cuerpo inválido. Q12 falla por esquema y Q13 admite entrada confirmada sin permitir navegación.

**Resolución.** E03_02 verifica identidad y agencia antes del cuerpo. En un contexto autorizado para acceder, 400 si el cuerpo es inválido, 403 si O o S intenta confirmar o habilitar llegada con cuerpo válido y 422 para punto público derivado del privado o falta de permiso exacto de dominio con cuerpo válido de R. Exacta confirmada por R sin navegación admite 200 con permiso y permitir_llegada falso. Nunca proyectar llegada en ese caso.

**Prueba de cierre.** Ejecutar la matriz de rol, forma y permiso de E03_02. Sin permiso de navegación no devolver llegada.

- Referencias de prueba y control · PR08, PR23, T-S3-08/09
- Tareas · B22, B23, B29 · R05, R08
- Reglas · RN10, RN12, RN38
- Responsable propuesto · API, E03 y QA

## N09 · P2 · Evidencia de enlaces públicos

**Problema detectado.** R09 y B89 citan PR03/04/14/39 para cerrar la parte pública. PR04 comprueba ocultación con 404. El 410 por retiro está en PR40, fuera de esa lista. B30 y B31 todavía hablan de enlaces en R08, antes de E04_02.

**Resolución.** En R08 B30 y B31 comprueban proyecciones internas. En R09 B33 y B89 ejecutan PR03, PR04, PR08, PR14, PR39 y PR40. Comprobar 404 oculta, 410 retirada, estado mínimo al reservar o cerrar, referencia nueva sin redirección y descarga revocada. Repetir sobre la candidata en B57.

**Prueba de cierre.** Verificar 404, 410, estado mínimo, enlace nuevo y aislamiento en la candidata.

- Referencias de prueba y control · PR03, PR04, PR08, PR14, PR39, PR40
- Tareas · B30, B31, B33, B57, B89 · R08, R09, R13
- Reglas · RN16, RN21, RN25
- Responsable propuesto · QA y planificación

## N10 · P2 · Cambio de perfil activo

**Problema detectado.** El contrato funcional permite Activa a Activa con accion perfil y exige proteger al último R. CambiarMiembro admite el verbo. Transiciones y E01.mmd no incluyen ese arco aunque otras máquinas sí muestran acciones sin cambio de estado.

**Resolución.** E01_13 admite accion perfil de Activa a Activa por R, con perfil nuevo, motivo, clave y versión. Verificar el último responsable dentro de la transacción. Ausencia del perfil requerido da 400, versión obsoleta 409 y origen o degradación no permitidos 422. Los cambios rigen en la siguiente solicitud.

**Prueba de cierre.** Cambiar perfil, comprobar vigencia y conflicto. Dos degradaciones paralelas dejan al menos un R.

- Referencias de prueba y control · AC5, PR02, T-S3-10/11
- Tareas · B13, B16, B17 · R03, R04
- Reglas · RN05, RN06
- Responsable propuesto · Responsable de E01 y QA

## N11 · P2 · Evidencia adecuada a cada cierre

**Problema detectado.** Resolucion-20 asigna AC3 a S06 y S08. AC3 prueba once referencias, dos canales y retorno manual. No mide doce pares ni capacidad diaria. De modo análogo, PR46 aporta recuperación a S05, sin probar las firmas.

**Resolución.** AC3 verifica once referencias, dos canales y retorno manual. PR46 acredita recuperación. S05 se comprueba en Actas y Simulaciones. S06 se prueba con Jornadas, Intentos y Casos. S08 requiere Agenda y disponibilidad humana ratificada. Una evidencia parcial no acredita los demás controles.

**Prueba de cierre.** Desde cada fila llegar a la evidencia específica. Un AC3 favorable no confirma D10 ni reserva agenda.

- Referencias de prueba y control · S05, S06 y S08 · Evidencias.csv
- Tareas · B57, B60b, B61, B63, B64 · R13, R14
- Reglas · RN02, RN43, RN48, RN50
- Responsable propuesto · QA y coordinación

## Continuidad de los veinte hallazgos originales

| ID | Prioridad | Medida vigente | Evidencia aplicable |
| --- | --- | --- | --- |
| S01 | P0 | Revocar también en Pendiente. El intento tardío no habilita ninguna descarga. | PR39, AC8 |
| S02 | P0 | Exigir X-Revision-Id en la carga y verificar la relación compuesta de origen y el alcance de las revocaciones. | PR36, AC8 |
| S03 | P0 | Ejecutar RN08-S2.1 con hechos mínimos y lista completa de faltantes. Comparar agencia, versión y servicio. | PR21, PR23, PR30, PR32 |
| S04 | P0 | Usar proteger_ubicacion sin ZEN. Registrar barrera y rechazar cualquier reapertura de la revisión previa. | PR08, AC7, PR46 |
| S05 | P1 | Exigir 65 tareas previas, cotejar versión y ambos lotes con actas independientes y normalizar referencias D17. Ante cambio repetir regresión, aceptación y firmas. | Actas y Simulaciones X04–X10, X31, X41–X44, X50–X54. PR46 sólo recuperación |
| S06 | P1 | Consolidar intentos y contrastar códigos, tipo, orden, evidencia y tiempos positivos. Probar duplicados y registros ausentes en Control. | Jornadas, Intentos, Casos y Simulaciones X11–X22, X44, X55–X57 |
| S07 | P1 | Prohibir ficha si hay faltantes y exigir superficie según tipo. Un 422 no rechaza editorialmente. | PR21 |
| S08 | P1 | Reservar dedicación por bloques en R04 y R13. Confirmar con D10 la ventana de cierre posterior al décimo día. | Agenda.csv y Disponibilidad.csv. Confirmar turnos efectivos y firmas |
| S09 | P1 | Exigir ficha D02 aprobada y alertas B92 antes de medir saturación. Registrar límites previstos y observados. | PR43, PR44, PR45 |
| S10 | P1 | Exigir texto y URL en toda preparación válida y contabilizar hasta habilitación vigente. | PR10, AC2 |
| S11 | P1 | Retirar saludo del cuerpo, rechazar campos adicionales y verificar ausencia en trazas. | AC2 |
| S12 | P1 | Distinguir alta privada, agrupador y tipos publicables. Probar los seis tipos y diferenciar 400, 422 y 503. | AC6 |
| S13 | P2 | Vincular explícitamente 49 operaciones con 43 casos. Verificar cada operación y los rechazos correspondientes. | PR34, AC4, AC5, AC6, AC7, AC8, AC9 |
| S14 | P2 | Aceptar por separado el adaptador temprano y el recorrido público integrado en R09. | PR03, PR04, PR08, PR14, PR39, PR40 |
| S15 | P2 | Agregar, corregir y conservar importes históricos. Verificar permisos y conflictos. | PR07 |
| S16 | P2 | Usar activar para reactivación y revocar para denegación. Probar orígenes permitidos y terminalidad. | PR02, AC5 |
| S17 | P2 | Filtrar con decimal exacto. Acordar desempate y tratamiento subcentavo. Probar unidades incompletas. | PR11, PR24 |
| S18 | P2 | Aplicar matriz de visibilidad y disponibilidad, incluso al retirar una reservada oculta. | PR05, AC9 |
| S19 | P2 | Revisar ID, sprint y tres esfuerzos contra la línea base. Repetir G7 vacía y C7 fuera del plan antes de reestimar. | Control |
| S20 | P2 | Separar procedencia R3, auditoría S1 y reglas S3. Verificar inventario y fuente única de transiciones. | Inventario |

Las ocho verificaciones de cartera incluidas en B09 son independientes de S01–S20 y N01–N11. En caso de diferencias prevalece la condición más restrictiva hasta conciliar el conjunto y repetir los controles.
