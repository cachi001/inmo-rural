# Resolución de los nueve hallazgos · R14-S4

**Propuesta para Romero · Arquitectura R3.** Los once acuerdos siguen pendientes. Esta edición especifica el piloto y no habilita su inicio.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

N06 y H01 se resuelven con el mismo cambio. Se conservan los controles anteriores, incluido S05. Cada resultado de diseño se distingue de la aceptación de producto. Los ejemplos, los nuevos procedimientos internos y las correspondencias entre versiones son propuestas de implementación pendientes de comprobación.

[Acciones y criterios](trazabilidad/Cierre-H09.csv) · [Comprobación local](control/Verificacion-H09.csv) · [Controles de la edición anterior](trazabilidad/Cierre-12.csv) · [Comparación del libro](control/Comparacion-N06.csv)

| ID | Prioridad | Hallazgo | Sprints | Prueba |
| --- | --- | --- | --- | --- |
| H01 | P1 | El libro admite rondas en orden inverso | R13, R14 | N06 · Y32/33/35/45/47–50 |
| H02 | P1 | La precisión exacta exige un permiso sin fuente definida | R02, R05, R08, R09, R12 | OP-P · PR23 y PR08 |
| H03 | P1 | La regla de agencia activa deja ambigua la reactivación | R03, R04, R09 | AC4 y PR03 |
| H04 | P2 | Un campo obligatorio puede contener sólo espacios | R04, R07, R08 | Q27–30 · AC4, AC8, PR21 y AC9 |
| H05 | P2 | La preparación no identifica qué versión compara | R08, R10 | PR10 y AC7 |
| H06 | P2 | R08 mezcla entrega de tareas y prueba integrada | R08, R13 | PR21 y PR22 · secuencia R08 |
| H07 | P2 | Dos pruebas de reserva necesitan pasos adicionales | R08, R13 | PR05, PR06 y AC9 |
| H08 | P2 | El respaldo externo del descarte necesita una clave operativa | R04, R08, R13 | OP-D · AC9 |
| H09 | P3 | El filtro por módulo omite participantes de las pruebas | R04, R13 | Participacion-43 · AC1 |

## H01 · P1 · El libro admite rondas en orden inverso

**Producto y QA** · B61, B63, B64 · RN02, RN47

Cotejar cada inicio con los fines anteriores del mismo caso y no sólo con la fila previa. Mantener historia y errores.

La unidad de comparación es el código de caso, no la propiedad. La ronda conserva sus dos filas contiguas y respeta el orden asignado. Los dos métodos se ejecutan el mismo día, sin solape. La primera hora de cualquier ronda posterior debe ser igual o posterior al último fin registrado para el mismo código. Comparar fecha y hora local, incluso con casos intercalados. Se permite pasar al día hábil siguiente. Registrar horas a resolución de un segundo. Ante una ambigüedad de horario, cotejar la bitácora con Romero antes de validar.

En Intentos, L valida el par y comprueba por código si hay una fecha previa mayor o un fin posterior al inicio en la misma fecha. Se usan todos los registros anteriores del código. R verifica segundos. Una anomalía marca Revisar y bloquea el conjunto de Casos para que la comparación no descarte silenciosamente intentos. Control C24 indica Corregir datos. Detener prevalece ante un incidente crítico. Corregir sólo con respaldo y conservar la versión anterior. Un cambio de consigna exige justificar y repetir ambos métodos. No alterar la historia para alcanzar la meta.

| Caso | Situación | C24 esperado |
| --- | --- | --- |
| Y32, Y33 | Ronda 2 anterior en la misma fecha | Corregir datos |
| Y35 | Ronda 2 en el día previo a la ronda 1 | Corregir datos |
| Y48 | Solape de un segundo con once casos intercalados | Corregir datos |
| Y49 | Ronda 3 anterior a la segunda | Corregir datos |
| Y45, Y47, Y50 | Orden válido, límite exacto o tercera ronda posterior | Evaluar con Romero en base sintética completa |

**Criterio de cierre**

Las inversiones y el solape bloquean C24. El contacto exacto de horas y la secuencia válida conservan la posibilidad de evaluar.

**Evidencia local**

Y17/32/33/35/48/49 bloqueados. Y45/47/50 válidos. 58 escenarios anteriores idénticos.

