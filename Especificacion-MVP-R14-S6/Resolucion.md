# Resolución de los once puntos revisados · R14-S6

**Romero · Arquitectura R3 · Propuesta para validar.** Las once decisiones permanecen pendientes. Este documento no autoriza el piloto.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

S6 cierra N06, S5-A01 y F01 en el libro de ensayo y especifica las correcciones F02–F09. Los 270 escenarios usan datos sintéticos. Quedan pendientes la aceptación integrada, las once decisiones de Romero y la autorización del piloto.

[Matriz de cierre](trazabilidad/Cierre-S6.csv) · [Cambios de S5 a S6](control/Cambios-S6.csv) · [Resultados y pendientes](control/Verificacion-S6.csv) · [Comparación del libro](control/Comparacion-N06.csv)

N06 y S5-A01 son los dos cierres parciales de la auditoría anterior. A01 en Cierre-S6 y en Hallazgos designa S5-A01. F01–F09 son las nueve observaciones adicionales. A01–A15 en Criterios-15 identifican criterios funcionales independientes. B57 debe comprobar las dos series aplicables.

| ID | P | Trabajo | Reglas | Resultado exigido |
| --- | --- | --- | --- | --- |
| N06 | P1 | B57, B61, B63, B64 | RN01, RN02, RN03, RN47 | Bloquear evidencia invisible, duplicados, falta de fechas y repetición sin motivo. X57 y U41 conservan la historia y permiten evaluar. |
| S5-A01 | P1 | B57, B59, B61, B63, B64 | RN47, RN50 | Con una firma vacía, invisible o duplicada dejar C15 pendiente y no habilitar B63. Verificar autoridad y vigencia fuera del libro. |
| F01 | P1 | B76, B57, B59, B61 | RN08, RN47, RN50 | U22 y U32 no pasan C15. Una diferencia real detiene la prueba. X03 mantiene doce pares. Adjuntar resultados de API y trabajador por agencia. |
| F02 | P2 | B16, B32, B33, B57 | RN05, RN10, RN38 | Bloquear reactivación ante duda o aviso pendiente. Después de conciliar, A sigue sin exponer la ubicación y B conserva su estado. |
| F03 | P2 | B11, B22, B32, B94 | RN42, RN48 | Rechazar alias, espacios y operaciones internas en ET_01. Una respuesta perdida no genera otra alta, baja ni actividad. |
| F04 | P2 | B12, B21, B29, B57 | RN13, RN42, RN48 | Tras perder el 200 y avanzar a v4, recuperar el mismo recibo de v3 sin crear efectos. Nunca presentar v3 como borrador vigente. |
| F05 | P2 | B29, B32, B33, B34 | RN15, RN32, RN38 | Aislar cada causa. Mantener reserva y barrera. Verificar que el exceso no aparece en ficha, mapa, lista ni QR. |
| F06 | P2 | B38, B94, B57 | RN23, RN47, RN48 | GET propio 200 caducada sin material y copia 409 con clave previa y nueva en la habilitada. Si falta evidencia bloquear B94 y B57. |
| F07 | P2 | B11, B29, B32 | RN13, RN15, RN42 | Rechazar K14–21 con 400 y sin efectos. Mantener K24 y K25 válidos. Conservar tildes y contenido legítimo. |
| F08 | P2 | B37, B38, B57 | RN01, RN22, RN23, RN24 | Probar 2.000 y 2.001 caracteres, sólo blancos y discordancia comercial. Sólo la primera habilitación correcta finaliza el reloj. |
| F09 | P3 | B57 | RN47 | Cotejar fuentes, enlaces e inventario. Verificar por contenido la copia empaquetada y mantener los documentos históricos. |

## N06 · P1 · Cronometraje y jornadas

**Producto y coordinación del piloto** · B57, B61, B63, B64 · R13, R14 · RN01, RN02, RN03, RN47

