# Guía del control de candidata · R14-S5

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

[Abrir el libro](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Control-R14-S5.xlsx) · [153 simulaciones](control/Simulaciones.csv) · [Acta B64](control/Acta-B64.csv)

En una copia por candidata, registrar en Actas las referencias externas de D12 A y B, B59, D17 Romero y D17 titular con la versión y los lotes que cada acta acepta. Comparar contra Candidata y las 18 observaciones de RN08. Las referencias de las dos firmas deben ser distintas tras normalizar. Un cambio de versión o lote exige nueva copia, repetir evidencia y renovar actas antes de B61. El libro orienta la revisión humana.

[Fuente Mermaid](diagramas/Actas.mmd) · [Gráfico](diagramas/Actas.svg)

```mermaid
flowchart TD
  A["Candidata y lotes A y B"] --> B["B94 y retorno B60b"]
  B --> C["B57 · regresión completa"]
  C --> D["D08 y actas D12 por agencia"]
  D --> E["B59 · aceptación del mismo conjunto"]
  E --> F["D10 · jornadas y protocolo acordados"]
  F --> G["D17 · Romero y titular"]
  G --> H{"Versión, lotes y actas coinciden"}
  H -->|No| I["Pendiente · renovar evidencia"]
  I --> A
  H -->|Sí| J["B61 · verificar vigencia, alcance y soporte"]
  J --> K{"Permiso real y ventana vigente"}
  K -->|No| I
  K -->|Sí| L["B63 · piloto acotado"]
```

## Cómo completar el libro

| Paso | Acción y verificación |
| --- | --- |
| 1 · Preparar | Usar una copia nueva por combinación de versión, lote A y lote B. Cargar sólo celdas amarillas. No reordenar filas, editar fórmulas o pegar estados de una copia anterior. Tarifas C20 identifica la versión, C21 el acta B59. Mantener los respaldos originales en el expediente autorizado. |
| 2 · Aceptar | Trabajo R y S exigen estado y referencia de evidencia en las 65 líneas anteriores a R14. Comprobar Críticos, Pruebas y Acuerdos. Las firmas se registran sólo tras las verificaciones aplicables. Control C15 se consulta al final de B61. No condicionar una firma a que C15 ya sea favorable. |
| 3 · Declarar | En Candidata C7:E17 registrar versión, referencia y resultado. E9 y E10 contienen las asignaciones de A y B. D13 debe coincidir con Tarifas C21. D15 y D16 identifican las dos conformidades. Utilizar referencias sin espacios externos, separadores ambiguos ni datos personales. |
| 4 · Comparar | Transcribir en Actas C:F, desde las constancias externas y sin fórmulas, versión aceptada, lotes A y B aceptados y referencia para D12 A, D12 B, B59 y ambas D17. Usar cinco referencias únicas, con sufijo de sección si comparten expediente. Verificar contra Candidata D9, D10, D13, D15 y D16 en ese orden. |
| 5 · Validar | RN08 registra lote observado en I, código observado en J, evidencia en K, conformidad en L y versión en N. O muestra el código esperado. Usar CONFORME o la lista exacta de campos faltantes, separada por coma sin espacios. El acta de B57 incluye resultados de API y trabajador por réplica. Una diferencia real se declara Diferencia y detiene. |
| 6 · Autorizar | Con D08 y D12 aceptados, B59 y retorno B60b acreditados y D10 acordado, obtener las dos conformidades. B61 verifica términos, alcance y soporte. C15 sólo invita a revisar el acta. Comprobar autoridad, fecha, vigencia y contenido. Ninguna fórmula autentica firmas o impide que alguien altere deliberadamente todas las entradas. |
| 7 · Cronometrar | En Jornadas ingresar fecha de Excel, confirmación de día hábil local y cierre, referencia única y versión. Fechas en orden, sin huecos de filas, de lunes a viernes. Romero confirma los feriados y las jornadas sin consultas. Tarifas C16 se concilia con el número de filas válidas. Una jornada no verificada no permite una decisión favorable. |
| 8 · Registrar | En Intentos completar B:K, N y O:Q con código, ronda, método, segundos enteros positivos, corrección, errores, minutos de ambos equipos, incidente, constancia, versión, fecha e inicio y fin locales con segundos. R calcula la duración. En S justificar cada repetición o sustitución en las dos filas. Usar dos filas contiguas por ronda del mismo día y sin solape entre ambos métodos. |
| 9 · Cerrar | Casos S7:S18 requiere doce referencias únicas. Validar la identidad de consignas, cronología, repeticiones y esfuerzo. Para ampliar 30 jornadas o 96 filas de intentos, extender y verificar la plantilla antes de evaluar. B63 aceptado y la evidencia comercial de Tarifas C17:C19 preceden a una señal favorable en C24. B64 deja la decisión real en acta. |

