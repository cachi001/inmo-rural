# N06 y los diez hallazgos de la auditoría S4 · R14-S5

**Romero · Arquitectura R3 · Propuesta para validar.** Las once decisiones permanecen pendientes. Este documento no autoriza el piloto.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

N06 queda cerrado en las pruebas del libro de S5. Se corrigieron los diez hallazgos de la auditoría S4 en el diseño del piloto. La aceptación de producto, las once decisiones y el permiso de inicio permanecen pendientes.

[Cierre de los diez hallazgos](trazabilidad/Cierre-A10.csv) · [Verificación local](control/Verificacion-S5.csv) · [Comparación de los 153 escenarios](control/Comparacion-N06.csv) · [Controles de recuperación](control/Conciliacion-PR46.csv)

Los códigos S5-A01 a S5-A10 remiten a la auditoría de R14-S4 y a Cierre-A10.csv. En esa matriz y en la hoja Hallazgos se conserva el ID corto del informe. Los códigos A01 a A15 de Criterios-15.csv identifican criterios funcionales independientes. B57 exige ambos conjuntos según el alcance del piloto.

| ID | Prioridad | Trabajo | Sprint | Comprobación |
| --- | --- | --- | --- | --- |
| N06 | P1 | B57, B61, B63, B64 | R13, R14 | W18/19/34–38 y X44/55/57 |
| S5-A01 | P1 | B57, B59, B61, B63, B64 | R13, R14 | W20/28/33/39/41 y W44 |
| S5-A02 | P1 | B12, B21, B22, B23, B29, B32 | R02, R05, R08 | AC6 y PR23 |
| S5-A03 | P1 | B29, B32, B33, B38 | R08, R09, R10 | PR22, PR08, PR10 y AC9 |
| S5-A04 | P2 | B11, B30, B32, B94 | R03, R08, R12 | Z01–05, PR06, AC9 y PR46 |
| S5-A05 | P2 | B11, B14, B16, B33 | R03, R04, R09 | Z06–09, AC4 y PR03 |
| S5-A06 | P2 | B32, B94, B57 | R08, R12, R13 | PR08, AC9 y PR46 |
| S5-A07 | P2 | B33, B89, B38, B57 | R09, R10, R13 | PR08 en R09 y PR10 en R10 |
| S5-A08 | P2 | B37, B38, B57 | R10, R13 | Z12–14 y PR10 |
| S5-A09 | P3 | B17, B18, B32, B57 | R04, R08, R13 | AC9 y Participacion-43 |
| S5-A10 | P3 | B20, B29, B34, B90 | R05, R08, R09, R10 | Z15–18 y PR11 |

## N06 · P1 · Cronometraje y jornadas

**Producto y coordinación del piloto** · B57, B61, B63, B64 · RN02, RN47

Comparar claves normalizadas en Casos T y Jornadas J. Exigir contenido en Intentos K y en S al repetir. Conservar folios y cronología.

Registrar las referencias originales sin alterarlas. El libro compara una clave calculada en mayúsculas. Convierte tabulación, salto de línea, retorno, U+0085, U+00A0 y U+202F en espacios normales. Elimina U+200B, U+200C, U+200D, U+2060 y U+FEFF. Recorta los extremos y reduce espacios interiores consecutivos. No se alteran las fechas, los números de ronda ni los registros de origen.

Casos S conserva la referencia y T calcula la clave. P exige una sola ocurrencia entre T7:T18. Si dos claves coinciden se excluyen las dos filas hasta corregir la evidencia, sin decidir automáticamente cuál era la válida. En Jornadas, F es el folio, J la clave y H comprueba su unicidad en J7:J36. Una jornada duplicada o inválida impide evaluar. En Intentos, K requiere contenido y desde la segunda ronda S exige motivo en las dos filas. Una justificación puede repetirse. Se conserva la comparación de cada inicio contra todos los fines previos del mismo código.

Se exige clave no vacía. Para folios, si la normalización cambia la longitud, se pide revisar la entrada original. Un espacio interior no separable puede conservar la longitud y por eso la comparación se realiza sobre la clave, incluso en ese caso. Los controles no prueban equivalencia semántica de dos nombres de expediente. Una duda se concilia con la bitácora. Conservar la versión anterior y repetir ambos métodos cuando cambie la consigna. Un incidente crítico prevalece y detiene el ensayo.