**Pendiente en producto**

Ratificar reloj, consignas, calendario, errores y costos de D10 con Romero.

## H02 · P1 · La precisión exacta exige un permiso sin fuente definida

**Producto, datos y API** · B12, B22, B23, B29, B33, B94 · RN10, RN12, RN38

R acredita en el primario permiso_precision para agencia, revisión y entrada antes del PUT. No confundir con confirmación, llegada o difusión.

OP-P es el procedimiento interno propuesto para R en el entorno aislado. Reutiliza la identidad, la autorización local y la transacción de la API. Usa un comando operativo restringido, sin agregar una ruta HTTP abierta, otro motor ni acceso directo de personas a SQL. El alta se implementa con B22 y B23. La baja integrada con E02_13 se verifica en B32. El registro de verdad es permiso_precision en el primario. La planilla de control sólo referencia evidencia del ensayo.

1. O, S asignado o R carga una zona y propone la entrada de una revisión en borrador con E03_02, manteniendo precisión aproximada, confirmar_entrada falso y permitir_llegada falso. La propuesta queda privada. El respaldo de precisión se tramita antes del PUT exacto y es independiente de E02_10.
2. R verifica la fuente y solicita OP-P alta con clave, versión de concurrencia, agencia, revisión, referencia del documento e intervalo. El servicio comprueba vínculo activo de R, pertenencia a la oferta, borrador editable, entrada propuesta y plazo. Toma entrada del primario, responsable de la sesión y registrada_en del servidor. Registrar una sola fila por agencia y revisión, comando y actividad en una transacción. No escribir el documento ni el punto en trazas. Devolver confirmación privada, clave y versión actualizada de oferta. Misma clave e intención sólo reconcilian. Una segunda constancia distinta exige nueva revisión.
3. El PUT exacto posterior de R usa la versión actual. Verificar en la misma transacción agencia, revisión, entrada idéntica en SRID 4326 y fecha de servidor en [desde, hasta), con revocada_en nulo. Un permiso de otra agencia no se busca ni se revela. Con recurso local y permiso ausente, no iniciado, ajeno al punto, vencido o revocado devolver 422. Un recurso ajeno sigue sujeto al control de acceso. Con primario incierto devolver 503. Un cuerpo válido no crea la constancia. La navegación requiere además permitir_llegada verdadero. Guardar lugar invalida el permiso de difusión previo, nunca la prueba ya verificada para la misma entrada. Tras el cambio R debe confirmar difusión sobre el contenido final.
4. Al enviar, aprobar, mostrar, recuperar, copiar o entregar contenido exacto revalidar el respaldo. No deducir vigencia de Redis, un QR, el lote ZEN o el estado previo. Si se modifica o sustituye la entrada respaldada, no trasladar la autorización. Para otra entrada usar nueva revisión. Si la anterior es pública y existe riesgo, proteger primero.
5. OP-P baja de R exige motivo y versión actuales. Marcar revocada_en, revocada_por y motivo_revocacion juntos. Si la revisión respalda la oferta pública exacta, aplicar en esa transacción la barrera de E02_13, ocultar, incrementar contadores una vez y caducar preparaciones, incluso con reserva. Si sólo hay borrador, bloquear su exactitud sin afectar la versión pública independiente. La barrera de emergencia E02_13 puede activarse antes de completar el trámite de baja. Jamás depende de ZEN.
6. En el instante hasta, la lectura corta la precisión por la fecha incluso si el trabajador está detenido. Excluir de mapa y lista, denegar descarga y devolver 404 neutro en ficha y QR antes de exhibir antecedentes. Una retirada conserva 410 según el contrato. Ante incertidumbre devolver 503 sin material. En conciliación, un R registra la protección pendiente antes de cualquier reexhibición. Reabrir sólo tras aprobar una sucesora aproximada sin llegada y mostrarla expresamente. Una exacta posterior requiere respaldo nuevo. Conciliar permisos y bajas en B94 antes de abrir. Nunca asumir autorización para datos históricos.

[Fuente Mermaid](diagramas/Precision.mmd) · [Gráfico](diagramas/Precision.svg)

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

