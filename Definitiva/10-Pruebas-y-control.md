# Pruebas, aceptación y control

Perfil R14-S6. Las once decisiones siguen pendientes: esto no autoriza el piloto.

## Criterios para B57

A01–A10 se demuestran con sus límites. Las filas A11–A15 verifican exclusiones o recorridos acotados. La carga manual y la copia local no habilitan CRM, envío o portales.

| Criterio original R3 | Tratamiento | Resultado que verificar en B57 | Trabajo de apoyo | Pruebas relacionadas | Límite |
| --- | --- | --- | --- | --- | --- |
| A01 · Aislar las inmobiliarias | Pilotar | Usar la misma referencia en dos agencias. Tras revocar el vínculo en A se deniega la siguiente operación allí. B sigue operativa sin cruces de información. O no cierra y S no obtiene derechos por tener cuenta. Revocar A conserva B. Verificar reactivación y denegación según estado. Cambio de perfil y custodia incluidos. AC4 exige estado mínimo para P y prueba de recuperación sin abrir la cartera. Validar la proyección por perfil y origen de persona_id. En suspensión conciliar avisos de baja sin ampliar derechos comerciales. | B14, B15, B16, B17, B91, B32, B33 | PR01, PR02, PR20, PR34, PR43, AC4, AC5, AC9, PR03 | No habilitar el acceso distribuido por esta prueba. |
| A02 · Validar la cartera inicial | Pilotar | Exigir once referencias con fuente, permiso y vigencia o motivo de ocultación. Validar también sin conexión. La ficha de 188 ha con datos dudosos queda oculta. Confirmar retiro de muestras con RN28. | B01, B02, B56, B17 | AC3, AC1 | No acreditar una migración productiva ni cargar interesados. |
| A03 · Cargar y revisar una oferta | Acotar | Cargar manualmente. El precio ambiguo no se publica. Distinguir precio total, por hectárea y a consultar. Al guardar sobre una versión antigua, informar el conflicto. Campo con ofrecida, casa con cubierta y lote con fracción y superficie confirmadas. Precio informado o consulta expresa. Validar los seis tipos. Casa por ha no se difunde. Descartar sin revisión por retirar. Reemplazar sólo el borrador sin tocar la oferta. Cotejar el recibo tras un segundo reemplazo. | B05, B18, B20, B21, B28, B32, B29 | PR11, PR21, PR29, AC6, AC9 | Excluir extracción de avisos pegados y sugerencias automáticas. |
| A04 · Ubicar sin revelar el acceso | Pilotar | Editar polígono sin mover entrada. En zona aproximada comprobar que ficha, descarga y respuesta omiten coordenadas privadas. Sin entrada confirmada no se navega al acceso. Aproximada salvo autorización de R para entrada exacta confirmada. Comprobar barrera luego de restaurar. Distinguir forma, rol, permiso y navegación. Cotejar permiso_precision por entrada en primario. PR23 y PR08 prueban baja, vencimiento y ausencia. Proteger con revisión enviada y reserva activa. Rechazar la sucesora exacta mientras rija la barrera. | B08, B22, B23, B24, B25, B32, B33 | PR08, PR09, PR23, PR41, AC7, PR46, PR22, PR03 | No certificar superficies ni accesos por inferencia geométrica. |
| A05 · Preparar material autorizado | Acotar | Comprobar portada, orden, permiso vigente y revocación de fotos. Bloquear originales públicos y copias no autorizadas. Una revisión modificada obliga a revisar la respuesta. Aceptar ficha textual autorizada sin portada. Cortar la descarga tras revocación. Revocar en Pendiente y validar revisión de origen. PR36 parte de una histórica y un solo borrador. | B26, B27, B86, B88, B12, B28 | PR14, PR29, PR36, PR37, PR38, PR39, PR45, AC8, PR21 | No acreditar producción de piezas ni video. |
| A06 · Autorizar la publicación | Pilotar | R registra aprobación por revisión y agencia. Edición o rechazo conserva la publicación anterior. Retiro invalida difusión. Sin RN08 se bloquea exhibir, nunca ocultar. RN08 sólo comunica faltantes. R confirma la versión. Mantener ocultación y retiro disponibles si ZEN falla. Previa sin ficha si falta evidencia. PR22 prueba mostrar desde oculta. La previa habilita B29. PR21 se completa en B29 y PR22 en B32 antes del cierre R08. Cotejar la salida literal de RN08 y su JSON por agencia. | B06, B28, B29, B32, B78, B82, B57 | PR03, PR04, PR21, PR22, PR30, PR32, PR40, AC6, AC7 | D12 sólo para RN08. D17 no autoriza producción. |
| A07 · Encontrar desde el mapa o la lista | Acotar | Comprobar que un campo de 50 ha a USD 2.000/ha entra con USD 100.000 y se excluye con USD 5.000. Mapa y lista coinciden y la lista tolera pérdida del mapa. No convertir moneda, comparar terreno con cubierta ni sumar stock por plano. Aplicar el total exacto y declarar unidades. Excluir casa en max_ha y mantener paridad. Excluir totales fuera de rango de la salida. Intentar mostrar el exceso heredado en una oferta oculta. | B05, B20, B34, B35, B55, B90 | PR11, PR24, PR41, PR42 | No validar coincidencias ni avisos a contactos. |
| A08 · Abrir una ficha de marca | Acotar | Abrir ficha y QR sin autenticación en el entorno de ensayo. Mostrar referencia, estado y datos autorizados. La baja no redirige a otra oferta. Revisar el enlace después del retiro. Al reservar mantener sólo estado en enlace visible. Una retirada no redirige. Rechazar la versión protegida. Verificar 410 en PR40. | B32, B33, B36, B89 | PR04, PR08, PR14, PR40, AC7 | Sin consulta identificada ni captación de datos del comprador. |
| A09 · Preparar texto y enlace para copia local | Acotar | Preparar texto y enlace para copiar o cancelar. Reservar desde otro teléfono antes de copiar y exigir bloqueo. Rechazar pedido, destinatario y acción de apertura de canal. Medir hasta texto y enlace correctos listos para copiar, incluidas correcciones. Sin abrir WhatsApp. Rechazar saludo y medir tras habilitar. Caducar incluso habilitada y conciliar intentos. Distinguir edición de borrador, versión comercial de oferta y versión de preparación en PR10. Perder 201 y repetir tras invalidación. Cotejar los textos significativos hasta 2.000 caracteres y probar la caducidad al recuperar. | B06, B07, B37, B38, B39, B63, B94 | PR10, AC2, AC7, PR46 | Sólo copia local, pendiente de confirmar en D05 y D10. No evaluar envío, recepción ni respuesta real. |
| A10 · Reservar, cerrar y volver a ofrecer | Pilotar | Reservas simultáneas producen un único resultado. Confirmar el cierre por USD 12.500,00, el permiso para consultar el importe y que una oferta de alquiler nueva conserva la venta anterior. R valida un cierre directo documentado y otro con reserva. O no libera ni accede al importe privado. Rectificar con motivo y conservar historial. PR40 completa la verificación de enlaces en R09. Ocultar antes de liberar en PR05. Probar cambio de ruta válida en PR06 y respaldo del descarte en AC9. Conciliar OP-D y un único hecho tras restauración. Rechazar los motivos invisibles antes de ejecutar. | B03, B04, B30, B31, B33, B89, B94, B32 | PR05, PR06, PR07, AC9, PR40, PR46 | No aprobar por extensión un informe mensual de operaciones. |
| A11 · Registrar un pedido y su responsable | Postergar | No admitir contactos, pedidos persistidos ni recontacto. Comprobar que las vías excluidas no reciban datos. | B17, B38 | AC1, AC2 | La denegación no acredita el CRM ni el seguimiento de interesados. |
| A12 · Explicar coincidencias y evitar repeticiones | Postergar | Conservar la comparación decimal para catálogo. Mantener RN31 y RN33 inactivas y sin generación de avisos. | B17, B20, B82 | PR11, PR24, PR30, AC1 | El cálculo del precio no aprueba coincidencias, deduplicación ni alertas comerciales. |
| A13 · Revisar la jornada | Postergar | Conservar la actividad y los cierres históricos, aun al volver a ofrecer. Probar que no se habilita el tablero comercial. | B17, B31, B87 | PR07, PR37, AC1 | La telemetría técnica no acredita el panel de gestión. |
| A14 · Controlar la planilla y los portales | Postergar | Ensayar una conciliación manual, documentar bajas por canal y probar la vuelta a la planilla. Una baja sin evidencia sigue pendiente. Titular y suplente por canal y plazo pendiente de ratificación. | B56, B60a, B60b | AC1, AC3 | La guía operativa no acredita importación, sincronización ni API de portales. |
| A15 · Probar un video con datos de la ficha | Opcional | Verificar que no se aceptan MP4 ni trabajos de video. | B17, B26 | AC1 | El ensayo de video sigue fuera del piloto y de su presupuesto. |