**Comprobación local**  
El cálculo excluye las dos filas duplicadas en W34. W18, W19 y W35–38 bloquean la señal favorable.

**Condición de cierre en producto**  
Un duplicado normalizado o una evidencia vacía impide evaluar. Conservar los tiempos, errores y esfuerzos previos.

## S5-A01 · P1 · Una firma puede quedar sin folio legible

**Producto y QA** · B57, B59, B61, B63, B64 · RN47, RN50

Cotejar cinco actas por su clave normalizada en Actas I. Comparar las dos firmas D17 independientes con Candidata D15 y D16.

Transcribir los cinco folios de Actas F7:F11 desde los documentos externos, sin fórmulas que copien la declaración de Candidata. Actas I calcula las claves. G compara cada una con la referencia correspondiente de Candidata D9, D10, D13, D15 o D16 y exige unicidad entre las cinco. La versión y las asignaciones de lote deben concordar. D17 exige dos referencias independientes y significativas, de Romero y del titular del servicio. Conservar las verificaciones de D12, B59, B60b y D10. La misma sección del mismo documento no vale como dos firmas.

Ejemplo de ensayo. Si el segundo folio es Acta15 seguido de U+200B y el primero es Acta15, o si el segundo sólo contiene U+200B, C15 queda en Pendiente y C24 en Falta evidencia sobre el resto de la base válida. No iniciar B63. Antes de aceptar B61, cotejar identidad, facultad, fecha, versión, alcance, vigencia y lotes de cada acta. C15 sólo invita a revisar. B64 sigue siendo una decisión humana.

**Comprobación local**  
W20 y W33 dejan C15 pendiente y C24 en Falta evidencia. W44 sigue evaluable.

**Condición de cierre en producto**  
Folio vacío o repetido deja C15 pendiente y C24 sin recomendación favorable. Revisar autoridad, fecha y vigencia fuera del libro.

**Origen del hallazgo en S4**  
Control.md 9, 36–39 y 49. Candidata D15:D16, Actas F10:F11, Control C15/C24. W20, W28, W33, W39 y W41.

## S5-A02 · P1 · Falta una salida para un borrador con permiso

**Producto, API y datos** · B12, B21, B22, B23, B29, B32 · RN08, RN13, RN38, RN42

R usa reemplazar_borrador en E02_12 con motivo. Cerrar el borrador y abrir la sucesora en una transacción. Nueva ubicación sin permiso heredado.

El reemplazo resuelve un error en la revisión de trabajo de una oferta que debe conservarse. Puede existir o no una publicación anterior. E02_12 admite la acción reemplazar_borrador con revision_id y motivo significativo de tipo Texto. Sólo R habilitado. Exigir Idempotency-Key y X-Version-Esperada de la oferta. El identificador debe apuntar al borrador actual de esa misma oferta y agencia. No aplicar a una oferta retirada o cerrada. Una revisión enviada debe resolverse por su circuito de decisión.

En una transacción del primario bloquear la oferta, comprobar versión, cerrar primero v2 como reemplazada y registrar el motivo sólo en esa revisión. Abrir v3 con nuevo ID, número consecutivo y autor actual. Copiar el contenido editorial de v2 y recalcular pendientes. No copiar asociaciones de fotos, ubicación, entrada, contorno, permisos de precisión, autorización de difusión ni aprobaciones. Conservar los antecedentes de v2 inmutables e inelegibles. El nuevo estado de ubicación es Sin punto. Asociar de nuevo sólo fotos con derechos verificados. Nunca modificar el origen del archivo.

La misma transacción registra comando y una actividad revision_reemplazada que apunta a v2, incrementa Oferta.version una vez y devuelve 200 Oferta con revision_trabajo_id de v3. Mantener referencia, revision_publica_id, visibilidad, disponibilidad, preparación elegible y version_comercial. Sin evento de publicación, OP-D ni RN08. En fallo revertir ambas transiciones. Una repetición autorizada recupera el mismo resultado. Dos intenciones distintas con igual versión producen un éxito y un 409. Motivo ausente o blanco da 400, rol insuficiente con cuerpo válido 403, origen inválido 422 e incertidumbre esencial 503.