[Planilla de cotejo de OP-P](control/OP-P.csv). Registrar sólo referencias de ensayo. El dato geográfico queda en el primario y la fuente bajo custodia. El circuito interno no se ejecuta desde esta planilla.

**Criterio de cierre**

Mismo cuerpo y actor. 422 sin permiso vigente, 200 con respaldo válido. Al vencer o revocar, cortar y conciliar antes de reabrir.

**Evidencia local**

11 atributos, 4 relaciones y tabla de precedencia. T-S4-19/20 controlan la forma.

**Pendiente en producto**

Ejecutar alta, baja, corte y recuperación con R en PR23, PR08 y B94.

## H03 · P1 · La regla de agencia activa deja ambigua la reactivación

**Plataforma y API** · B13, B14, B16, B17, B33 · RN05, RN48

P recupera estado mínimo en suspensión y concilia sus órdenes administrativas. Reactivar requiere versión, R activo y control de vigencia y permisos.

El control común de membresía activa y agencia activa aplica a R, O y S en acciones comerciales. Clerk prueba identidad. El backend resuelve el contexto por acción, sin herencia entre perfiles. U sólo puede consultar su identidad y gestionar la propia invitación según su contrato. V consulta las tres rutas públicas de ensayo y no recibe contenido de una suspendida. La suspensión conserva inventario y corta accesos, procesamiento y preparaciones. Ninguna nueva lectura puede servir una respuesta vieja.

P requiere identidad verificada y facultad administrativa de plataforma sobre la agencia. E01_02 admite alta sin agencia previa. E01_04 responde a P exclusivamente con EstadoPlataforma, incluso en Activa. E01_03 devuelve la misma vista. Durante la suspensión sólo se admiten para P la lectura mínima, la conciliación ET_01 sobre sus propias E01_02 o E01_03 y el restablecimiento mediante E01_03. Mantener aislados el resto de los comandos y la cartera. R, O y S sólo reciben Agencia en E01_04 cuando la agencia y su vínculo están activos.

Si se pierde la respuesta a la suspensión, P consulta ET_01 con la clave original. Ausencia no prueba fallo. Reconciliar o repetir la intención antes de una orden distinta. Consultar E01_04 para obtener la versión vigente y luego pedir estado activa con motivo, clave nueva y X-Version-Esperada. La plataforma verifica localmente una identidad responsable habilitada con vínculo R vigente, permisos revisados y constancia del control. P no consulta cartera ni listados comerciales. Responder 409 por versión vieja, 422 si falta un requisito o 503 si la comprobación es incierta. Sólo después del control correcto pasar a Activa con 200. Recalcular elegibilidad por recurso, sin reabrir lo oculto, retirado o vencido ni restaurar preparaciones caducadas. La agencia B no cambia.

| Contexto | Permitido | Control de acceso |
| --- | --- | --- |
| P sin agencia previa | E01_02 | Alta con ID propuesto y R inicial verificado. |
| P con suspendida | E01_04, E01_03 y ET_01 propio administrativo | Sin marca ni cartera. E01_04 y E01_03 devuelven EstadoPlataforma. |
| R, O y S asignado | Acción comercial privada en agencia activa | Comprobar identidad y vínculo por acción. En suspensión bloquear. |
| U | E01_01 y E01_10 según contrato | Sólo identidad e invitación propia. No habilita comercio. |
| V | E04_01 a E04_03 en agencia habilitada | No exponer resultados de una suspendida. |

**Criterio de cierre**

P no lee cartera. Verificar 409, 422 y 200, continuidad de B y bloqueo de A hasta reactivar.

**Evidencia local**

El esquema mínimo admite el ejemplo acotado y rechaza contacto. AC4 exige conciliar antes de reactivar.

**Pendiente en producto**

Verificar la selección por perfil y la suspensión efectiva de A con B operativa.

## H04 · P2 · Un campo obligatorio puede contener sólo espacios

**API y QA** · B16, B26, B29, B32 · RN06, RN14, RN15

Texto exige al menos un carácter distinto de blanco. Validar motivo o evidencia antes de efectos. Verificar el respaldo en dominio.