Exigir diez jornadas verificadas y doce pares únicos. Validar el formato del folio antes de admitirlo. Conservar rondas, tiempos, errores, esfuerzo y constancias visibles.

D10 debe ratificar la convención propuesta para el piloto. Un folio admite letras A–Z, Ñ, vocales con tilde, Ü, sus minúsculas, cifras 0–9 y los separadores espacio ordinario, punto, guion, guion bajo y barra. Exigir una letra o cifra como mínimo. Los espacios sólo se admiten entre caracteres y sin repetir. No usar códigos con caracteres de formato, signos de interrogación o espacios no separables. Si la referencia externa no cabe, asignar un identificador visible y registrar la equivalencia en el expediente, sin reescribir la fuente. Evitar datos personales.

Preservar Casos S y Jornadas F. Las claves auxiliares T y J comparan en mayúsculas y reducen separadores. El control de formato se aplica al original. Si dos claves colisionan se excluyen ambas observaciones. Una entrada fuera del formato, aunque su clave difiera, queda sin acreditar. En Intentos K exigir constancia con al menos una letra o cifra del alfabeto de control. Al repetir o sustituir, S debe justificar las dos filas, con la misma exigencia de contenido. Los motivos libres conservan la puntuación. Una validación formal no garantiza que el contenido sea pertinente.

Mantener registro cronológico de cada intento de los dos métodos, aun al fallar. Acumular duración, errores y minutos. Una ronda posterior sólo puede comenzar al terminar la anterior del mismo código o después. Exigir doce códigos y al menos diez fechas hábiles acreditadas, en concordancia con Tarifas C16. Conservar el original y la corrección con su motivo. C24 sólo invita a evaluar.

**Comprobación local**

U12 deja diez pares. U13, U14, U40 y U42 exigen corregir. X55 y X56 bloquean. X57 y U41 válidos.

**Para aceptar en el sistema integrado**

Bloquear evidencia invisible, duplicados, falta de fechas y repetición sin motivo. X57 y U41 conservan la historia y permiten evaluar.

Pruebas asociadas · X55–57, W18–19, W34–38, U12–14, U40–43

## S5-A01 · P1 · Una firma puede quedar sin folio legible

**Producto y QA** · B57, B59, B61, B63, B64 · R13, R14 · RN47, RN50

Contrastar cinco referencias independientes, incluidas las dos firmas D17, por formato y clave. Copiar las constancias por separado.

Antes de B61 transcribir las cinco actas externas sin fórmulas de copia. Cotejar Actas F7:F11 contra Candidata D9, D10, D13, D15 y D16. Aplicar el formato de folio de N06 a las dos fuentes. Verificar cinco claves distintas en Actas I y la coincidencia de cada una en G. Para D17 usar dos referencias inequívocas, de Romero y del titular del servicio. Si se usa un documento común identificar las dos secciones. La misma referencia con una marca invisible no vale como segunda firma.

Comprobar versión y lotes literalmente. Las firmas se obtienen tras B59, retorno B60b y acuerdo D10. B61 verifica identidad, facultad, fecha, vigencia, soporte y alcance. Si cambian los lotes o la versión, abrir otra copia y renovar evidencia. En la base sintética completa, una firma inválida deja C15 en Pendiente y C24 en Falta evidencia. Un incidente crítico prevalece. No iniciar B63 sin autorización real.

**Comprobación local**

U02–10, U44 y U45 bloquean la segunda firma. L13 y L22 aceptan identificadores con acento.

**Para aceptar en el sistema integrado**

Con una firma vacía, invisible o duplicada dejar C15 pendiente y no habilitar B63. Verificar autoridad y vigencia fuera del libro.

Pruebas asociadas · W20, W33, U02–11, U44–45, L01–14

## F01 · P1 · El control de RN08 admite códigos que ZEN rechaza

**QA y responsable de políticas** · B76, B57, B59, B61 · R06, R13 · RN08, RN47, RN50