Ejemplo de AC6. v1 publicada permanece igual. En v2 falta superficie y el permiso corresponde a A. No se obliga a completar o enviar v2 para poder sustituirla. R la reemplaza, propone B en v3 y obtiene otro respaldo si requiere precisión exacta. Si el riesgo se refiere a la ubicación publicada, protegerla primero.

```mermaid
flowchart TD
  A["V1 publicada y V2 en borrador con permiso"] --> B["Riesgo en V1"]
  A --> C["Cambiar el acceso de V2"]
  B --> D["R protege ya, incluso con sucesora enviada"]
  C --> E["R pide reemplazo con motivo y versión"]
  D --> F["V1 oculta con barrera. Mantener la reserva"]
  E --> G["Cerrar V2 y abrir V3 sin permisos heredados"]
  F --> H["Aprobar zona aproximada y ordenar mostrar"]
  G --> I["Para exactitud, obtener un nuevo permiso"]
```

[Fuente editable](diagramas/Relevo.mmd) · [Ver diagrama](diagramas/Relevo.svg)

**Comprobación local**  
Estado reemplazada, E02_12 y AC6. T-S5-19 a 21 distinguen motivo ausente, blanco y válido.

**Condición de cierre en producto**  
Con v1 pública y v2 incompleta, crear v3 sin alterar v1. Una sola sucesora ante concurrencia. Prueba con ZEN detenido.

**Origen del hallazgo en S4**  
Resolucion.md 61–65. Transiciones.csv E02R y E03. Modelo-Coevo.dbml 142, 423 y 429–443. Contratos.md 211, 215–216. Modelo.md 128.

## S5-A03 · P1 · La protección urgente y el 422 se superponen

**Producto y API** · B29, B32, B33, B38 · RN10, RN15, RN25, RN38

Proteger la publicación vigente aun con sucesora enviada, reserva activa o ZEN caído. El 422 por revisión en decisión al descartar sólo aplica a la oferta en Borrador.

Separar los estados de la oferta y de la revisión. Tras verificar identidad, agencia, rol, cuerpo, clave y versión, E02_13 con proteger_ubicacion sobre Publicada u Oculta tiene prioridad sobre la condición de revisión enviada. R puede proteger aunque la sucesora esté en decisión o la oferta reservada. La baja OP-P sobre la precisión vigente aplica la misma barrera en el commit. No requiere ZEN, Redis ni expediente OP-D. La barrera urgente también puede preceder a la baja formal. Conciliar una misma intención sin duplicar efectos.

Mantener la sucesora en decisión y la reserva intactas. Ocultar, marcar la revisión pública afectada, incrementar los contadores aplicables una vez e invalidar preparaciones en la misma transacción. La barrera exige una sucesora aprobada aproximada, sin llegada, y una orden posterior de mostrar. Si la enviada era exacta, bloquear su aprobación con 422 mientras rija la barrera. R puede rechazarla y crear una aproximada. No levantar el corte por aprobar, liberar la reserva, reiniciar ZEN ni restaurar una copia.

La restricción de 422 por revisión en decisión se aplica al descarte de oferta en Borrador mediante retirar. Las demás restricciones de retiro, incluido resolver antes la reserva, permanecen vigentes. Ante 409 recargar y conciliar. Ante incertidumbre esencial cortar entrega y responder 503. Si se comunica una baja durante la suspensión, mantener la entrega bloqueada. Antes de reactivar, cotejar permisos y constancias. Si falta certeza, conservar la suspensión y escalar a operación. No habilitar OP-P a un vínculo inactivo. P no recibe ni modifica la cartera.

**Comprobación local**  
La regla RN15, E02_13 y la tabla de estados separan protección y descarte. PR22 y PR08 incluyen sucesora.

**Condición de cierre en producto**  
Una barrera por intención. QR y ficha 404, sin mapa ni descarga. Preparación caducada y copia 409. Mantener el 422 del descarte.

**Origen del hallazgo en S4**  
Contratos.md 147, 216 y 250. Modelo.md 128. Resolucion.md 65. Transiciones E02 y E02R. PR22, PR08 y AC9.

## S5-A04 · P2 · La confirmación puede omitir datos de cotejo

**API y datos** · B11, B30, B32, B94 · RN42, RN48

ET_01 exige recurso_id, codigo y version_resultado en confirmaciones de E02_13, E05_02 y E04_04. En pendiente pueden faltar.