Controles de la planilla y la agenda. Las pruebas de B57 se repiten en la misma candidata. AC3 verifica once referencias, dos canales y retorno manual. PR46 acredita recuperación. S05 se comprueba en Actas y Simulaciones. S06 se prueba con Jornadas, Intentos y Casos. S08 requiere Agenda y disponibilidad humana ratificada. Una evidencia parcial no acredita los demás controles.

### Referencias de alcance

Casos de aceptación · Regresión

## Control de candidata

Abrir el libro · 270 simulaciones · Acta B64

Fuente Mermaid · Gráfico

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

### Cómo completar el libro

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

### Cómo reproducir los límites

| Escenarios | Procedimiento |
| --- | --- |
| X03 | Ejemplo positivo sin valor operativo. Simular V7, lotes A1 y B1 con cinco referencias distintas, todas las pruebas y acuerdos respaldados, sin incidentes, compromiso comercial y diez jornadas. Usar 100 y 70 segundos por método y 3 y 2 minutos de esfuerzo. Señal esperada Evaluar con Romero. |
| X31 y X54 | Usar Acta15 para Romero y Acta15 con un espacio final para el titular. Repetir también en Actas. C15 debe permanecer pendiente. Se recortan espacios ordinarios y se sustituyen espacios no separables antes de comprobar. |
| X42 y X43 | Cambiar sólo E9 a A2. Cambiar también I7:I15 de RN08 sin tocar el lote A1 de Actas. No se recupera la señal favorable. X51 y X52 prueban renovación parcial de D12 o B59 sin ambas D17. |
| X44 y X55 | Repetir una referencia con espacio final. Luego dejar nueve fechas verificadas y asignar todos los intentos a ellas, declarando diez en C16. Ninguno permite evaluar favorablemente. |
| X40, X56 y X57 | Conservar fallo y repetir ambos métodos. Verificar 200 y 140 s en el primer par y un error adicional. Sin motivo aparece Corregir datos. Una sustitución completa documentada, sin empeorar errores y manteniendo las metas, puede pasar a evaluación. |

La fecha y el horario se comprueban en contexto local. La jornada puede tener cero consultas si se acredita su observación completa. No convertir la ausencia de encuesta comercial en aceptación. Los datos simulados nunca se guardan como resultados reales.

### N06 y H01 · Orden de rondas

| Caso | Situación | C24 esperado |
| --- | --- | --- |
| Y32, Y33 | Ronda 2 anterior en la misma fecha | Corregir datos |
| Y35 | Ronda 2 en el día previo a la ronda 1 | Corregir datos |
| Y48 | Solape de un segundo con once casos intercalados | Corregir datos |
| Y49 | Ronda 3 anterior a la segunda | Corregir datos |
| Y45, Y47, Y50 | Orden válido, límite exacto o tercera ronda posterior | Evaluar con Romero en base sintética completa |

Simulaciones · Entradas sintéticas · Cómo repetirlas

### Validación de evidencia de S6

#### Precisión F01 · El control de RN08 admite códigos que ZEN rechaza

Mermaid editable · Gráfico

Resultados · Comparación con S5 · Cómo reproducir

## Los 43 casos de aceptación

### PR01 · Revocación con dos agencias

- **Versión:** Íntegra
- **Módulos:** E01, E02, E07
- **Tarea de referencia:** B17
- **Integración prevista:** R07
- **API aplicable:** E01_01, E01_13, E02_06, E07_04
- **Preparación y acción:** La cuenta está activa en A y B. Ambas agencias usan casa-10. R revoca el vínculo en A. Reutilizar la sesión y la conexión de datos.
- **Resultado exigido:** En A se deniega la siguiente petición y se conserva el historial. En B la cuenta puede continuar con su propio perfil.
- **Regresión:** R13
- **Estado:** Pendiente

### PR02 · Último responsable

- **Versión:** Adaptada
- **Módulos:** E01
- **Tarea de referencia:** B17
- **Integración prevista:** R04
- **API aplicable:** E01_13
- **Preparación y acción:** Hay dos responsables activos y cada uno intenta suspender al otro. Confirmar ambos comandos a la vez. También intentar dos degradaciones simultáneas de R.
- **Resultado exigido:** Una transacción se rechaza. La agencia conserva al menos una persona habilitada para administrarla. No degradar al último R. Una denegación por regla da 422, un conflicto de versión 409.
- **Regresión:** R13
- **Estado:** Pendiente

### PR03 · Cambios sin publicar

- **Versión:** Adaptada
- **Módulos:** E01, E02, E04
- **Tarea de referencia:** B29
- **Integración prevista:** R09
- **API aplicable:** E02_08, E02_12, E04_02, E01_03, E04_03, E01_04
- **Preparación y acción:** Una edición rechazada mantiene la revisión anterior. Consultar su enlace y comprobar que no aparece un efecto de seguimiento. Suspender también la agencia de prueba con P y reactivar tras controlar permisos. Con A suspendida, avisar la baja de otra ficha exacta. Probar reactivar antes y después de OP_P_BAJA por R activo.
- **Resultado exigido:** Rechazar la nueva revisión. El enlace conserva el precio publicado y no se genera aviso. La suspensión corta ficha y descarga sin alterar el inventario de B. Antes 422. Tras conciliar y verificar el resto, 200 con A activa. La ficha protegida sigue oculta y la descarga denegada.
- **Regresión:** R13
- **Estado:** Pendiente

### PR04 · Retiro al editar

- **Versión:** Íntegra
- **Módulos:** E02, E04
- **Tarea de referencia:** B32
- **Integración prevista:** R09
- **API aplicable:** E02_12, E02_13, E04_02
- **Preparación y acción:** Una oferta está oculta tras una emergencia. Existe una revisión a punto de aprobarse. Aprobar y leer el enlace anterior antes de autorizar mostrar.
- **Resultado exigido:** La nueva versión queda aprobada y oculta. El enlace responde 404 hasta mostrar con autorización vigente.
- **Regresión:** R13
- **Estado:** Pendiente

### PR05 · Dos reservas

- **Versión:** Adaptada
- **Módulos:** E02, E05, E08
- **Tarea de referencia:** B32
- **Integración prevista:** R08
- **API aplicable:** E05_02, E05_01, E05_03, E02_13, E02_06
- **Preparación y acción:** R y O reservan la misma versión en paralelo. Comprobar que O no libera. Con la versión resultante R oculta la reservada mediante E02_13, vuelve a leer la versión y libera con motivo.
- **Resultado exigido:** Una reserva y un evento, un éxito y un 409. Sin vencimiento automático. O recibe 403 al liberar. Tras ocultar y liberar, Disponible y Oculta, sin reabrir. AC9 cubre también consumo.
- **Regresión:** R13
- **Estado:** Pendiente

### PR06 · Confirmación perdida

- **Versión:** Íntegra
- **Módulos:** E05, ET
- **Tarea de referencia:** B30
- **Integración prevista:** R08
- **API aplicable:** E05_02, ET_01, E05_01
- **Preparación y acción:** Perder la respuesta tras reservar. Conciliar por ET_01 y repetir con misma clave, ruta, versión y confirmado verdadero. Con el mismo actor y agencia, reutilizar clave y cuerpo sobre otra oferta válida y disponible de igual versión. Probar falso y campo extra con claves nuevas. Consultar también la confirmación mínima.
- **Resultado exigido:** Recuperar el mismo ID sin repetir el efecto. Segunda ruta válida da 409 y queda libre. Cuerpo inválido da 400 sin escritura. ET_01 identifica la reserva, el 200 y la versión de oferta resultante.
- **Regresión:** R13
- **Estado:** Pendiente

### PR07 · Nueva oferta e historial

- **Versión:** Adaptada
- **Módulos:** E05, E08
- **Tarea de referencia:** B31
- **Integración prevista:** R08
- **API aplicable:** E05_04, E05_05, E05_06, E05_08, E05_07
- **Preparación y acción:** R cierra venta directa respaldada por USD 12.500,00. Reofertar alquiler. En ejemplos separados consumir reserva y completar una venta sin precio, luego rectificar con motivo. Intentar con O, con versión vieja, sin motivo y en alquiler.
- **Resultado exigido:** Sólo R consulta o rectifica. Mantener 12500.00 y la operación previa. Conservar monto anterior y nueva versión, rechazar los cuatro intentos indebidos. Alquiler con nueva referencia. No inventar reserva.
- **Regresión:** R13
- **Estado:** Pendiente