Comparar literalmente el código de RN08, la versión y los lotes. Validar el JSON original antes de transcribirlo.

En B76 validar primero el objeto completo contra zen/Salida.json. Para decision CONFORME con lista vacía, transcribir CONFORME. Para COMPLETAR, transcribir los nombres de faltantes en el orden del caso aprobado, separados por una coma sin espacios. Mantener el JSON original como evidencia de API y trabajador por réplica, agencia, versión y lote. No reinterpretar una salida inválida ni corregirla automáticamente.

En la hoja RN08, M exige coincidencia literal de J con el resultado esperado de O y del caso, de I con la asignación y de N con la versión. Los identificadores de versión y lote distinguen mayúsculas y minúsculas en todas las comprobaciones del libro. Los folios siguen la política propia de N06. Una transcripción discordante mantiene pendiente el cotejo. Comparar contra el JSON original y documentar la rectificación. Si el resultado real difiere o no valida, marcar Diferencia en L y detener. El libro no ejecuta el esquema ni autentica el lote. B57 exige las 18 pruebas por candidata y la evidencia original.

**Comprobación local**

U22 y U32 bloquean, U34 detiene. K40–43 comparados con el esquema. U20, U21 y U37 bloquean.

**Para aceptar en el sistema integrado**

U22 y U32 no pasan C15. Una diferencia real detiene la prueba. X03 mantiene doce pares. Adjuntar resultados de API y trabajador por agencia.

Pruebas asociadas · U20–22, U32–38, L15–16 y L21

**Origen en la auditoría S5**

Control.md 9 y 38. zen/Salida.json. RN08 J7:J8, L, M y O. U22, U32–36 y K40–43.

```mermaid
flowchart TD
 A["B57 con versión y lotes de ambas agencias"] --> B{"JSON válido y transcripción literal"}
 B -->|No| C["Bloquear y cotejar el original"]
 C --> D["Diferencia real implica detener"]
 B -->|Sí| E["B59 y D10 antes de las firmas D17"]
 E --> F{"Cinco folios válidos y distintos"}
 F -->|No| G["C15 pendiente"]
 F -->|Sí| H["B61 verifica autoridad y vigencia"]
 H --> I["Con permiso real iniciar B63"]
 I --> J["Diez jornadas y doce pares válidos antes de B64"]
```

[Mermaid editable](diagramas/Cotejo.mmd) · [Gráfico](diagramas/Cotejo.svg)

## F02 · P2 · Una baja durante la suspensión carece de salida operativa

**Operación y producto** · B16, B32, B33, B57 · R04, R08, R09, R13 · RN05, RN10, RN38

Si llega una baja en suspensión, operación custodia el aviso. Sólo R con vínculo activo puede ejecutar la baja interna restrictiva. La agencia sigue suspendida.

Propuesta para D03. Ante un aviso en una agencia suspendida, operación registra fecha, referencia reservada, agencia y responsable en el expediente restringido. Deja la comprobación de reactivación pendiente. El canal debe serializar la recepción de avisos y la comprobación de reapertura por agencia. Si no puede demostrar que revisó el último aviso, mantener suspensión. La planilla sólo documenta el ensayo.

Excepción limitada a la baja interna OP_P_BAJA. Sólo R identificado y con vínculo local vigente puede solicitar el corte usando la referencia del aviso verificado. El adaptador resuelve permiso y versión en el primario sin entregar inventario a R. Exigir motivo, clave y versión confirmada por el procedimiento. No conceder acceso comercial, consulta pública, alta de permisos ni otras mutaciones. Una discrepancia de versión requiere cotejo y nueva confirmación. Un vínculo inactivo jamás opera. Si no hay R habilitado o el aviso no está identificado, operación conserva el bloqueo y escala al titular.