## Cómo reproducir los límites

| Escenarios | Procedimiento |
| --- | --- |
| X03 | Ejemplo positivo sin valor operativo. Simular V7, lotes A1 y B1 con cinco referencias distintas, todas las pruebas y acuerdos respaldados, sin incidentes, compromiso comercial y diez jornadas. Usar 100 y 70 segundos por método y 3 y 2 minutos de esfuerzo. Señal esperada Evaluar con Romero. |
| X31 y X54 | Usar Acta15 para Romero y Acta15 con un espacio final para el titular. Repetir también en Actas. C15 debe permanecer pendiente. Se recortan espacios ordinarios y se sustituyen espacios no separables antes de comprobar. |
| X42 y X43 | Cambiar sólo E9 a A2. Cambiar también I7:I15 de RN08 sin tocar el lote A1 de Actas. No se recupera la señal favorable. X51 y X52 prueban renovación parcial de D12 o B59 sin ambas D17. |
| X44 y X55 | Repetir una referencia con espacio final. Luego dejar nueve fechas verificadas y asignar todos los intentos a ellas, declarando diez en C16. Ninguno permite evaluar favorablemente. |
| X40, X56 y X57 | Conservar fallo y repetir ambos métodos. Verificar 200 y 140 s en el primer par y un error adicional. Sin motivo aparece Corregir datos. Una sustitución completa documentada, sin empeorar errores y manteniendo las metas, puede pasar a evaluación. |

La fecha y el horario se comprueban en contexto local. La jornada puede tener cero consultas si se acredita su observación completa. No convertir la ausencia de encuesta comercial en aceptación. Los datos simulados nunca se guardan como resultados reales.

## N06 y H01 · Orden de rondas

La unidad de comparación es el código de caso, no la propiedad. La ronda conserva sus dos filas contiguas y respeta el orden asignado. Los dos métodos se ejecutan el mismo día, sin solape. La primera hora de cualquier ronda posterior debe ser igual o posterior al último fin registrado para el mismo código. Comparar fecha y hora local, incluso con casos intercalados. Se permite pasar al día hábil siguiente. Registrar horas a resolución de un segundo. Ante una ambigüedad de horario, cotejar la bitácora con Romero antes de validar.

En Intentos, L valida el par y comprueba por código si hay una fecha previa mayor o un fin posterior al inicio en la misma fecha. Se usan todos los registros anteriores del código. R verifica segundos. Una anomalía marca Revisar y bloquea el conjunto de Casos para que la comparación no descarte silenciosamente intentos. Control C24 indica Corregir datos. Detener prevalece ante un incidente crítico. Corregir sólo con respaldo y conservar la versión anterior. Un cambio de consigna exige justificar y repetir ambos métodos. No alterar la historia para alcanzar la meta.

| Caso | Situación | C24 esperado |
| --- | --- | --- |
| Y32, Y33 | Ronda 2 anterior en la misma fecha | Corregir datos |
| Y35 | Ronda 2 en el día previo a la ronda 1 | Corregir datos |
| Y48 | Solape de un segundo con once casos intercalados | Corregir datos |
| Y49 | Ronda 3 anterior a la segunda | Corregir datos |
| Y45, Y47, Y50 | Orden válido, límite exacto o tercera ronda posterior | Evaluar con Romero en base sintética completa |