### PR08 · Acceso privado

- **Versión:** Adaptada
- **Módulos:** E02, E03, E04
- **Tarea de referencia:** B33
- **Integración prevista:** R09
- **API aplicable:** E03_03, E04_02, E04_03, E03_01, E03_02, E02_13, E02_12, E04_01
- **Preparación y acción:** Comparar acceso antes y después de mover contorno. Con ficha exacta publicada, retirar permiso desde otro teléfono, sin ZEN. Intentar mostrar la revisión vieja y consultar QR, mapa, descarga y ficha. Probar exacta autorizada con navegación desactivada. Repetir con permiso vencido, revocado y servicio de verificación indisponible. Con sucesora enviada verificar también E04_03 después de la baja.
- **Resultado exigido:** Corte inmediato. No confundir borrador con baja. Se rechaza la versión anterior aun tras reactivar ZEN. Reabrir sólo con nueva aprobación aproximada. Sin coordenadas privadas en respuesta ni foto. No aparece llegada ni enlace de navegación en ese estado. Con bloqueo, 404 neutro en ficha y QR. Si no se puede verificar, 503 sin material. Descarga denegada. No probar preparaciones en R09.
- **Regresión:** R13
- **Estado:** Pendiente

### PR09 · Parcela sin validar

- **Versión:** Íntegra
- **Módulos:** E02, E03
- **Tarea de referencia:** B28
- **Integración prevista:** R08
- **API aplicable:** E02_02, E03_03, E02_12
- **Preparación y acción:** Cargar dos lotes. En uno usar sólo un plano en píxeles sin confirmar la fracción. En el otro confirmar fracción y medida.
- **Resultado exigido:** No tomar píxeles como coordenadas ni deducir acceso o medida del plano. Bloquear el primero en revisión. Evaluar el segundo por separado.
- **Regresión:** R13
- **Estado:** Pendiente

### PR10 · Reserva durante la respuesta

- **Versión:** Adaptada
- **Módulos:** E02, E04, E05, E07, ET
- **Tarea de referencia:** B38
- **Integración prevista:** R10
- **API aplicable:** E04_04, E05_02, E04_06, E04_05, E02_13, E02_12, E07_05, E02_08, E02_06, E02_10, ET_01
- **Preparación y acción:** Preparar con oferta versión 12, comercial 7. Editar sólo borrador. Releer antes y después de copiar. Por separado publicar otro precio, reservar, revocar imagen, proteger o esperar vencimiento. Reintentar la copia con clave previa y nueva. Separar baja OP-P con sucesora enviada y expiración del permiso. Perder el 201, conciliar y repetir el alta antes y después de invalidar. Comparar texto y URL al habilitar. Probar límites y una nueva clave de alta con versión comercial actual.
- **Resultado exigido:** Borrador aislado conserva comercial 7 y contenido elegible. Ante invalidación, GET propio 200 caducada sin texto ni url y copia 409 sin contenido con ambas claves. Exigir nueva preparación y sumar correcciones. Reservada no admite preparar. ET_01 identifica la preparación y su versión inicial. Reintento vigente aún preparada da 201 y mismo ID. Caducada da 409 sin material, aun con la clave original. 2.000 válidos, blancos o 2.001 rechazados. Salida idéntica o bloqueo. Una alta nueva sólo si es elegible.
- **Regresión:** R13
- **Estado:** Pendiente

### PR11 · Precio por hectárea

- **Versión:** Adaptada
- **Módulos:** E02, E03, E04, E06
- **Tarea de referencia:** B34
- **Integración prevista:** R09
- **API aplicable:** E02_08, E04_01, E02_11, E02_12, E04_02, E02_13
- **Preparación y acción:** Probar 50 ha a USD 2.000/ha y 15.000 m² a USD 100,01/ha. Repetir con total 0,0001, consulta expresa, moneda y medida omitidas y dos límites simultáneos. Casa con y sin ofrecida, precio por ha, luego total y consulta. Probar el máximo de 16 enteros y dos decimales y el primer exceso. Con un registro heredado oculto, aislado y sin barrera, intentar mostrar el exceso con ZEN sano.
- **Resultado exigido:** 100.000 incluido hasta ese tope. 150,015 queda fuera de 150,01 y entra en 150,02. Visualizar 150,02. Omitir subcentavo sin inventar cero. 400 si faltan dependencias. Aplicar ambos límites sobre bases comparables. Casa por ha no se difunde. Únicamente importe total conocido participa en max_total. Sin casa en max_ha. Admitir el máximo. Previa con total_fuera_rango y sin ficha para exceso. Enviar o aprobar da 422. Sin publicación truncada. Mostrar da 422. Sin cambios. Lista y mapa excluyen, ficha y QR 404.
- **Regresión:** R13
- **Estado:** Pendiente

### PR14 · Imagen revocada

- **Versión:** Íntegra
- **Módulos:** E04, E07
- **Tarea de referencia:** B33
- **Integración prevista:** R09
- **API aplicable:** E07_05, E04_03, E04_02
- **Preparación y acción:** Revocar la única foto de una ficha con modalidad textual autorizada y verificar enlace de descarga y ficha.
- **Resultado exigido:** Denegar la descarga, excluir la imagen y conservar sólo el contenido textual elegible. No rescatar copias descargadas. Sin autorización de difusión no mostrar la oferta.
- **Regresión:** R13
- **Estado:** Pendiente

### PR20 · Política aislada

- **Versión:** Íntegra
- **Módulos:** E01, E02, ET
- **Tarea de referencia:** B82
- **Integración prevista:** R11
- **API aplicable:** E01_13, E02_11
- **Preparación y acción:** Agencias A y B comparten una referencia. Alternar contextos en la misma conexión y revocar el vínculo en A.
- **Resultado exigido:** Se deniega la consulta en A. B sólo usa su lote asignado.
- **Regresión:** R13
- **Estado:** Pendiente

### PR21 · Mínimos y permisos

- **Versión:** Adaptada
- **Módulos:** E02, E07
- **Tarea de referencia:** B29
- **Integración prevista:** R08
- **API aplicable:** E02_08, E02_11, E02_12, E02_10, E07_05
- **Preparación y acción:** Ejecutar Z01–Z09 por agencia. Guardar borrador, pedir previa, enviar y probar aprobación. Modificar luego de confirmar y verificar permiso. Probar casa por ha y ciclo real de dos revisiones con foto compartida tras PR36. Intentar evidencia de difusión con blancos.
- **Resultado exigido:** Con faltantes, previa sin ficha y escritura 422 sin transición. Cambiar el borrador invalida autorización. Z05 no pasa a Rechazada, Z06 admite texto, Z08 muestra ambos motivos. Sólo R aprueba. Base no admitida bloquea difusión. Tras aprobar y copiar hay una sola revisión abierta y dos vínculos al mismo archivo. Evidencia de blancos da 400.
- **Regresión:** R13
- **Estado:** Pendiente

### PR22 · Denegación y salida segura

- **Versión:** Adaptada
- **Módulos:** E01, E02, E05, ET
- **Tarea de referencia:** B32
- **Integración prevista:** R08
- **API aplicable:** E02_13, E02_12, E05_02, E01_03
- **Preparación y acción:** R con versión vigente y RN08 ilegible. Una oculta para mostrar, tres publicadas independientes sin reserva para ocultar, retirar y proteger ubicación. Sin barrera previa. Agregar una exacta con reserva y sucesora enviada antes de la caída. Revocar OP-P y repetir la intención. Repetir en A suspendida. En otro caso restaurar ZEN e intentar aprobar v2 exacta enviada, con permiso propio y barrera de v1.
- **Resultado exigido:** Mostrar da 503 y sigue oculta. Las otras tres dan 200 sin llamar a ZEN y quedan oculta, retirada y oculta con barrera. Comparar versiones y traza. Corte sin ZEN, una barrera, reserva intacta y sucesora aún en decisión. No confundir con descarte. Una baja por intención. R inactivo no opera. Aprobar v2 exacta da 422. Reserva, contadores y barrera intactos.
- **Regresión:** R13
- **Estado:** Pendiente

### PR23 · Dato privado