El primario registra revocación y actividad y, cuando afecta a la revisión pública exacta, barrera, ocultación y caducidad en un único cambio. Conciliar por el canal interno y cotejar el expediente. P recibe sólo el resultado del control administrativo. E01_03 devuelve 422 si falta una constancia o queda un aviso pendiente y 503 si la comprobación es incierta. Con los requisitos completos puede reactivar. Recalcular entrega por recurso sin levantar la barrera. Verificar que B permanece independiente.

**Comprobación local**

E01A y E01_03 conservan el bloqueo. AC4 y PR03 especifican la secuencia completa.

**Para aceptar en el sistema integrado**

Bloquear reactivación ante duda o aviso pendiente. Después de conciliar, A sigue sin exponer la ubicación y B conserva su estado.

Pruebas asociadas · AC4 y PR03

**Origen en la auditoría S5**

Arquitectura-R3.md 73–77. Resolucion.md 111. datos/Modelo.md 163–169. AC4, PR03 y E01A.

```mermaid
flowchart TD
 A["Aviso de baja con agencia suspendida"] --> B["Operación registra el aviso y bloquea la reactivación"]
 B --> C{"R con vínculo vigente y aviso verificado"}
 C -->|No| D["Mantener suspensión y escalar"]
 C -->|Sí| E["OP_P_BAJA interna en el primario"]
 E --> F{"Baja y efectos conciliados"}
 F -->|No| D
 F -->|Sí| G["P verifica los demás requisitos de reactivación"]
 G --> H["La barrera persiste al reactivar"]
```

[Mermaid editable](diagramas/BajaSuspendida.mmd) · [Gráfico](diagramas/BajaSuspendida.svg)

## F03 · P2 · La identidad del comando no está cerrada

**API y datos** · B11, B22, B32, B94 · R03, R05, R08, R12 · RN42, RN48

Cerrar Resultado.operacion a los 24 comandos HTTP del piloto. Separar OP_P_ALTA y OP_P_BAJA con conciliación interna por autor, agencia y clave.

El conjunto OperacionConciliable se deriva de las 24 mutaciones HTTP incluidas. Coincidencia literal, sin recorte ni alias. Un código mal formado invalida el resultado. Un cliente no debe interpretar una respuesta inválida como confirmación ni iniciar una intención distinta. El productor debe rechazar su propia proyección inconsistente con 503, sin material. Al confirmar E02_12 y E02_13 usar ID y versión resultante de oferta con código 200. E05_02 usa ID de reserva y versión de oferta con 200. E04_04 usa ID y versión inicial de preparación con 201.

OP_P_ALTA y OP_P_BAJA son identificadores internos de comando. La conciliación se realiza por el adaptador privado, previa verificación de autor, agencia y facultad vigente. El ámbito de unicidad sigue siendo agencia, persona y clave. La firma de intención vincula operación, destino, versión y contenido validado. Una clave reutilizada para otro propósito genera conflicto, sin efecto. ET_01 nunca devuelve esos nombres. Ante intento de consultar una clave exclusivamente interna por HTTP, aplicar las denegaciones de acceso y, sin recurso HTTP visible, 404 neutro.

Ante pérdida de confirmación recuperar primero el estado interno con la misma clave. Confirmado exige ID de permiso y versión resultante de la oferta. Pendiente mantiene la espera, sin una segunda escritura. Ante ausencia verificar antes de repetir la intención exacta. Si no se puede conciliar, bloquear y escalar. En suspensión sólo se permite conciliar la propia baja restrictiva. No transportar el punto, motivo ni documento en la confirmación.

**Comprobación local**

K04–11 y variantes T-S6 rechazan códigos ajenos. 24 valores de catálogo y dos clases internas.

**Para aceptar en el sistema integrado**

Rechazar alias, espacios y operaciones internas en ET_01. Una respuesta perdida no genera otra alta, baja ni actividad.

Pruebas asociadas · PR23, PR22, PR46 y K04–11

**Origen en la auditoría S5**

api/openapi.json, Resultado y Clave. Diccionario.csv, comando.operacion y firma. Modelo.md 163–169, 211–213. K04–11.