En todos los campos Texto, exigir entre 1 y 500 caracteres y al menos uno significativo fuera del conjunto de blancos del patrón. Tratar espacio ordinario, tabulación, salto de línea, espacio no separable, U+0085, U+200B y U+FEFF como blancos a estos efectos. Con identidad y acceso válidos, una ausencia obligatoria o sólo blancos da 400 antes de crear hechos de negocio. Q27–Q30 se convirtieron en T-S4-01 a T-S4-12. Cada familia prueba espacios, mezcla de blancos y una referencia de forma válida. Una referencia significativa no prueba vigencia, autenticidad ni alcance.

**Criterio de cierre**

Cuatro cuerpos con blancos y sus variantes de tabulación fallan en forma. Probar 400, ausencia de efectos y referencias válidas.

**Evidencia local**

Ocho cuerpos de blancos inadmisibles y cuatro respaldos válidos por forma.

**Pendiente en producto**

Demostrar 400 sin persistencia. Cotejar fuente real y vigencia.

## H05 · P2 · La preparación no identifica qué versión compara

**Producto y API** · B29, B37, B38 · RN22, RN23

version_oferta de preparación representa version_comercial. Distinguir la revisión pública y la versión de la propia preparación.

La versión de concurrencia Oferta.version cambia con toda mutación del agregado, incluso privada. Se usa en las cabeceras de escritura de oferta y en Revision, Ubicacion, VistaPrevia, Reserva y Cierre cuando exponen version_oferta. Oferta.version_comercial aumenta una sola vez por cambio de material o elegibilidad pública de la oferta. No aumenta por abrir, editar, enviar o rechazar un borrador sin impacto público.

E02_06 aporta ambos contadores. Sólo Preparar.version_oferta, Preparacion.version_oferta y preparacion.version_oferta toman el valor de Oferta.version_comercial. E04_04 coteja ese valor al preparar, devuelve 409 ante desfase y captura la revisión pública. E04_06 usa X-Version-Esperada de la propia preparación. Una copia válida incrementa su versión y pasa a Habilitada. Cada nueva lectura o copia relee la revisión pública, versión comercial, disponibilidad, visibilidad, agencia, habilitación del actor, permiso exacto, canal y derechos de imagen en el primario, también al reintentar. Un actor sin autorización no obtiene contenido. Un fallo de lectura indispensable devuelve 503.

Al publicar otra revisión, modificar precio publicado, ocultar, proteger, retirar, mostrar, reservar, liberar o cerrar, actualizar el contador comercial y caducar las preparaciones previas en la transacción. Cambios externos a la oferta, como suspensión, cambio de canal institucional o baja de imagen, invalidan todas las preparaciones afectadas aunque no cambie el contador de la oferta. Un vencimiento por reloj se proyecta en lectura sin escribir. La reactivación no revive material inválido. Una invalidación persistida incrementa la versión de preparación una sola vez. Con autor autorizado, E04_05 da 200 caducada sin texto ni url y E04_06 copiar da 409 sin contenido incluso con una clave previa. Una cancelación tampoco entrega material. ET_01 sólo concilia el resultado mínimo.

| Objeto | Versión que se compara | Ejemplo de PR10 |
| --- | --- | --- |
| Guardar edición privada | Oferta.version, concurrencia de la oferta | 12 pasa a 13. La comercial sigue en 7. |
| Preparar o recuperar | Oferta.version_comercial y revision_publica_id | E04_04 recibe version_oferta 7. La edición privada aislada conserva la preparación. |
| Habilitar copia | Preparacion.version en cabecera y comprobación de vigencia pública | Se revalida la oferta, la precisión y los derechos. La copia local no acredita envío. |
| Cambio comercial | La aprobación con nuevo precio incrementa version_comercial | 7 pasa a 8. GET propio 200 caducada. Copiar 409 sin texto ni URL. |

**Criterio de cierre**

Una edición privada conserva el material. Precio publicado, reserva, revocación o vencimiento invalidan. GET 200 sin contenido y copia 409.

**Evidencia local**

Unívoca correspondencia con el contador comercial y distinción de la cabecera de preparación.

**Pendiente en producto**

Ensayar concurrencia 12, comercial 7, cambio privado y baja de derechos en el primario.

## H06 · P2 · R08 mezcla entrega de tareas y prueba integrada

**Coordinación y QA** · B28, B29, B32, B57 · RN08, RN15, RN47