- **Versión:** Adaptada
- **Módulos:** E02, E03
- **Tarea de referencia:** B28
- **Integración prevista:** R08
- **API aplicable:** E03_03, E02_11, E03_02
- **Preparación y acción:** Proyectar un lote sin medida ni fracción y mover el punto privado. Probar exacta inválida, O o S y versión vieja. Para R repetir igual cuerpo con claves nuevas, sin respaldo, vencido, revocado, de otra entrada o vigente. Intentar mover una entrada ya respaldada dentro de la misma revisión. Perder confirmación de OP_P_ALTA y conciliar por su canal interno.
- **Resultado exigido:** RN08 recibe sólo tipo, medidaApta y fraccionConfirmada. Devuelve ambos faltantes. Exigir 400, 403, 409 y 422 según la matriz. Con permiso vigente y navegación apagada, 200 sin llegada. No mutar en los errores. El cambio directo devuelve 422. La sucesora exige permiso propio. Un alta y una actividad. Los comandos internos no se presentan como resultados de ET_01.
- **Regresión:** R13
- **Estado:** Pendiente

### PR24 · Paridad del filtro

- **Versión:** Adaptada
- **Módulos:** E04, E06
- **Tarea de referencia:** B35
- **Integración prevista:** R09
- **API aplicable:** E04_01
- **Preparación y acción:** Comparar 120 m² cubiertos y terreno de 450 m² ante un mínimo de 150 m² cubiertos. Probar frontera de 50 ha y monedas diferentes. Casa por total, consulta y base ha no difundible.
- **Resultado exigido:** Mismos resultados en mapa y lista. No sustituir cubierta por terreno. Excluir igualdad para «más de», admitirla para «hasta». Sin conversión entre monedas. Paridad de topes monetarios y exclusión de casa por ha.
- **Regresión:** R13
- **Estado:** Pendiente

### PR29 · Foto revocada

- **Versión:** Íntegra
- **Módulos:** E02, E07
- **Tarea de referencia:** B29
- **Integración prevista:** R08
- **API aplicable:** E07_05, E02_11, E02_12
- **Preparación y acción:** Revocar la foto antes de aprobar una casa con superficie cubierta confirmada. Reintentar con una versión obsoleta.
- **Resultado exigido:** No contar ni difundir la foto. Revalidar la versión y la modalidad textual autorizada. El conflicto exige recarga. Nunca aprobar automáticamente.
- **Regresión:** R13
- **Estado:** Pendiente

### PR30 · Modo sombra

- **Versión:** Adaptada
- **Módulos:** E02, E08, ET
- **Tarea de referencia:** B82
- **Integración prevista:** R11
- **API aplicable:** E02_11, E02_12
- **Preparación y acción:** Comparar en sombra los casos de RN08 para ambas agencias con versión registrada. Introducir una discrepancia controlada.
- **Resultado exigido:** Registrar diferencia técnica sin actividad comercial. Resolverla antes de D12. No ejecutar RN31 ni RN33.
- **Regresión:** R13
- **Estado:** Pendiente

### PR32 · Promoción y reversión

- **Versión:** Adaptada
- **Módulos:** E02, ET
- **Tarea de referencia:** B78
- **Integración prevista:** R08
- **API aplicable:** E02_11, E02_12
- **Preparación y acción:** Interrumpir la promoción del lote RN08 y verificar retorno. Probar adaptador en R06 y confirmar con API en R08.
- **Resultado exigido:** Paquete RN08 incompatible. Detener promoción y volver al lote anterior. Repetir con los otros modelos al reincorporarlos.
- **Regresión:** R13
- **Estado:** Pendiente

### PR33 · Entrega defectuosa

- **Versión:** Íntegra
- **Módulos:** ET
- **Tarea de referencia:** B83
- **Integración prevista:** R03
- **API aplicable:** ET_01
- **Preparación y acción:** Versión candidata y anterior estable Inyectar fallo de contrato o lote al promover
- **Resultado exigido:** El tráfico se mantiene en la versión sana y se documenta reversión
- **Regresión:** R13
- **Estado:** Pendiente

### PR34 · Reutilización de conexión

- **Versión:** Adaptada
- **Módulos:** E01, E02, ET
- **Tarea de referencia:** B17
- **Integración prevista:** R04
- **API aplicable:** E01_13, E01_01, E02_06
- **Preparación y acción:** Usar un recurso real de prueba homónimo en A y B. Reutilizar conexión, revocar en A y consultar ambos perfiles y recursos.
- **Resultado exigido:** Denegar el recurso de A tras revocar. Conservar el de B sin contaminación del ámbito.
- **Regresión:** R13
- **Estado:** Pendiente

### PR35 · Exportador fuera de servicio

- **Versión:** Adaptada
- **Módulos:** E08, ET
- **Tarea de referencia:** B55
- **Integración prevista:** R12
- **API aplicable:** ET_01
- **Preparación y acción:** Desconectar el colector durante una escritura y revisar por clave. El panel comercial está fuera de alcance.
- **Resultado exigido:** Detener el exportador y verificar escritura con ET_01. Sin datos personales ni efectos duplicados. Repetir con el panel y Loki al incorporarlos.
- **Regresión:** R13
- **Estado:** Pendiente

### PR36 · Original y copia

- **Versión:** Adaptada
- **Módulos:** E02, E07, ET
- **Tarea de referencia:** B26
- **Integración prevista:** R07
- **API aplicable:** E07_01, E07_04, E07_03, E07_05, E02_08
- **Preparación y acción:** Precargar aprobada histórica con foto autorizada y un único borrador de la misma oferta. Asociar esa foto al borrador. En otra carga usar X-Revision-Id, interrumpir y repetir, omitir cabecera, probar ajena y clave con intención distinta.
- **Resultado exigido:** 400 si falta cabecera. Rechazo sin efectos si es ajena. 409 al cambiar intención. Un origen y una copia privada, ninguna exposición del original. Conciliar huérfanos y comprobar límites de asociación. No modificar la histórica. Completar flujo real en PR21.
- **Regresión:** R13
- **Estado:** Pendiente

### PR37 · Atomicidad

- **Versión:** Adaptada
- **Módulos:** E02, E07, E08, ET
- **Tarea de referencia:** B29
- **Integración prevista:** R08
- **API aplicable:** E07_01, E02_12, ET_01
- **Preparación y acción:** Abortar una carga antes de confirmar la tarea de copia. Repetir la prueba con la aprobación y su actividad.
- **Resultado exigido:** Abortar la transacción que registra una carga y su tarea de copia. Repetir con éxito una sola vez. Verificar también la atomicidad de publicación y actividad.
- **Regresión:** R13
- **Estado:** Pendiente

### PR38 · Concesión vencida

- **Versión:** Adaptada
- **Módulos:** E06, E07, ET
- **Tarea de referencia:** B48
- **Integración prevista:** R11
- **API aplicable:** E07_01, E07_03, ET_01
- **Preparación y acción:** Vencer la concesión de un derivado y reclamarlo de nuevo. Intentar completar primero con el intento vencido.
- **Resultado exigido:** Reclamar dos veces el trabajo de una imagen tras vencer la concesión. El primer intento no confirma y queda una sola copia.
- **Regresión:** R13
- **Estado:** Pendiente

### PR39 · Revocación durante procesamiento

- **Versión:** Adaptada
- **Módulos:** E02, E04, E07, ET
- **Tarea de referencia:** B27
- **Integración prevista:** R09
- **API aplicable:** E07_05, E04_03, E02_11, E07_01, E07_03
- **Preparación y acción:** Pausar copia en Pendiente. R revoca con evidencia. Reanudar intento y simular confirmación vencida. Repetir con archivo autorizado usado en dos revisiones.
- **Resultado exigido:** Ambos intentos pierden la confirmación. Estado Revocado terminal. Ningún enlace sirve imagen, incluso el anterior. Mantener sólo texto elegible.
- **Regresión:** R13
- **Estado:** Pendiente

### PR40 · QR puntual

- **Versión:** Adaptada
- **Módulos:** E02, E04, E05, E09
- **Tarea de referencia:** B89
- **Integración prevista:** R09
- **API aplicable:** E04_02, E02_13, E05_02, E05_04, E05_08
- **Preparación y acción:** Con referencias iguales en A y B retirar en A. En otros casos ocultar, reservar, cerrar y reofertar. Leer ambos enlaces tras cada cambio.
- **Resultado exigido:** Lectura puntual por índice. A retirada 410 neutro, oculta 404. B intacta. Reserva o cierre visible sólo da antecedente mínimo. La otra referencia no redirige la anterior.
- **Regresión:** R13
- **Estado:** Pendiente

### PR41 · Ventana espacial

- **Versión:** Íntegra
- **Módulos:** E03, E04
- **Tarea de referencia:** B90
- **Integración prevista:** R10
- **API aplicable:** E04_01, E03_01
- **Preparación y acción:** Hay un punto público y un acceso privado diferente Solicitar dos ventanas consecutivas y mover el mapa de nuevo
- **Resultado exigido:** Sólo se presenta la última búsqueda y jamás la geometría privada. El plan espacial queda registrado
- **Regresión:** R13
- **Estado:** Pendiente