## F04 · P2 · El reintento tardío del relevo queda ambiguo

**API y datos** · B12, B21, B29, B57 · R02, R05, R08, R13 · RN13, RN42, RN48

Para reemplazar_borrador devolver un recibo estable del relevo. Resolver v3 desde la actividad de v2 y el número consecutivo. Consultar la oferta actual por E02_06.

Cambio contractual de ensayo. E02_12 devuelve 200 ResultadoRevision. Enviar, aprobar y rechazar devuelven Oferta. Sólo reemplazar_borrador devuelve ReciboRelevo. La operación de relevo no devuelve una instantánea de la oferta. El recibo registra accion, oferta_id, revision_reemplazada_id de v2, revision_trabajo_id de la sucesora v3 al confirmar y version_resultado de oferta en ese momento.

En la misma transacción conservar comando.recurso_id de la oferta, codigo 200 y version_resultado. La actividad revision_reemplazada de ese comando identifica v2. La sucesora corresponde a la misma agencia y oferta con número de v2 más uno. Exigir una única coincidencia y dos ID distintos. Validar estos invariantes en dominio y tras restauración. Si no se pueden reconstruir, bloquear con 503 y conciliar sin recrear el relevo. No añadir una tabla ni copiar motivos en el recibo.

Al perder la respuesta, consultar ET_01. Con acceso vigente, repetir exactamente la intención, incluida la versión inicial, antes de comparar con la versión actual. El resultado repetido identifica v3 aun si v4 ya existe. E02_06 determina la revisión editable y versión vigentes. Para otra intención con versión perdida responder 409. Comprobar en el cliente la rama correspondiente a la acción.

**Comprobación local**

K01–03 no sirven como ReciboRelevo. Dos ejemplos positivos. Rama explícita y criterios de AC6.

**Para aceptar en el sistema integrado**

Tras perder el 200 y avanzar a v4, recuperar el mismo recibo de v3 sin crear efectos. Nunca presentar v3 como borrador vigente.

Pruebas asociadas · AC6 y K01–03

**Origen en la auditoría S5**

Resolucion.md 70–74. Modelo.md 197–205. E02_12, Oferta, AC6 y K01–03.

```mermaid
flowchart TD
 A["R reemplaza v2 por v3 con clave K1"] --> B["Se confirma el relevo y se pierde el 200"]
 B --> C["Otro relevo autorizado crea v4 con clave K2"]
 C --> D["Consultar ET_01 y repetir K1"]
 D --> E["Recibo original con v2 y v3"]
 D --> F["E02_06 identifica v4 como vigente"]
```

[Mermaid editable](diagramas/Recibo.mmd) · [Gráfico](diagramas/Recibo.svg)

## F05 · P2 · Dos rechazos 422 quedan sin prueba dirigida

**QA funcional y API** · B29, B32, B33, B34 · R08, R09 · RN15, RN32, RN38

Agregar dos variantes de 422. Aprobar una sucesora exacta bajo barrera y mostrar una oferta heredada con total fuera de rango.

PR22 se ejecuta en B32. Usar una oferta con v1 exacta, reserva y v2 enviada exacta con permiso propio vigente. Activar la barrera, recuperar ZEN, releer versión y aislar la barrera como única causa de rechazo. E02_12 aprobar debe dar 422 sin tocar la versión, reserva ni decisión pendiente. Tras rechazar v2, aprobar otra aproximada sin llegada mantiene Oculta. Sólo una orden de mostrar con los demás controles válidos permite volver a exhibir.

PR11 en R09 utiliza una oferta anterior, oculta, disponible y válida en todo salvo un total por encima de 9.999.999.999.999.999,99 tras redondeo. Con permisos y ZEN vigentes E02_13 mostrar da 422 sin mutación. E04_01 la excluye de lista y mapa. E04_02 da 404 para ficha y QR. Conservar las comprobaciones de envío y aprobación de RN32. No confundir estos dos rechazos con el descarte de AC9.