B28 entrega la previa. B29 acredita PR21. B32 acredita PR22 sin condicionar el inicio a evidencia futura.

R08 mantiene el orden B28, B29, B30, B31 y B32. B28 entrega la previa con pruebas de forma y faltantes. Con ella B29 ejecuta PR21 completo y acredita la reutilización de foto. B29 no exige PR22 para entregar. B30 prueba la carrera y PR06, y B31 comprueba el cierre y la reoferta internamente. B32 integra E02_13 y completa PR22, PR05 y AC9 al final del sprint. B31 prepara el escenario de cierre de AC9. B32 depende de B31 y acredita AC9 completo. El cierre de R08 exige ambas partes. PR39 y PR40 quedan en R09. B57 repite la integración con la candidata en R13.

**Criterio de cierre**

Recorrer las tareas en orden y exigir las dos pruebas al cerrar R08. Repetir en B57.

**Evidencia local**

PR21 queda en B29 y PR22 en B32. B28 no exige el ciclo integrado como condición de inicio.

**Pendiente en producto**

Acreditar ambas integraciones al salir de R08 y repetir en B57.

## H07 · P2 · Dos pruebas de reserva necesitan pasos adicionales

**QA y API** · B30, B32, B57 · RN25, RN48

Tras reservar, ocultar y liberar. Repetir reserva con la clave original y después cambiar la oferta en la ruta.

PR05 ejecuta primero la carrera sobre una publicada disponible, luego la ocultación con la versión resultante y por último la liberación por R con la versión actual. O no libera. En PR06 conciliar por ET_01 antes de reintentar. Misma persona, agencia, clave e intención devuelven el mismo identificador aunque la operación ya haya avanzado la versión. Cambiar a otra oferta propia y disponible en la ruta, con versión válida y cuerpo confirmado verdadero, da 409 por intención distinta. No reservar la segunda oferta. Cambiar confirmado a falso o añadir campos con clave nueva da 400 por forma.

**Criterio de cierre**

Una reserva al competir. Liberar mantiene Oculta. Misma intención conserva ID. Otra ruta válida 409. Cuerpo inválido 400.

**Evidencia local**

Se explicitan la ocultación y las dos rutas. Sólo confirmado verdadero es válido.

**Pendiente en producto**

Probar carrera, conciliación y 409 con intención distinta sin segunda reserva.

## H08 · P2 · El respaldo externo del descarte necesita una clave operativa

**Operación y datos** · B18, B29, B32, B57 · RN42, RN48

El custodio indexa el motivo externo por agencia, persona y clave. El servicio relaciona esa clave con comando.id y actividad.

OP-D se aplica al descarte sin revisión. El responsable R custodia el motivo en el registro externo restringido de la agencia. Antes de enviar, preparar el respaldo con agencia, persona_id de E01_01, Idempotency-Key, oferta, operación E02_13, acción retirar, folio y fecha. La clave única del registro es (agencia_id, persona_id, clave). No copiar el motivo a planillas compartidas ni a actividad, telemetría o resultado de API. El ejemplar externo conserva el motivo y el cotejo con el pedido. El folio nunca es la clave de otra agencia.

R coteja la constancia preparada y la versión antes de ejecutar. El adaptador operativo de la API comprueba por la clave compuesta un respaldo preparado e inmutable de esa intención y motivo, sin almacenar el texto en SQL. Falta o diferencia da 422. Si la consulta no es fiable, 503 y sin descarte. Si existe un comando confirmado, conciliar el resultado verificando identidad e intención antes de tratarlo como una acción nueva. El registro externo es una dependencia de este descarte y no condiciona el retiro de una publicación con revisión ni la protección de ubicación.

En el commit local conservar comando con su clave y una sola actividad oferta_descartada enlazada por comando_id. Si no hay revisión no crear publicacion. Con borrador existente conservar la revisión inmutable y el evento editorial. Tras la confirmación, R actualiza el estado externo y referencia el resultado mínimo. El registro externo y SQL no forman una única transacción. Si se pierde la respuesta, el autor con permiso consulta ET_01 y coteja recurso_id y versión. Si falta el resultado, mantener pendiente y reintentar con idéntica clave. El custodio autorizado reconcilia el folio mediante la clave compuesta sin exponer comando.id al cliente. Si el autor perdió acceso, escalar a conciliación operativa, sin otorgar acceso a terceros a ET_01. En B94 verificar que el mismo folio corresponde a un hecho y no rehacer el descarte.