### PR42 · Cursor y topes

- **Versión:** Íntegra
- **Módulos:** E03, E04
- **Tarea de referencia:** B90
- **Integración prevista:** R10
- **API aplicable:** E04_01
- **Preparación y acción:** Hay 101 coincidencias sin cambios Pedir páginas, mezclar el cursor con otros filtros y comparar el total rural
- **Resultado exigido:** Límite máximo 100, 25 por defecto, sin huecos ni duplicados. Cursor incongruente da 400 y ambos topes se respetan
- **Regresión:** R13
- **Estado:** Pendiente

### PR43 · Agencia saturada

- **Versión:** Íntegra
- **Módulos:** E02, E04, E05, ET
- **Tarea de referencia:** B91
- **Integración prevista:** R10
- **API aplicable:** E04_01, E05_02, E02_13
- **Preparación y acción:** El cupo de búsquedas de A está agotado Consultar en B y reservar o retirar en A
- **Resultado exigido:** Se controla el exceso con 429. La capacidad reservada permite las escrituras habilitadas y la lectura en B
- **Regresión:** R13
- **Estado:** Pendiente

### PR44 · Guardia y métricas

- **Versión:** Íntegra
- **Módulos:** E08, ET
- **Tarea de referencia:** B92
- **Integración prevista:** R12
- **API aplicable:** ET_01
- **Preparación y acción:** Se conoce la línea base Atrasar la cola y agotar conexiones de lectura de prueba
- **Resultado exigido:** Se correlaciona el incidente, se activa la alerta y se acredita la recuperación sin exponer datos del usuario
- **Regresión:** R13
- **Estado:** Pendiente

### PR45 · Carga interrumpida

- **Versión:** Adaptada
- **Módulos:** E02, E04, E07, E09, ET
- **Tarea de referencia:** B93
- **Integración prevista:** R12
- **API aplicable:** E07_01, E07_03, E07_05, E02_13, E04_01
- **Preparación y acción:** Exigir ficha D02 vigente y alertas B92. Saturar cargas de A, ocultar en A, consultar en B, interrumpir trabajador y recuperar concesión.
- **Resultado exigido:** Comparar tiempos con ficha. 429 por cupo y 503 ante dependencia indispensable. La baja conserva capacidad. Un intento vencido no confirma. Guardar métricas antes, durante y después.
- **Regresión:** R13
- **Estado:** Pendiente

### PR46 · Restauración conjunta

- **Versión:** Adaptada
- **Módulos:** E02, E03, E04, E07, E09, ET
- **Tarea de referencia:** B94
- **Integración prevista:** R12
- **API aplicable:** ET_01, E04_03, E07_03, E02_13, E04_02, E04_05, E04_06
- **Preparación y acción:** Restaurar copia previa a revocación y protección de acceso. Conciliar registro de bajas posterior, archivos, permisos, cola y manifiesto. Medir tres umbrales D08. Recuperar desde antes de una baja OP-P y un descarte OP-D. Probar ausencia de folio y duplicación. Repetir AC7 tras la recuperación con una preparada y una habilitada. Leer y copiar como autor vigente con clave anterior y nueva cuando proceda.
- **Resultado exigido:** Antes de abrir, verificar que no aparecen copias revocadas, ubicaciones protegidas ni versiones inconsistentes. Sin registro suficiente o metas aprobadas no cerrar B94. Baja y barrera conservadas, folio único con comando y actividad, sin publicación de descarte. Bloquear B57 si hay diferencia. Ambos GET 200 caducada, sin material. Copiar da 409 sin texto con clave previa de la habilitada y claves nuevas. Dos constancias obligatorias.
- **Regresión:** R13
- **Estado:** Pendiente

### AC1 · Acceso a funciones aplazadas

- **Versión:** Nueva
- **Módulos:** E01, E06, E07, E08, E09, ET
- **Tarea de referencia:** B17
- **Integración prevista:** R04
- **Preparación y acción:** Verificar que las 31 operaciones excluidas y las tareas aplazadas estén fuera de servicio incluso por acceso directo. Repetir al integrar y en R13.
- **Resultado exigido:** Probar accesos directos y tareas de seguimiento, importación, avisos y video. No se aceptan, ni se guardan contactos ni se envían mensajes.
- **Regresión:** R13
- **Estado:** Pendiente

### AC2 · Salida sin pedido

- **Versión:** Nueva
- **Módulos:** E04, E06, ET
- **Tarea de referencia:** B38
- **Integración prevista:** R10
- **API aplicable:** E04_04, E04_06
- **Preparación y acción:** Intentar por separado pedido, destinatario, canal y saludo en copia y cancelación. Probar una salida habilitada válida y otra cancelada.
- **Resultado exigido:** 400 para campos adicionales. Copiar sólo con texto y enlace tras releer. Cancelar omite ambos. Sin saludo en red ni trazas y sin emitir contacto.
- **Regresión:** R13
- **Estado:** Pendiente

### AC3 · Planilla y canal manual

- **Versión:** Nueva
- **Módulos:** E02, E09, ET
- **Tarea de referencia:** B60b
- **Integración prevista:** R13
- **API aplicable:** E02_13
- **Preparación y acción:** Ensayar alta, cambio, baja y retorno con once referencias y dos canales de prueba. Una baja sin evidencia permanece pendiente.
- **Resultado exigido:** Verificar once referencias en dos canales de prueba. Identificar titular, suplente, plazo y evidencia de cada baja. Una sin constancia sigue pendiente. Volver sin reactivar ofertas.
- **Regresión:** R13
- **Estado:** Pendiente

### AC4 · Crear, configurar y suspender

- **Versión:** Nueva
- **Módulos:** E01, E02, ET
- **Tarea de referencia:** B17
- **Integración prevista:** R04
- **API aplicable:** E01_02, E01_03, E01_04, E01_05, E02_06, ET_01
- **Preparación y acción:** P crea A con primer R y repite alta. R edita marca. P lee estado, suspende y pierde la respuesta. Conciliar con ET_01. Recuperar versión con E01_04. Probar versión vieja, controles incompletos y reactivación válida. Contrastar B. Probar motivo con espacios. Repetir E01_04 con P y miembros en ambos estados. Simular aviso de baja pendiente en A suspendida.
- **Resultado exigido:** Sin duplicación. P sólo lee ID, estado y versión. A sin comercio ni acceso público, B operativa. 409 por versión vieja, 422 si faltan controles. Tras verificarlos, reactivar 200. Sin acceso de P a cartera. Repetir vía pública en PR03. Sólo blancos da 400. Sólo estado mínimo para P. Con suspensión, sin vista amplia para ningún perfil. Aviso no conciliado da 422 y comprobación incierta 503. Sin lectura comercial de P.
- **Regresión:** R13
- **Estado:** Pendiente

### AC5 · Ciclo de invitación y vínculo

- **Versión:** Nueva
- **Módulos:** E01
- **Tarea de referencia:** B17
- **Integración prevista:** R04
- **API aplicable:** E01_06, E01_07, E01_08, E01_09, E01_10, E01_11, E01_12, E01_13
- **Preparación y acción:** Listar e invitar. Duplicar, consultar, cancelar y reutilizar comprobante. Con otra invitación aceptar dos veces, consultar integrantes, denegar un pendiente y reactivar un suspendido. Cambiar perfil en Activa, omitir perfil o usar versión anterior.
- **Resultado exigido:** Sin duplicar ni cruzar agencias. Pendiente sin permiso. activar reactiva, revocar deniega. Nueva invitación tras revocar. Verificar concurrencia del último R en PR02. Activa permanece activa. Perfil faltante 400, versión vieja 409 y origen improcedente 422.
- **Regresión:** R13
- **Estado:** Pendiente

### AC6 · Inventario y tipos no publicables