ET_01 devuelve 200 Resultado al consultar un comando accesible. El campo codigo del resultado confirmado identifica la operación original. Para E02_13 exigir ID de oferta, código 200 y versión resultante de oferta. Para E05_02 exigir ID de reserva, código 200 y versión resultante de oferta. Para E04_04 exigir ID de preparación, código 201 y versión propia inicial. El identificador de operación es el operationId registrado por el servicio. La confirmación de estas tres operaciones requiere los tres campos no nulos y versión positiva. En pendiente pueden faltar. No imponerlos indiscriminadamente al resto de operaciones.

La invariante se verifica al confirmar comando en la misma transacción. Un confirmado incompleto tras restauración bloquea la conciliación. No inventar una versión con el estado actual. Si el resultado indispensable no se puede verificar, 503 sin contenido y revisión operativa. Ausencia no demuestra ausencia del efecto. Mantener comprobación de autor, pertenencia e intención y excluir motivos, coordenadas y textos comerciales de la respuesta.

**Comprobación local**  
Z01 y Z03 quedan rechazados. Z02 y Z04 se admiten. T-S5-26 a 40 verifican campos y códigos.

**Condición de cierre en producto**  
Rechazar un confirmado incompleto. Cotejar clave, autor, recurso y versión originales. Reconciliar una sola actividad de descarte.

**Origen del hallazgo en S4**  
Resolucion.md 228–232. Contratos.md 240 y 271. openapi.json 7635, Resultado. Modelo-Coevo.dbml 324–341. OP-D.csv, Z01–05.

## S5-A05 · P2 · El esquema admite una agencia suspendida completa

**API y QA** · B11, B14, B16, B33 · RN05

En E01_04 la vista amplia exige agencia activa. P siempre obtiene la vista mínima. Los miembros requieren acceso vigente.

E01_04 usa VistaAgencia con dos ramas. EstadoPlataforma contiene sólo id, estado y version. Agencia en esta unión sólo admite estado activa. Mantener el tipo general de otros usos. El backend elige la rama por acción y perfil. P recibe exclusivamente la mínima, incluso cuando A está activa. Un miembro de A sólo obtiene la amplia con permiso vigente y agencia activa. En suspensión, sin respuesta amplia. Verificar que B no cambia. La validación JSON no sustituye el control por perfil.

**Comprobación local**  
Z08 se rechaza desde VistaAgencia. Z06 y Z09 se admiten. Z07 se rechaza.

**Condición de cierre en producto**  
Rechazar la rama ampliada suspendida. Verificar por rol, con A suspendida y B activa, también después de reactivar.

**Origen del hallazgo en S4**  
Resolucion.md 105–109. Contratos.md 195. openapi.json 5812, 7814 y 7839. AC4, PR03 y Z06–09.

## S5-A06 · P2 · Faltan vínculos de baja y recuperación

**Coordinación, operación y QA** · B32, B94, B57 · RN10, RN38, RN42, RN48

B32 integra la baja OP-P. B94 concilia tanto la baja como el folio OP-D con comando y actividad. B57 depende del resultado completo.

H02 incluye explícitamente B32 en R08 para integrar la baja OP-P. H08 incluye B94 en R12 para conciliar el descarte OP-D. PR46 parte de una copia anterior a ambos hechos y del registro posterior bajo custodia. Verificar que la revocación, la barrera, el corte de descarga y la caducidad sobreviven a la restauración. Para el descarte sin revisión localizar por agencia, persona y clave un único folio, un comando confirmado y una actividad de oferta descartada, sin evento de publicación. Cotejar oferta, acción, código y versión, sin duplicar la operación.

Repetir con el folio faltante, duplicado, de otra agencia o con versión discordante. Mantener aislamiento y retorno manual mientras exista una diferencia. B94 exige además los tres objetivos D08 acordados y medidos. Sin conciliación completa B57 queda bloqueado. AC3 comprueba el retorno manual por separado. Registrar sólo referencias de prueba en Conciliacion-PR46.csv.

**Comprobación local**  
Cierre-H09 enlaza H02 con B32 y H08 con B94. PR46 exige ambos expedientes.

**Condición de cierre en producto**  
Restaurar desde antes de ambos hechos. Ante folio, baja o registro posterior incierto, aislar, impedir reapertura y bloquear B57.