**Comprobación local**

PR22 exige 422 de aprobación. PR11 incluye E02_13. Doce bordes decimales cotejados.

**Para aceptar en el sistema integrado**

Aislar cada causa. Mantener reserva y barrera. Verificar que el exceso no aparece en ficha, mapa, lista ni QR.

Pruebas asociadas · PR22 y PR11

**Origen en la auditoría S5**

Resolucion.md 109 y 256. Aceptacion-43.csv, PR22, PR08, AC7 y PR11. Pruebas-dominio.csv. E02_12 y E02_13.

## F06 · P2 · La restauración no exige repetir toda la consulta

**Operación y QA** · B38, B94, B57 · R10, R12, R13 · RN23, RN47, RN48

Repetir el tramo de lectura y copia de AC7 tras restaurar. Adjuntar evidencia separada para la preparación inicialmente preparada y la habilitada.

B38 y AC7 definen en R10 dos casos, uno con preparación todavía preparada y otro ya habilitado. Conservar ID, autor, agencia, versión y clave de habilitación cuando exista. B94 repite los casos con la candidata de recuperación en R12. Partir de una copia anterior a la baja, reconciliar primero los hechos posteriores y mantener aislamiento durante la comprobación.

En PR46 recuperar como autor vigente mediante E04_05. Exigir 200 caducada sin texto ni URL en ambos casos. E04_06 copiar con clave nueva devuelve 409 sin material. Para la que había sido habilitada repetir además la clave original con el mismo resultado de denegación. Verificar ausencia de nuevos efectos. Adjuntar las dos constancias a Conciliacion-PR46 junto con el expediente de baja y descarte. Cualquier omisión o diferencia bloquea B94 y B57. Comparar además las tres medidas D08 y renovar evidencia al cambiar de candidata.

**Comprobación local**

PR46 incluye E04_05 y E04_06 y dos evidencias diferenciadas en Conciliacion-PR46.

**Para aceptar en el sistema integrado**

GET propio 200 caducada sin material y copia 409 con clave previa y nueva en la habilitada. Si falta evidencia bloquear B94 y B57.

Pruebas asociadas · AC7 y PR46

**Origen en la auditoría S5**

Resolucion.md 164. AC7 y PR46 en Aceptacion-43.csv. control/Conciliacion-PR46.csv. B94 y Cobertura-80.csv.

## F07 · P2 · Un motivo puede carecer de texto legible

**API y producto** · B11, B29, B32 · R03, R08 · RN13, RN15, RN42

Exigir motivo con al menos una letra o cifra admitida. La validación del cuerpo antecede a las mutaciones de negocio.

Texto exige de 1 a 500 caracteres y al menos una letra A–Z, Ñ, vocal acentuada, Ü, su minúscula o una cifra 0–9. Los espacios, controles invisibles y signos solos no justifican una acción. Conservar el texto legítimo, incluidas tildes y puntuación. Este criterio lingüístico es una propuesta para el piloto en castellano. Antes de ampliar idiomas revisar el alfabeto de control.

Con identidad y acceso válidos, rechazar un motivo inválido con 400 antes de mutar, consumir la intención o crear actividad de negocio. Validar en E02_12 rechazar y reemplazar_borrador y en E02_13 retirar. Mantener los controles de pertinencia, autoridad y expediente en el dominio. La prueba estructural no acredita estos últimos.

**Comprobación local**

K12–23 quedan rechazados y K24–25 válidos. Se cubren ambos cuerpos.

**Para aceptar en el sistema integrado**

Rechazar K14–21 con 400 y sin efectos. Mantener K24 y K25 válidos. Conservar tildes y contenido legítimo.

Pruebas asociadas · AC6, AC9 y K12–25

**Origen en la auditoría S5**

Contratos.md 35, 216–217. Resolucion.md 70–74. Texto, CambioVisibilidad y DecidirRevision. K12–25.