- **Versión:** Nueva
- **Módulos:** E02, E03, ET
- **Tarea de referencia:** B28
- **Integración prevista:** R08
- **API aplicable:** E02_01, E02_02, E02_03, E02_04, E02_05, E02_08, E02_09, E02_11, E02_12, E02_13, E03_02, E02_06, ET_01
- **Preparación y acción:** Crear los seis tipos, listar y consultar activos y ofertas con códigos iguales en A y B. Repetir primera oferta y referencia reservada. Abrir borrador, recuperar versión previa, intentar enviar y mostrar. Con v1 pública y v2 incompleta con permiso, R cambia de acceso. Reemplazar v2 con ZEN detenido, repetir y competir. Perder el 200 del relevo, crear v4 mediante otro relevo y repetir la primera clave. Probar motivo invisible.
- **Resultado exigido:** Sin cruce ni referencia duplicada. Loteo no abre oferta. Local y departamento sólo privados. Tipo desconocido 400, tipo fuera de piloto 422 al difundir, política no disponible 503. Conservar versión previa. v2 reemplazada y v3 sin punto ni permiso. v1 intacta. Misma clave no duplica y versión perdida da 409. El primer recibo identifica v2 y v3. E02_06 da v4. Con motivo invisible 400 sin efecto.
- **Regresión:** R13
- **Estado:** Pendiente

### AC7 · Permiso y barrera persistente

- **Versión:** Nueva
- **Módulos:** E02, E03, E04
- **Tarea de referencia:** B38
- **Integración prevista:** R10
- **API aplicable:** E02_10, E02_12, E02_13, E02_14, E03_02, E04_02, E04_04, E04_05, E04_06
- **Preparación y acción:** Modificar un borrador autorizado. Intentar publicar y luego aprobar correctamente. Con ficha exacta y respuesta preparada, R protege, consulta historial y prueba mostrar la anterior. Repetir después de restauración en PR46. Repetir con salida ya habilitada. Preparar dos registros anteriores al corte para repetir el tramo en PR46.
- **Resultado exigido:** Permiso invalidado al editar. Barrera con actor, motivo, versión y fecha. Sin publicación ni preparación recuperable. Mostrar la anterior falla. Nueva aproximada aprobada sigue oculta hasta orden expresa. También caduca Habilitada y la recuperación omite el contenido. Conservar ID, versiones y clave de la copia habilitada. Cierre de restauración únicamente en B94.
- **Regresión:** R13
- **Estado:** Pendiente

### AC8 · Archivos y revisión de origen

- **Versión:** Nueva
- **Módulos:** E02, E07
- **Tarea de referencia:** B27
- **Integración prevista:** R07
- **API aplicable:** E07_01, E07_02, E07_03, E07_04, E07_05, E02_08
- **Preparación y acción:** Listar pendientes, fallidas y listas con dos agencias, repetir origen y cambiar revisión con la misma clave. R revoca una pendiente. Consultar estado y vincular a otra oferta. Probar evidencia de blancos en la autorización.
- **Resultado exigido:** Listas aisladas. Sin duplicado ni vínculo cruzado. Conflicto en cambio de intención. El intento tardío no sirve el archivo. Probar la descarga pública en PR39 al integrar R09. Si sólo hay blancos, 400 sin efectos.
- **Regresión:** R13
- **Estado:** Pendiente

### AC9 · Visibilidad y cierre

- **Versión:** Nueva
- **Módulos:** E01, E02, E05, ET
- **Tarea de referencia:** B32
- **Integración prevista:** R08
- **API aplicable:** E02_13, E05_01, E05_02, E05_03, E05_04, E05_05, E05_08, E02_04, E02_08, E02_14, ET_01, E01_01
- **Preparación y acción:** Probar cada fila de la matriz comercial. Ocultar una reservada e intentar retirarla. Repetir liberando o consumiendo la reserva. Intentar cierre directo en cada visibilidad. Descartar con retirar antes de E02_08 y con borrador. Repetir con igual clave. Perder respuesta, conciliar ET_01 y localizar el respaldo externo por agencia, persona y clave. Probar motivo de blancos. Consultar E01_01 y usar persona_id de la sesión en OP-D. Contrastar una segunda agencia. Con rol y versión válidos probar K14, K16, K18 y K20.
- **Resultado exigido:** Sin retiro con reserva. Sólo R libera o cierra, no se desoculta al cerrar. Cierre directo únicamente publicada y disponible con respaldo. Retirada terminal. Reoferta en borrador con referencia nueva. Una actividad por oferta descartada. Evento editorial sólo si había revisión. Sin FK ficticia ni referencia reutilizable. Un respaldo por intención sin revisión. Sólo blancos da 400 sin efectos. ET_01 confirma oferta, 200 y versión resultante. No se acepta un folio de otra agencia. Motivos sin letra ni cifra admitida dan 400 sin actividad.
- **Regresión:** R13
- **Estado:** Pendiente

## Casos por tarea de integración