**Origen del hallazgo en S4**  
Resolucion.md 59, 65 y 232. Arquitectura-R3.md 90. Cierre-H09 H02/H08. Calendario-14 R12. Backlog-14 B32/B94. Aceptacion-43 PR46.

## S5-A07 · P2 · PR08 adelanta una comprobación de respuesta

**QA y planificación** · B33, B89, B38, B57 · RN10, RN23, RN38

R09 prueba ficha, mapa, QR y descarga de imagen. R10 prueba por separado revocación y vencimiento sobre la preparación comercial.

PR08 se completa en R09 con B33 y B89. Verificar la salida de E04_01, ficha y QR por E04_02 y descarga de imagen depurada por E04_03. La pérdida de permiso exacto corta el acceso, con 404 neutro en ficha y QR de una publicada afectada. No se solicita respuesta comercial en esa etapa.

En R10, B38 ejecuta PR10. Preparar mientras la oferta es elegible y probar en escenarios independientes la baja OP-P, la expiración a la hora hasta y la protección con sucesora enviada. Para el autor aún autorizado E04_05 devuelve 200 caducada sin texto ni url. E04_06 copiar devuelve 409 sin material con clave previa o nueva. Repetir sobre la candidata en R13.

**Comprobación local**  
PR08 queda en R09 sin operaciones E04_04–06. PR10 cita las tres en R10.

**Condición de cierre en producto**  
PR08 no necesita E04_04–06. PR10 exige recuperar sin contenido y copiar con 409 en ambas causas. Repetir en R13.

**Origen del hallazgo en S4**  
api/Pruebas-dominio.csv 16. Aceptacion-43 PR08, PR10 y AC7. Matriz-80 E04_01–06. Backlog-14 B33, B89 y B38.

## S5-A08 · P2 · Falta decidir el reintento de preparación

**API y producto** · B37, B38, B57 · RN22, RN23, RN48

Si se pierde el 201 de E04_04, conciliar primero. Misma intención aún preparada y vigente devuelve el mismo ID. Si dejó de estar preparada o vigente, devolver 409 sin material.

Al perder un 201 de E04_04, consultar ET_01 con la identidad y clave originales. Antes de aplicar una orden nueva, comprobar acceso e intención, incluida oferta y versión comercial solicitada. Otra intención con la misma clave devuelve 409. Para la misma intención confirmada verificar la preparación original y la elegibilidad actual en el primario. Sólo si sigue preparada y vigente repetir 201 PreparacionCreada con el mismo ID, texto y url sin otra creación. No reiniciar el vencimiento. Si es caducada, cancelada, habilitada o ya no elegible, devolver 409 sin contenido. Acceso perdido sigue la denegación del contrato. Lectura esencial incierta da 503.

Conservar el 201 original en la conciliación aun si el reintento actual resulta 409. Una clave nueva crea otra intención y requiere versión comercial actual y elegibilidad. GET de la propia preparación usa Preparacion, que sí admite proyección caducada sin contenido. E04_06 usa la versión de la preparación. La medición termina al habilitar una respuesta correcta, sin acreditar envío.

```mermaid
flowchart TD
  A["Se pierde el 201 de E04_04. Consultar ET_01"] --> B["Pendiente o ausente"]
  A --> C["Confirmado con ID y versión originales"]
  B --> D["Conciliar sin duplicar el efecto"]
  C --> E["Al repetir, comprobar acceso, intención y vigencia"]
  E --> F["Preparada vigente"]
  E --> G["Ya no elegible"]
  E --> H["Lectura incierta"]
  F --> I["201 con el mismo ID"]
  G --> J["409 sin material"]
  H --> K["503 sin material"]
```

[Fuente editable](diagramas/Reintento.mmd) · [Ver diagrama](diagramas/Reintento.svg)

**Comprobación local**  
T-S5-22 a 25 sólo permiten preparada en el 201. El GET admite caducada sin material.

**Condición de cierre en producto**  
Comprobar una creación por intención y un solo ID. ET_01 conserva el resultado original. Nueva intención requiere clave nueva y versión comercial vigente.

**Origen del hallazgo en S4**  
Contratos.md 84–85, 92 y 224–226. Resolucion.md 157–161. openapi.json 7398. Aceptacion-43 PR10, Z12–14.

## S5-A09 · P3 · AC9 no explicita el origen de persona_id