[Simulaciones](control/Simulaciones.csv) · [Entradas sintéticas](control/Entradas-simulaciones.json) · [Cómo repetirlas](Verificacion.md)

## Filtros de las pruebas

Mantener Módulos como unión de responsabilidad funcional y unidades que aportan operaciones. La primera se conserva del caso de origen. La segunda se deriva por ID de Matriz-80. En la hoja Pruebas filtrar E para regresión, Q para función o R para API. La columna Integración prevista manda sobre el sprint de la tarea de referencia cuando son diferentes. AC1 conserva su prueba de exclusión aunque no invoque una ruta habilitada. Repetir los 43 casos en B57 y guardar versión, responsable, resultado y evidencia de la misma candidata.

## Validación de claves en S5

### N06 · Cronometraje y jornadas

Registrar las referencias originales sin alterarlas. El libro compara una clave calculada en mayúsculas. Convierte tabulación, salto de línea, retorno, U+0085, U+00A0 y U+202F en espacios normales. Elimina U+200B, U+200C, U+200D, U+2060 y U+FEFF. Recorta los extremos y reduce espacios interiores consecutivos. No se alteran las fechas, los números de ronda ni los registros de origen.

Casos S conserva la referencia y T calcula la clave. P exige una sola ocurrencia entre T7:T18. Si dos claves coinciden se excluyen las dos filas hasta corregir la evidencia, sin decidir automáticamente cuál era la válida. En Jornadas, F es el folio, J la clave y H comprueba su unicidad en J7:J36. Una jornada duplicada o inválida impide evaluar. En Intentos, K requiere contenido y desde la segunda ronda S exige motivo en las dos filas. Una justificación puede repetirse. Se conserva la comparación de cada inicio contra todos los fines previos del mismo código.

Se exige clave no vacía. Para folios, si la normalización cambia la longitud, se pide revisar la entrada original. Un espacio interior no separable puede conservar la longitud y por eso la comparación se realiza sobre la clave, incluso en ese caso. Los controles no prueban equivalencia semántica de dos nombres de expediente. Una duda se concilia con la bitácora. Conservar la versión anterior y repetir ambos métodos cuando cambie la consigna. Un incidente crítico prevalece y detiene el ensayo.

### S5-A01 · Una firma puede quedar sin folio legible

Transcribir los cinco folios de Actas F7:F11 desde los documentos externos, sin fórmulas que copien la declaración de Candidata. Actas I calcula las claves. G compara cada una con la referencia correspondiente de Candidata D9, D10, D13, D15 o D16 y exige unicidad entre las cinco. La versión y las asignaciones de lote deben concordar. D17 exige dos referencias independientes y significativas, de Romero y del titular del servicio. Conservar las verificaciones de D12, B59, B60b y D10. La misma sección del mismo documento no vale como dos firmas.

Ejemplo de ensayo. Si el segundo folio es Acta15 seguido de U+200B y el primero es Acta15, o si el segundo sólo contiene U+200B, C15 queda en Pendiente y C24 en Falta evidencia sobre el resto de la base válida. No iniciar B63. Antes de aceptar B61, cotejar identidad, facultad, fecha, versión, alcance, vigencia y lotes de cada acta. C15 sólo invita a revisar. B64 sigue siendo una decisión humana.

| Soporte | Entradas | Cálculo | Bloqueo |
| --- | --- | --- | --- |
| Casos | S7:S18 | T7:T18 y estado P | Las dos claves iguales invalidan ambos pares. |
| Jornadas | F7:F36 | J7:J36 y cotejo H | Una colisión no acredita una jornada. |
| Intentos | K y S desde la ronda 2 para el motivo | L y R | Evidencia en K siempre. Motivo en S al repetir. |
| Actas | F7:F11 | I7:I11 y G | Comparar claves y versiones, cinco referencias únicas. |
| Candidata | D15 y D16 | F15 y F16 | Dos folios distintos y significativos. |

[Contraste de 153 pruebas con S4](control/Comparacion-N06.csv) · [Resultado S5](control/Verificacion-S5.csv).