| Caso | Sprint | Preparación | Resultado |
| --- | --- | --- | --- |
| AC1 · Acceso a funciones aplazadas | R04 | Verificar que las 31 operaciones excluidas y las tareas aplazadas estén fuera de servicio incluso por acceso directo. Repetir al integrar y en R13. | Probar accesos directos y tareas de seguimiento, importación, avisos y video. No se aceptan, ni se guardan contactos ni se envían mensajes. |
| AC2 · Salida sin pedido | R10 | Intentar por separado pedido, destinatario, canal y saludo en copia y cancelación. Probar una salida habilitada válida y otra cancelada. | 400 para campos adicionales. Copiar sólo con texto y enlace tras releer. Cancelar omite ambos. Sin saludo en red ni trazas y sin emitir contacto. |
| AC3 · Planilla y canal manual | R13 | Ensayar alta, cambio, baja y retorno con once referencias y dos canales de prueba. Una baja sin evidencia permanece pendiente. | Verificar once referencias en dos canales de prueba. Identificar titular, suplente, plazo y evidencia de cada baja. Una sin constancia sigue pendiente. Volver sin reactivar ofertas. |
| AC4 · Crear, configurar y suspender | R04 | P crea A con primer R y repite alta. R edita marca. P lee estado, suspende y pierde la respuesta. Conciliar con ET_01. Recuperar versión con E01_04. Probar versión vieja, controles incompletos y reactivación válida. Contrastar B. Probar motivo con espacios. Repetir E01_04 con P y miembros en ambos estados. Simular aviso de baja pendiente en A suspendida. | Sin duplicación. P sólo lee ID, estado y versión. A sin comercio ni acceso público, B operativa. 409 por versión vieja, 422 si faltan controles. Tras verificarlos, reactivar 200. Sin acceso de P a cartera. Repetir vía pública en PR03. Sólo blancos da 400. Sólo estado mínimo para P. Con suspensión, sin vista amplia para ningún perfil. Aviso no conciliado da 422 y comprobación incierta 503. Sin lectura comercial de P. |
| AC5 · Ciclo de invitación y vínculo | R04 | Listar e invitar. Duplicar, consultar, cancelar y reutilizar comprobante. Con otra invitación aceptar dos veces, consultar integrantes, denegar un pendiente y reactivar un suspendido. Cambiar perfil en Activa, omitir perfil o usar versión anterior. | Sin duplicar ni cruzar agencias. Pendiente sin permiso. activar reactiva, revocar deniega. Nueva invitación tras revocar. Verificar concurrencia del último R en PR02. Activa permanece activa. Perfil faltante 400, versión vieja 409 y origen improcedente 422. |
| AC6 · Inventario y tipos no publicables | R08 | Crear los seis tipos, listar y consultar activos y ofertas con códigos iguales en A y B. Repetir primera oferta y referencia reservada. Abrir borrador, recuperar versión previa, intentar enviar y mostrar. Con v1 pública y v2 incompleta con permiso, R cambia de acceso. Reemplazar v2 con ZEN detenido, repetir y competir. Perder el 200 del relevo, crear v4 mediante otro relevo y repetir la primera clave. Probar motivo invisible. | Sin cruce ni referencia duplicada. Loteo no abre oferta. Local y departamento sólo privados. Tipo desconocido 400, tipo fuera de piloto 422 al difundir, política no disponible 503. Conservar versión previa. v2 reemplazada y v3 sin punto ni permiso. v1 intacta. Misma clave no duplica y versión perdida da 409. El primer recibo identifica v2 y v3. E02_06 da v4. Con motivo invisible 400 sin efecto. |
| AC7 · Permiso y barrera persistente | R10 | Modificar un borrador autorizado. Intentar publicar y luego aprobar correctamente. Con ficha exacta y respuesta preparada, R protege, consulta historial y prueba mostrar la anterior. Repetir después de restauración en PR46. Repetir con salida ya habilitada. Preparar dos registros anteriores al corte para repetir el tramo en PR46. | Permiso invalidado al editar. Barrera con actor, motivo, versión y fecha. Sin publicación ni preparación recuperable. Mostrar la anterior falla. Nueva aproximada aprobada sigue oculta hasta orden expresa. También caduca Habilitada y la recuperación omite el contenido. Conservar ID, versiones y clave de la copia habilitada. Cierre de restauración únicamente en B94. |
| AC8 · Archivos y revisión de origen | R07 | Listar pendientes, fallidas y listas con dos agencias, repetir origen y cambiar revisión con la misma clave. R revoca una pendiente. Consultar estado y vincular a otra oferta. Probar evidencia de blancos en la autorización. | Listas aisladas. Sin duplicado ni vínculo cruzado. Conflicto en cambio de intención. El intento tardío no sirve el archivo. Probar la descarga pública en PR39 al integrar R09. Si sólo hay blancos, 400 sin efectos. |
| AC9 · Visibilidad y cierre | R08 | Probar cada fila de la matriz comercial. Ocultar una reservada e intentar retirarla. Repetir liberando o consumiendo la reserva. Intentar cierre directo en cada visibilidad. Descartar con retirar antes de E02_08 y con borrador. Repetir con igual clave. Perder respuesta, conciliar ET_01 y localizar el respaldo externo por agencia, persona y clave. Probar motivo de blancos. Consultar E01_01 y usar persona_id de la sesión en OP-D. Contrastar una segunda agencia. Con rol y versión válidos probar K14, K16, K18 y K20. | Sin retiro con reserva. Sólo R libera o cierra, no se desoculta al cerrar. Cierre directo únicamente publicada y disponible con respaldo. Retirada terminal. Reoferta en borrador con referencia nueva. Una actividad por oferta descartada. Evento editorial sólo si había revisión. Sin FK ficticia ni referencia reutilizable. Un respaldo por intención sin revisión. Sólo blancos da 400 sin efectos. ET_01 confirma oferta, 200 y versión resultante. No se acepta un folio de otra agencia. Motivos sin letra ni cifra admitida dan 400 sin actividad. |
| PR01 · Revocación con dos agencias | R07 | La cuenta está activa en A y B. Ambas agencias usan casa-10. R revoca el vínculo en A. Reutilizar la sesión y la conexión de datos. | En A se deniega la siguiente petición y se conserva el historial. En B la cuenta puede continuar con su propio perfil. |
| PR02 · Último responsable | R04 | Hay dos responsables activos y cada uno intenta suspender al otro. Confirmar ambos comandos a la vez. También intentar dos degradaciones simultáneas de R. | Una transacción se rechaza. La agencia conserva al menos una persona habilitada para administrarla. No degradar al último R. Una denegación por regla da 422, un conflicto de versión 409. |
| PR03 · Cambios sin publicar | R09 | Una edición rechazada mantiene la revisión anterior. Consultar su enlace y comprobar que no aparece un efecto de seguimiento. Suspender también la agencia de prueba con P y reactivar tras controlar permisos. Con A suspendida, avisar la baja de otra ficha exacta. Probar reactivar antes y después de OP_P_BAJA por R activo. | Rechazar la nueva revisión. El enlace conserva el precio publicado y no se genera aviso. La suspensión corta ficha y descarga sin alterar el inventario de B. Antes 422. Tras conciliar y verificar el resto, 200 con A activa. La ficha protegida sigue oculta y la descarga denegada. |
| PR04 · Retiro al editar | R09 | Una oferta está oculta tras una emergencia. Existe una revisión a punto de aprobarse. Aprobar y leer el enlace anterior antes de autorizar mostrar. | La nueva versión queda aprobada y oculta. El enlace responde 404 hasta mostrar con autorización vigente. |
| PR05 · Dos reservas | R08 | R y O reservan la misma versión en paralelo. Comprobar que O no libera. Con la versión resultante R oculta la reservada mediante E02_13, vuelve a leer la versión y libera con motivo. | Una reserva y un evento, un éxito y un 409. Sin vencimiento automático. O recibe 403 al liberar. Tras ocultar y liberar, Disponible y Oculta, sin reabrir. AC9 cubre también consumo. |
| PR06 · Confirmación perdida | R08 | Perder la respuesta tras reservar. Conciliar por ET_01 y repetir con misma clave, ruta, versión y confirmado verdadero. Con el mismo actor y agencia, reutilizar clave y cuerpo sobre otra oferta válida y disponible de igual versión. Probar falso y campo extra con claves nuevas. Consultar también la confirmación mínima. | Recuperar el mismo ID sin repetir el efecto. Segunda ruta válida da 409 y queda libre. Cuerpo inválido da 400 sin escritura. ET_01 identifica la reserva, el 200 y la versión de oferta resultante. |
| PR07 · Nueva oferta e historial | R08 | R cierra venta directa respaldada por USD 12.500,00. Reofertar alquiler. En ejemplos separados consumir reserva y completar una venta sin precio, luego rectificar con motivo. Intentar con O, con versión vieja, sin motivo y en alquiler. | Sólo R consulta o rectifica. Mantener 12500.00 y la operación previa. Conservar monto anterior y nueva versión, rechazar los cuatro intentos indebidos. Alquiler con nueva referencia. No inventar reserva. |
| PR08 · Acceso privado | R09 | Comparar acceso antes y después de mover contorno. Con ficha exacta publicada, retirar permiso desde otro teléfono, sin ZEN. Intentar mostrar la revisión vieja y consultar QR, mapa, descarga y ficha. Probar exacta autorizada con navegación desactivada. Repetir con permiso vencido, revocado y servicio de verificación indisponible. Con sucesora enviada verificar también E04_03 después de la baja. | Corte inmediato. No confundir borrador con baja. Se rechaza la versión anterior aun tras reactivar ZEN. Reabrir sólo con nueva aprobación aproximada. Sin coordenadas privadas en respuesta ni foto. No aparece llegada ni enlace de navegación en ese estado. Con bloqueo, 404 neutro en ficha y QR. Si no se puede verificar, 503 sin material. Descarga denegada. No probar preparaciones en R09. |
| PR09 · Parcela sin validar | R08 | Cargar dos lotes. En uno usar sólo un plano en píxeles sin confirmar la fracción. En el otro confirmar fracción y medida. | No tomar píxeles como coordenadas ni deducir acceso o medida del plano. Bloquear el primero en revisión. Evaluar el segundo por separado. |
| PR10 · Reserva durante la respuesta | R10 | Preparar con oferta versión 12, comercial 7. Editar sólo borrador. Releer antes y después de copiar. Por separado publicar otro precio, reservar, revocar imagen, proteger o esperar vencimiento. Reintentar la copia con clave previa y nueva. Separar baja OP-P con sucesora enviada y expiración del permiso. Perder el 201, conciliar y repetir el alta antes y después de invalidar. Comparar texto y URL al habilitar. Probar límites y una nueva clave de alta con versión comercial actual. | Borrador aislado conserva comercial 7 y contenido elegible. Ante invalidación, GET propio 200 caducada sin texto ni url y copia 409 sin contenido con ambas claves. Exigir nueva preparación y sumar correcciones. Reservada no admite preparar. ET_01 identifica la preparación y su versión inicial. Reintento vigente aún preparada da 201 y mismo ID. Caducada da 409 sin material, aun con la clave original. 2.000 válidos, blancos o 2.001 rechazados. Salida idéntica o bloqueo. Una alta nueva sólo si es elegible. |
| PR11 · Precio por hectárea | R09 | Probar 50 ha a USD 2.000/ha y 15.000 m² a USD 100,01/ha. Repetir con total 0,0001, consulta expresa, moneda y medida omitidas y dos límites simultáneos. Casa con y sin ofrecida, precio por ha, luego total y consulta. Probar el máximo de 16 enteros y dos decimales y el primer exceso. Con un registro heredado oculto, aislado y sin barrera, intentar mostrar el exceso con ZEN sano. | 100.000 incluido hasta ese tope. 150,015 queda fuera de 150,01 y entra en 150,02. Visualizar 150,02. Omitir subcentavo sin inventar cero. 400 si faltan dependencias. Aplicar ambos límites sobre bases comparables. Casa por ha no se difunde. Únicamente importe total conocido participa en max_total. Sin casa en max_ha. Admitir el máximo. Previa con total_fuera_rango y sin ficha para exceso. Enviar o aprobar da 422. Sin publicación truncada. Mostrar da 422. Sin cambios. Lista y mapa excluyen, ficha y QR 404. |
| PR14 · Imagen revocada | R09 | Revocar la única foto de una ficha con modalidad textual autorizada y verificar enlace de descarga y ficha. | Denegar la descarga, excluir la imagen y conservar sólo el contenido textual elegible. No rescatar copias descargadas. Sin autorización de difusión no mostrar la oferta. |
| PR20 · Política aislada | R11 | Agencias A y B comparten una referencia. Alternar contextos en la misma conexión y revocar el vínculo en A. | Se deniega la consulta en A. B sólo usa su lote asignado. |
| PR21 · Mínimos y permisos | R08 | Ejecutar Z01–Z09 por agencia. Guardar borrador, pedir previa, enviar y probar aprobación. Modificar luego de confirmar y verificar permiso. Probar casa por ha y ciclo real de dos revisiones con foto compartida tras PR36. Intentar evidencia de difusión con blancos. | Con faltantes, previa sin ficha y escritura 422 sin transición. Cambiar el borrador invalida autorización. Z05 no pasa a Rechazada, Z06 admite texto, Z08 muestra ambos motivos. Sólo R aprueba. Base no admitida bloquea difusión. Tras aprobar y copiar hay una sola revisión abierta y dos vínculos al mismo archivo. Evidencia de blancos da 400. |
| PR22 · Denegación y salida segura | R08 | R con versión vigente y RN08 ilegible. Una oculta para mostrar, tres publicadas independientes sin reserva para ocultar, retirar y proteger ubicación. Sin barrera previa. Agregar una exacta con reserva y sucesora enviada antes de la caída. Revocar OP-P y repetir la intención. Repetir en A suspendida. En otro caso restaurar ZEN e intentar aprobar v2 exacta enviada, con permiso propio y barrera de v1. | Mostrar da 503 y sigue oculta. Las otras tres dan 200 sin llamar a ZEN y quedan oculta, retirada y oculta con barrera. Comparar versiones y traza. Corte sin ZEN, una barrera, reserva intacta y sucesora aún en decisión. No confundir con descarte. Una baja por intención. R inactivo no opera. Aprobar v2 exacta da 422. Reserva, contadores y barrera intactos. |
| PR23 · Dato privado | R08 | Proyectar un lote sin medida ni fracción y mover el punto privado. Probar exacta inválida, O o S y versión vieja. Para R repetir igual cuerpo con claves nuevas, sin respaldo, vencido, revocado, de otra entrada o vigente. Intentar mover una entrada ya respaldada dentro de la misma revisión. Perder confirmación de OP_P_ALTA y conciliar por su canal interno. | RN08 recibe sólo tipo, medidaApta y fraccionConfirmada. Devuelve ambos faltantes. Exigir 400, 403, 409 y 422 según la matriz. Con permiso vigente y navegación apagada, 200 sin llegada. No mutar en los errores. El cambio directo devuelve 422. La sucesora exige permiso propio. Un alta y una actividad. Los comandos internos no se presentan como resultados de ET_01. |
| PR24 · Paridad del filtro | R09 | Comparar 120 m² cubiertos y terreno de 450 m² ante un mínimo de 150 m² cubiertos. Probar frontera de 50 ha y monedas diferentes. Casa por total, consulta y base ha no difundible. | Mismos resultados en mapa y lista. No sustituir cubierta por terreno. Excluir igualdad para «más de», admitirla para «hasta». Sin conversión entre monedas. Paridad de topes monetarios y exclusión de casa por ha. |
| PR29 · Foto revocada | R08 | Revocar la foto antes de aprobar una casa con superficie cubierta confirmada. Reintentar con una versión obsoleta. | No contar ni difundir la foto. Revalidar la versión y la modalidad textual autorizada. El conflicto exige recarga. Nunca aprobar automáticamente. |
| PR30 · Modo sombra | R11 | Comparar en sombra los casos de RN08 para ambas agencias con versión registrada. Introducir una discrepancia controlada. | Registrar diferencia técnica sin actividad comercial. Resolverla antes de D12. No ejecutar RN31 ni RN33. |
| PR32 · Promoción y reversión | R08 | Interrumpir la promoción del lote RN08 y verificar retorno. Probar adaptador en R06 y confirmar con API en R08. | Paquete RN08 incompatible. Detener promoción y volver al lote anterior. Repetir con los otros modelos al reincorporarlos. |
| PR33 · Entrega defectuosa | R03 | Versión candidata y anterior estable Inyectar fallo de contrato o lote al promover | El tráfico se mantiene en la versión sana y se documenta reversión |
| PR34 · Reutilización de conexión | R04 | Usar un recurso real de prueba homónimo en A y B. Reutilizar conexión, revocar en A y consultar ambos perfiles y recursos. | Denegar el recurso de A tras revocar. Conservar el de B sin contaminación del ámbito. |
| PR35 · Exportador fuera de servicio | R12 | Desconectar el colector durante una escritura y revisar por clave. El panel comercial está fuera de alcance. | Detener el exportador y verificar escritura con ET_01. Sin datos personales ni efectos duplicados. Repetir con el panel y Loki al incorporarlos. |
| PR36 · Original y copia | R07 | Precargar aprobada histórica con foto autorizada y un único borrador de la misma oferta. Asociar esa foto al borrador. En otra carga usar X-Revision-Id, interrumpir y repetir, omitir cabecera, probar ajena y clave con intención distinta. | 400 si falta cabecera. Rechazo sin efectos si es ajena. 409 al cambiar intención. Un origen y una copia privada, ninguna exposición del original. Conciliar huérfanos y comprobar límites de asociación. No modificar la histórica. Completar flujo real en PR21. |
| PR37 · Atomicidad | R08 | Abortar una carga antes de confirmar la tarea de copia. Repetir la prueba con la aprobación y su actividad. | Abortar la transacción que registra una carga y su tarea de copia. Repetir con éxito una sola vez. Verificar también la atomicidad de publicación y actividad. |
| PR38 · Concesión vencida | R11 | Vencer la concesión de un derivado y reclamarlo de nuevo. Intentar completar primero con el intento vencido. | Reclamar dos veces el trabajo de una imagen tras vencer la concesión. El primer intento no confirma y queda una sola copia. |
| PR39 · Revocación durante procesamiento | R09 | Pausar copia en Pendiente. R revoca con evidencia. Reanudar intento y simular confirmación vencida. Repetir con archivo autorizado usado en dos revisiones. | Ambos intentos pierden la confirmación. Estado Revocado terminal. Ningún enlace sirve imagen, incluso el anterior. Mantener sólo texto elegible. |
| PR40 · QR puntual | R09 | Con referencias iguales en A y B retirar en A. En otros casos ocultar, reservar, cerrar y reofertar. Leer ambos enlaces tras cada cambio. | Lectura puntual por índice. A retirada 410 neutro, oculta 404. B intacta. Reserva o cierre visible sólo da antecedente mínimo. La otra referencia no redirige la anterior. |
| PR41 · Ventana espacial | R10 | Hay un punto público y un acceso privado diferente Solicitar dos ventanas consecutivas y mover el mapa de nuevo | Sólo se presenta la última búsqueda y jamás la geometría privada. El plan espacial queda registrado |
| PR42 · Cursor y topes | R10 | Hay 101 coincidencias sin cambios Pedir páginas, mezclar el cursor con otros filtros y comparar el total rural | Límite máximo 100, 25 por defecto, sin huecos ni duplicados. Cursor incongruente da 400 y ambos topes se respetan |
| PR43 · Agencia saturada | R10 | El cupo de búsquedas de A está agotado Consultar en B y reservar o retirar en A | Se controla el exceso con 429. La capacidad reservada permite las escrituras habilitadas y la lectura en B |
| PR44 · Guardia y métricas | R12 | Se conoce la línea base Atrasar la cola y agotar conexiones de lectura de prueba | Se correlaciona el incidente, se activa la alerta y se acredita la recuperación sin exponer datos del usuario |
| PR45 · Carga interrumpida | R12 | Exigir ficha D02 vigente y alertas B92. Saturar cargas de A, ocultar en A, consultar en B, interrumpir trabajador y recuperar concesión. | Comparar tiempos con ficha. 429 por cupo y 503 ante dependencia indispensable. La baja conserva capacidad. Un intento vencido no confirma. Guardar métricas antes, durante y después. |
| PR46 · Restauración conjunta | R12 | Restaurar copia previa a revocación y protección de acceso. Conciliar registro de bajas posterior, archivos, permisos, cola y manifiesto. Medir tres umbrales D08. Recuperar desde antes de una baja OP-P y un descarte OP-D. Probar ausencia de folio y duplicación. Repetir AC7 tras la recuperación con una preparada y una habilitada. Leer y copiar como autor vigente con clave anterior y nueva cuando proceda. | Antes de abrir, verificar que no aparecen copias revocadas, ubicaciones protegidas ni versiones inconsistentes. Sin registro suficiente o metas aprobadas no cerrar B94. Baja y barrera conservadas, folio único con comando y actividad, sin publicación de descarte. Bloquear B57 si hay diferencia. Ambos GET 200 caducada, sin material. Copiar da 409 sin texto con clave previa de la habilitada y claves nuevas. Dos constancias obligatorias. |