**QA funcional** · B17, B18, B32, B57 · RN05, RN42, RN48

AC9 invoca E01_01 para obtener persona_id de la sesión. Incluir E01 en la cobertura API de AC9. El servidor resuelve el autor.

Antes de OP-D en AC9, la identidad autenticada U invoca E01_01. La persona habilitada como R en la agencia prepara el folio con su persona_id verificado, la agencia y la clave de la intención. La API deriva el autor de la sesión y comprueba su vínculo. No se incorpora persona_id al cuerpo de E02_13. Probar otra agencia y otro autor. Una constancia ajena no satisface la intención. Se incorpora E01 a la participación API de AC9 y se conserva su responsabilidad funcional en E02 y E05.

**Comprobación local**  
AC9 incorpora E01_01 en Participacion-43, cobertura, módulo de identidad y libro.

**Condición de cierre en producto**  
Con dos agencias, el filtro E01 devuelve AC9 y el cotejo sólo admite la constancia del autor y agencia correctos.

**Origen del hallazgo en S4**  
Resolucion.md 228 y 254. Aceptacion-43 y Participacion-43 AC9. Matriz-80 E01_01. Control, hoja Pruebas E/Q/R.

## S5-A10 · P3 · El total rural puede superar el formato de salida

**Producto, API y datos** · B20, B29, B34, B90 · RN19, RN30, RN32

Mantener Importe de 16 enteros y dos decimales. Si el total redondeado excede 9.999.999.999.999.999,99, avisar en previa e impedir difusión.

Se propone conservar Importe con dos decimales y hasta 16 enteros. Con precio por ha calcular el total exacto en decimal de precisión suficiente antes de filtrar. Para la salida, si el total positivo exacto es inferior a 0,01 omitir total. En los demás casos redondear mitad hacia arriba y verificar el máximo 9.999.999.999.999.999,99. Para consulta expresa no hay total. Nunca truncar un exceso, convertirlo en consulta ni publicar una ficha monetaria incompleta para eludir la validación.

Si precio y superficie individuales son válidos, permitir el borrador. E02_11 devuelve 200 con total_fuera_rango en faltantes y sin ficha. E02_12 al enviar o aprobar y E02_13 al mostrar devuelven 422, sin transición. Para un dato previo fuera de rango, cortar proyección, excluirlo de lista y mapa y exigir corrección. La forma inválida de un importe individual sigue dando 400. ZEN RN08 no recibe importes.

PR11 compara un campo de 1 ha por 9.999.999.999.999.999,99 con otro de 2 ha por 5.000.000.000.000.000,00 por ha. El segundo excede el máximo en un centavo. Con 1,5 ha por 100,01 el total de 150,015 se compara sin redondear y se muestra como 150,02. Estos importes de frontera son sintéticos.

**Comprobación local**  
Z15–18 separan forma y dominio. El exceso de 17 enteros no cabe y la omisión formal no permite publicar.

**Condición de cierre en producto**  
Permitir el último centavo representable. Bloquear el primer exceso sin truncar ni omitir. Mantener los filtros exactos y el subcentavo.

**Origen del hallazgo en S4**  
Reglas-50 RN32. Diccionario, revision.importe y ofrecida_m2. openapi.json 5653 y 7153. Aceptacion-43 PR11. Z15–18.

## Continuidad de las correcciones H01 a H09