[Planilla de conciliación OP-D](control/OP-D.csv). No anotar motivos libres ni identidades reales en copias compartidas. El expediente de prueba se delimita en [Arquitectura R3](Arquitectura-R3.md).

**Criterio de cierre**

Recuperar un único respaldo y una actividad tras perder la respuesta. Sin publicación ficticia ni texto en telemetría.

**Evidencia local**

La clave de la persona y la agencia identifica la constancia sin exponer el ID interno.

**Pendiente en producto**

Consultar un folio único tras respuesta perdida y ensayar indisponibilidad.

## H09 · P3 · El filtro por módulo omite participantes de las pruebas

**QA y documentación** · B17, B57 · RN47

Conservar el alcance funcional y derivar la participación API de cada caso. Módulos es la unión para filtrar regresiones.

Mantener Módulos como unión de responsabilidad funcional y unidades que aportan operaciones. La primera se conserva del caso de origen. La segunda se deriva por ID de Matriz-80. En la hoja Pruebas filtrar E para regresión, Q para función o R para API. La columna Integración prevista manda sobre el sprint de la tarea de referencia cuando son diferentes. AC1 conserva su prueba de exclusión aunque no invoque una ruta habilitada. Repetir los 43 casos en B57 y guardar versión, responsable, resultado y evidencia de la misma candidata.

**Criterio de cierre**

E05 incluye PR40. E07 incluye PR10 y PR21. Conciliar todas las operaciones. Mantener AC1 aun sin ruta activa.

**Evidencia local**

169 enlaces a 49 operaciones. Las 43 uniones incluyen sus participantes y AC1 conserva la exclusión.

**Pendiente en producto**

Aplicar los filtros al ejecutar B57 y adjuntar resultados de la misma candidata.

## Continuidad de S05 y N01–N11