## F08 · P2 · El texto revisado y el habilitado tienen límites distintos

**Producto y API** · B37, B38, B57 · R10, R13 · RN01, RN22, RN23, RN24

Unificar el límite en 2.000 caracteres. Preservar exactamente el texto y la URL revisados al habilitar.

Usar TextoComercial en Preparacion, su alta y Habilitacion. De 1 a 2.000 caracteres, con la misma comprobación de contenido significativo que los motivos. Revisar también operación, estado, precio o consulta, moneda y base cuando corresponda, zona y referencia. El saludo local no integra el material. La URL revisada debe ser exactamente el enlace habilitado. No truncar, agregar texto ni transformar separadores al copiar.

Fijar una única composición determinista por versión de candidata, revisión y canal. Antes de cambiar plantilla o canal, invalidar las preparaciones afectadas. Releer en primario y contrastar con la proyección revisada. Ante cambio de material caducar y devolver 409 sin contenido. Ante datos esenciales inciertos o una proyección interna inválida devolver 503 sin material. El cliente rechaza una salida que no coincida con su revisión. Incluir las correcciones en el reloj hasta habilitar una respuesta correcta.

Tras invalidar, la misma clave del alta no restaura contenido. La clave nueva de copia tampoco revive la anterior. Una clave nueva de alta con versión comercial vigente y oferta elegible puede crear otra preparación con ID distinto. Cancelar sigue sin entregar material.

**Comprobación local**

K28–29 y K32–33 rechazados. K30–31 válidos. PR10 compara contenido.

**Para aceptar en el sistema integrado**

Probar 2.000 y 2.001 caracteres, sólo blancos y discordancia comercial. Sólo la primera habilitación correcta finaliza el reloj.

Pruebas asociadas · PR10 y K26–35

**Origen en la auditoría S5**

modulos/E04.md, Qué se mide. Preparacion, PreparacionCreada y Habilitacion. PR10 y K26–35.

## F09 · P3 · La tabla de procedencia dirige a la versión anterior

**Coordinación documental** · B57 · R13 · RN47

Indicar S6 como única referencia operativa en las instrucciones de uso. Conservar rutas y huellas originales para reproducir los antecedentes.

Para implementar usar exclusivamente las vistas R14-S6 de esta carpeta. Las rutas y huellas de las entregas anteriores se conservan como antecedentes sin vigencia operativa. En caso de desacuerdo dentro de S6 detener el caso y corregir todas las vistas antes de aceptarlo. El inventario incluye cada archivo salvo el propio índice. Verificar la integridad del ZIP por archivo.

**Comprobación local**

Fuentes y huellas cotejadas. Las indicaciones operativas de Procedencia remiten a S6.

**Para aceptar en el sistema integrado**

Cotejar fuentes, enlaces e inventario. Verificar por contenido la copia empaquetada y mantener los documentos históricos.

Pruebas asociadas · Inventario y procedencia

**Origen en la auditoría S5**

LEEME.md 59. control/Procedencia.csv filas 2–19. evidencia/Versiones-27.csv.

## Antecedentes que conserva el piloto

| Serie | Alcance | Matriz |
| --- | --- | --- |
| S5-A02–10 | Los recibos de relevo se actualizan en F04. | [Diez antecedentes](trazabilidad/Cierre-A10.csv) |
| H01–09 | Incluidos H02 y H08 en recuperación. | [Matriz H](trazabilidad/Cierre-H09.csv) |
| S05 y N01–11 | N06 bajo el perfil de formato actual. | [Matriz N](trazabilidad/Cierre-12.csv) |
| S01–20 | Auditoría inicial. | [Resolución inicial](trazabilidad/Resolucion-20.csv) |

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

[Mermaid editable](diagramas/Relevo.mmd) · [Gráfico](diagramas/Relevo.svg)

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

[Mermaid editable](diagramas/Reintento.mmd) · [Gráfico](diagramas/Reintento.svg)