| ID anterior | Trabajo actualizado | Resolución conservada | Prueba |
| --- | --- | --- | --- |
| H01 | B61, B63, B64 | Cotejar cada inicio con los fines anteriores del mismo caso y no sólo con la fila previa. Mantener historia y errores. | N06 · Y32/33/35/45/47–50 |
| H02 | B12, B22, B23, B29, B32, B33, B94 | R acredita en el primario permiso_precision para agencia, revisión y entrada antes del PUT. No confundir con confirmación, llegada o difusión. | OP-P · B32, PR23, PR08 y PR46 |
| H03 | B13, B14, B16, B17, B33 | P recupera estado mínimo en suspensión y concilia sus órdenes administrativas. Reactivar requiere versión, R activo y control de vigencia y permisos. | AC4 y PR03 |
| H04 | B16, B26, B29, B32 | Texto exige al menos un carácter distinto de blanco. Validar motivo o evidencia antes de efectos. Verificar el respaldo en dominio. | Q27–30 · AC4, AC8, PR21 y AC9 |
| H05 | B29, B37, B38 | version_oferta de preparación representa version_comercial. Distinguir la revisión pública y la versión de la propia preparación. | PR10 y AC7 |
| H06 | B28, B29, B32, B57 | B28 entrega la previa. B29 acredita PR21. B32 acredita PR22 sin condicionar el inicio a evidencia futura. | PR21 y PR22 · secuencia R08 |
| H07 | B30, B32, B57 | Tras reservar, ocultar y liberar. Repetir reserva con la clave original y después cambiar la oferta en la ruta. | PR05, PR06 y AC9 |
| H08 | B18, B29, B32, B94, B57 | El custodio indexa el motivo externo por agencia, persona y clave. El servicio relaciona esa clave con comando.id y actividad. | OP-D · AC9 y PR46 en B94 |
| H09 | B17, B57 | Conservar el alcance funcional y derivar la participación API de cada caso. Módulos es la unión para filtrar regresiones. | Participacion-43 · AC1 |

## Antecedentes de S05 y N01 a N11