| ID | Resolución que se conserva | Tareas | Controles |
| --- | --- | --- | --- |
| S05 | En una copia por candidata, registrar en Actas las referencias externas de D12 A y B, B59, D17 Romero y D17 titular con la versión y los lotes que cada acta acepta. Comparar contra Candidata y las 18 observaciones de RN08. Las referencias de las dos firmas deben ser distintas tras normalizar. Un cambio de versión o lote exige nueva copia, repetir evidencia y renovar actas antes de B61. El libro orienta la revisión humana. | B57, B59, B61, B94 | X04–X10, X31, X41–X44, X50, X51–X54 · PR46 sólo recuperación |
| N01 | RN28 y RN50 son controles manuales vigentes del piloto. RN28 exige custodio, acceso por función y retiro documentado de muestras anónimas. RN50 exige la misma candidata y actas vigentes hasta B61. Sólo el CRM B44 y la habilitación de tráfico D18 se mantienen diferidos en estas dos reglas. | B13, B17, B57, B59, B61 | Filtro de reglas y X06–X07 |
| N02 | En PR22 usar cuatro ofertas independientes de tipo admitido, con versión vigente, sin reserva, con R habilitado y sin barrera previa. Una oculta para mostrar y tres publicadas para ocultar, retirar y proteger ubicación. Con lote ilegible sólo mostrar consulta RN08 y devuelve 503 sin cambio. Las otras tres devuelven 200 y quedan oculta, retirada y oculta con barrera. | B29, B32, B78 | PR22 |
| N03 | Una preparación habilitada caduca ante vencimiento o pérdida de vigencia por versión, disponibilidad, precisión o derechos. E04_05 autorizado devuelve 200 con estado caducada sin texto ni url. El GET proyecta ese estado sin escribir. La mutación invalidante registra la caducidad y aumenta versión cuando corresponde. E04_06 no reproduce una copia vencida ni al reintentar la misma clave. Requiere nueva preparación. Una copia local anterior no puede retirarse. | B37, B38 | PR10, AC7, T-S3-04/05 |
| N04 | Descartar significa E02_13 con accion retirar y motivo desde Borrador disponible. Sólo R, con versión y clave. Puede no existir revisión. Cambiar a Retirada y conservar referencia, comando y actividad de oferta descartada en una transacción. Sin revisión no insertar publicacion ni simular una FK. Si hay borrador, conservarlo inmutable y registrar retirar con su ID. Con revisión enviada, resolverla antes o devolver 422. Repetir la misma intención no duplica el hecho. La referencia retirada responde 410 neutro. | B18, B29, B32 | AC9, PR40, T-S3-06/07 |
| N05 | Supuesto D04 pendiente. En casa admitir total informado o consulta expresa. Con base ha, aun con ofrecida_m2, conservar borrador y devolver previa con base_no_admitida sin ficha. Enviar, aprobar o mostrar falla con 422. Campo y lote pueden usar ha con ofrecida confirmada. El backend calcula, sin sustituir cubierta ni terreno. max_ha excluye casas y bases no comparables, max_total compara importes conocidos. Mapa y lista comparten resultado. | B20, B28, B34, B90 | PR11, PR24, PR21, T-S3-01/02/03 |
| N06 | Supuesto D10 pendiente. Completar diez días hábiles distintos y verificados, con fecha y evidencia diaria. Registrar inicio y fin de cada intento, método, ronda, acierto, errores, segundos, minutos de ambos equipos y motivo si se repite o sustituye. Conciliar duración y jornada. Repetir ambos métodos, conservar errores y esfuerzo. Referencias de par únicas tras normalización. Un agregado manual sin fechas no acredita la muestra. Cada ronda empieza después o al final de las anteriores del mismo código. Una inversión impide evaluar. | B61, B63, B64 | X11–X22, X44, X55–X57, Y32, Y33, Y35, Y45, Y47–Y50 |
| N07 | PR36 usa en R07 datos sintéticos precargados en B12 con una revisión histórica aprobada y un solo borrador de la misma oferta. La foto histórica ya autorizada se asocia al borrador, sin alterar la histórica. Probar la carga nueva en el borrador por separado. En R08 completar el ciclo real de aprobación y copia por E02_12 y E02_08. En R09 comprobar PR39. El origen de archivo es inmutable y foto_revision identifica cada destino. B29 completa PR21 con la previa entregada por B28. | B12, B26, B86, B88, B28, B29 | PR36, PR39, AC8, PR21 |
| N08 | E03_02 verifica identidad y agencia antes del cuerpo. En un contexto autorizado para acceder, 400 si el cuerpo es inválido, 403 si O o S intenta confirmar o habilitar llegada con cuerpo válido y 422 para punto público derivado del privado o falta de permiso exacto de dominio con cuerpo válido de R. Exacta confirmada por R sin navegación admite 200 con permiso y permitir_llegada falso. Nunca proyectar llegada en ese caso. | B22, B23, B29 | PR08, PR23, T-S3-08/09 |
| N09 | En R08 B30 y B31 comprueban proyecciones internas. En R09 B33 y B89 ejecutan PR03, PR04, PR08, PR14, PR39 y PR40. Comprobar 404 oculta, 410 retirada, estado mínimo al reservar o cerrar, referencia nueva sin redirección y descarga revocada. Repetir sobre la candidata en B57. | B30, B31, B33, B57, B89 | PR03, PR04, PR08, PR14, PR39, PR40 |
| N10 | E01_13 admite accion perfil de Activa a Activa por R, con perfil nuevo, motivo, clave y versión. Verificar el último responsable dentro de la transacción. Ausencia del perfil requerido da 400, versión obsoleta 409 y origen o degradación no permitidos 422. Los cambios rigen en la siguiente solicitud. | B13, B16, B17 | AC5, PR02, T-S3-10/11 |
| N11 | AC3 verifica once referencias, dos canales y retorno manual. PR46 acredita recuperación. S05 se comprueba en Actas y Simulaciones. S06 se prueba con Jornadas, Intentos y Casos. S08 requiere Agenda y disponibilidad humana ratificada. Una evidencia parcial no acredita los demás controles. | B57, B60b, B61, B63, B64 | S05, S06 y S08 · Evidencias.csv |

[Veinte antecedentes](trazabilidad/Resolucion-20.csv) · [Controles heredados](control/Verificacion-12.csv). Las filas de S1 y las pruebas de S2 y S3 se conservan como antecedentes. Ninguna implica una firma.