| ID | Condición heredada | Trabajo | Prueba |
| --- | --- | --- | --- |
| S05 | En una copia por candidata, registrar en Actas las referencias externas de D12 A y B, B59, D17 Romero y D17 titular con la versión y los lotes que cada acta acepta. Comparar contra Candidata y las 18 observaciones de RN08. Las referencias de las dos firmas deben ser distintas tras normalizar. Un cambio de versión o lote exige nueva copia, repetir evidencia y renovar actas antes de B61. El libro orienta la revisión humana. | B57, B59, B61, B94 | X04–X10, X31, X41–X44, X50, X51–X54 · PR46 sólo recuperación |
| N01 | RN28 y RN50 son controles manuales vigentes del piloto. RN28 exige custodio, acceso por función y retiro documentado de muestras anónimas. RN50 exige la misma candidata y actas vigentes hasta B61. Sólo el CRM B44 y la habilitación de tráfico D18 se mantienen diferidos en estas dos reglas. | B13, B17, B57, B59, B61 | Filtro de reglas y X06–X07 |
| N02 | En PR22 usar cuatro ofertas independientes de tipo admitido, con versión vigente, sin reserva, con R habilitado y sin barrera previa. Una oculta para mostrar y tres publicadas para ocultar, retirar y proteger ubicación. Con lote ilegible sólo mostrar consulta RN08 y devuelve 503 sin cambio. Las otras tres devuelven 200 y quedan oculta, retirada y oculta con barrera. | B29, B32, B78 | PR22 |
| N03 | Una preparación habilitada caduca ante vencimiento o pérdida de vigencia por versión, disponibilidad, precisión o derechos. E04_05 autorizado devuelve 200 con estado caducada sin texto ni url. El GET proyecta ese estado sin escribir. La mutación invalidante registra la caducidad y aumenta versión cuando corresponde. E04_06 no reproduce una copia vencida ni al reintentar la misma clave. Requiere nueva preparación. Una copia local anterior no puede retirarse. | B37, B38 | PR10, AC7, T-S3-04/05 |
| N04 | Descartar significa E02_13 con accion retirar y motivo desde Borrador disponible. Sólo R, con versión y clave. Puede no existir revisión. Cambiar a Retirada y conservar referencia, comando y actividad de oferta descartada en una transacción. Sin revisión no insertar publicacion ni simular una FK. Si hay borrador, conservarlo inmutable y registrar retirar con su ID. Con revisión enviada, resolverla antes o devolver 422. Repetir la misma intención no duplica el hecho. La referencia retirada responde 410 neutro. | B18, B29, B32 | AC9, PR40, T-S3-06/07 |
| N05 | Supuesto D04 pendiente. En casa admitir total informado o consulta expresa. Con base ha, aun con ofrecida_m2, conservar borrador y devolver previa con base_no_admitida sin ficha. Enviar, aprobar o mostrar falla con 422. Campo y lote pueden usar ha con ofrecida confirmada. El backend calcula, sin sustituir cubierta ni terreno. max_ha excluye casas y bases no comparables, max_total compara importes conocidos. Mapa y lista comparten resultado. | B20, B28, B34, B90 | PR11, PR24, PR21, T-S3-01/02/03 |
| N06 | Supuesto D10 pendiente. Completar diez días hábiles distintos y verificados, con fecha y evidencia diaria. Registrar inicio y fin de cada intento, método, ronda, acierto, errores, segundos, minutos de ambos equipos y motivo si se repite o sustituye. Conciliar duración y jornada. Repetir ambos métodos, conservar errores y esfuerzo. Referencias de par únicas tras normalización. Un agregado manual sin fechas no acredita la muestra. Cada ronda empieza después o al final de las anteriores del mismo código. Una inversión impide evaluar. Comparar claves normalizadas en Casos T y Jornadas J. Exigir contenido en Intentos K y en S al repetir. Conservar folios y cronología. | B61, B63, B64 | X11–X22, X44, X55–X57, Y32, Y33, Y35, Y45, Y47–Y50, W18/19/34–38 |
| N07 | PR36 usa en R07 datos sintéticos precargados en B12 con una revisión histórica aprobada y un solo borrador de la misma oferta. La foto histórica ya autorizada se asocia al borrador, sin alterar la histórica. Probar la carga nueva en el borrador por separado. En R08 completar el ciclo real de aprobación y copia por E02_12 y E02_08. En R09 comprobar PR39. El origen de archivo es inmutable y foto_revision identifica cada destino. B29 completa PR21 con la previa entregada por B28. | B12, B26, B86, B88, B28, B29 | PR36, PR39, AC8, PR21 |
| N08 | E03_02 verifica identidad y agencia antes del cuerpo. En un contexto autorizado para acceder, 400 si el cuerpo es inválido, 403 si O o S intenta confirmar o habilitar llegada con cuerpo válido y 422 para punto público derivado del privado o falta de permiso exacto de dominio con cuerpo válido de R. Exacta confirmada por R sin navegación admite 200 con permiso y permitir_llegada falso. Nunca proyectar llegada en ese caso. | B22, B23, B29 | PR08, PR23, T-S3-08/09 |
| N09 | En R08 B30 y B31 comprueban proyecciones internas. En R09 B33 y B89 ejecutan PR03, PR04, PR08, PR14, PR39 y PR40. Comprobar 404 oculta, 410 retirada, estado mínimo al reservar o cerrar, referencia nueva sin redirección y descarga revocada. Repetir sobre la candidata en B57. | B30, B31, B33, B57, B89 | PR03, PR04, PR08, PR14, PR39, PR40 |
| N10 | E01_13 admite accion perfil de Activa a Activa por R, con perfil nuevo, motivo, clave y versión. Verificar el último responsable dentro de la transacción. Ausencia del perfil requerido da 400, versión obsoleta 409 y origen o degradación no permitidos 422. Los cambios rigen en la siguiente solicitud. | B13, B16, B17 | AC5, PR02, T-S3-10/11 |
| N11 | AC3 verifica once referencias, dos canales y retorno manual. PR46 acredita recuperación. S05 se comprueba en Actas y Simulaciones. S06 se prueba con Jornadas, Intentos y Casos. S08 requiere Agenda y disponibilidad humana ratificada. Una evidencia parcial no acredita los demás controles. | B57, B60b, B61, B63, B64 | S05, S06 y S08 · Evidencias.csv |

[Ver los veinte antecedentes](trazabilidad/Resolucion-20.csv) · [Condiciones de acceso y OP-P y OP-D](api/Contratos.md) · [Estados vigentes](trazabilidad/Transiciones.csv).

## Control de precisión OP-P

```mermaid
flowchart TD
 A["Propuesta privada en borrador"] --> B["R acredita la entrada mediante OP-P"]
 B --> C{"Permiso local vigente y coincidente"}
 C -->|Ausente o vencido| D["422 sin escritura"]
 C -->|Lectura incierta| E["503 sin contenido"]
 C -->|Sí| F["Guardar exacta por R"]
 F --> G["Confirmar difusión y aprobar"]
 G --> H{"Llegada autorizada y ficha elegible"}
 H -->|Sí| I["Navegación habilitada"]
 H -->|Sin permiso de llegada| J["Sin navegación"]
 G -->|Revocación o vencimiento| K["Cortar y proteger"]
 K --> L["Sucesora aproximada antes de mostrar"]
```

[Fuente editable](diagramas/Precision.mmd) · [Ver diagrama](diagramas/Precision.svg)
