# Las once decisiones pendientes · R14-S2

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

Las 54 elecciones son recomendaciones de origen. Las nuevas precisiones requieren confirmación en el mismo acuerdo. Las respuestas y actas permanecen vacías. [Matriz de preguntas](trazabilidad/Supuestos-54.csv) · [Decisiones](trazabilidad/Decisiones.csv)

## D01 · R01 · Producto y Romero

**Supuesto para preparar el trabajo**

Revisar las once referencias una por una. Si faltan fuente, vigencia o permiso, mantener oculta la oferta. Confirmar importes argentinos. R u O reservan y sólo R cierra. Reofertar crea una referencia nueva.

**Validación pendiente**

Verificar las once fichas, en especial la de 188 ha, el evento de reserva, los responsables y el respaldo de cierre. No se supone que las fichas estén vigentes.

Exigen la decisión B01, B03, B04 · Otros trabajos relacionados B05, B06, B09, B21, B30, B31, B56

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D01-01 | ¿Qué evidencia alcanza para dar por vigente cada una de las once referencias? | B | Validar cada referencia | B01 registra la decisión y B56 vuelve a cotejarla. |
| D01-02 | ¿Cómo se confirma el importe si cambia la puntuación? | A | Confirmar la lectura local | B03 prueba ambos valores. B31 verifica el cierre guardado. |
| D01-03 | ¿Qué hecho permite reservar y quién puede confirmar el cierre? | B | Operador o responsable reserva, responsable cierra | B04 y B30 prueban concurrencia. B31 controla el rol. |
| D01-04 | ¿Qué hacemos si el inmueble vendido vuelve como alquiler? | A | Crear otra oferta | B04 impide conversión directa. B31 y PR07 verifican la reoferta. |


## D02 · R01 · Responsable técnico

**Supuesto para preparar el trabajo**

Trabajar en aislamiento con datos sintéticos y dos puntos geográficos distintos. Exigir contención y recuperación verificables, versiones compatibles, cupos, trazas y reversión probada.

**Validación pendiente**

Responsable técnico debe identificar recursos, aprobar cambios sensibles y adjuntar las pruebas de aislamiento y recuperación. No se presume acceso ni entorno listo. Aprobar antes de B93 la ficha de carga por agencia, operación y versión.

Exigen la decisión B02, B08, B10, B12, B83, B84, B85, B75, B86, B93 · Otros trabajos relacionados B09, B11, B22, B23, B87, B27, B91, B92

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D02-01 | ¿Qué información autorizan a reproducir en el entorno técnico? | A | Datos inventados de prueba | B02 aísla ejemplos. B12 carga datos controlados. |
| D02-02 | ¿Qué ubicación podemos usar para demostrar que una entrada es privada? | B | Puntos ficticios separados | B08 compara antes y después. B22 y B23 repiten con PR08. |
| D02-03 | ¿Qué debe demostrar Coevo antes de levantar los servicios y cambiar datos de prueba? | A | Verificar y ensayar antes | B09 precede a B10. B12 prueba interrupción y recuperación. |
| D02-04 | ¿Qué evidencia necesita el responsable técnico para autorizar una versión? | B | Entrega reversible y medible | B83 prueba reversión, B84 reserva capacidad, B85 mide y B75 compara RN08. |


## D03 · R03 · Romero y Coevo

**Supuesto para preparar el trabajo**

Dos agencias de ensayo con marca y canal institucional autorizados. Clerk identifica. La API requiere membresía activa por agencia. R administra y aprueba, O prepara y reserva, S sólo ayuda donde se lo asignó.

**Validación pendiente**

Completar canal, nombre, identificadores, matriz por persona, suplente y autorización técnica de acceso. Comprobar revocación y protección del último R.

Exigen la decisión B13, B14, B15, B16 · Otros trabajos relacionados B11, B17, B76, B29, B31, B33

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D03-01 | ¿Qué nombre, dirección del catálogo y canal identifican a la agencia de ensayo? | A | Marca autorizada y canal de ensayo | B14 configura ambas agencias. B33 comprueba la marca. |
| D03-02 | ¿Cuándo puede entrar alguien invitado por la agencia? | B | Al activar el vínculo correcto | B13 registra autorización. B15 y B16 verifican acceso y revocación. |
| D03-03 | ¿Qué puede hacer el asesor y qué se reserva a la persona responsable? | A | Operador prepara, responsable decide | B13 fija roles. B16, B29 y B31 prueban la separación. |
| D03-04 | ¿Qué acceso necesita soporte y quién reemplaza al último responsable? | B | Soporte asignado con límites | B16 y B17 prueban revocación y PR02 protege al último responsable. |


## D06 · R03 · Romero y Coevo

**Supuesto para preparar el trabajo**

Reconstruir consultas sin datos de compradores para comparar métodos. Acceso por función. Definir custodia y retiro por conjunto. Excluir pedidos guardados, captación y recontacto.

**Validación pendiente**

Acordar finalidad, campos, custodio, repositorio, acceso, fecha de retiro y comprobación sobre copias. Hasta entonces sólo casos sintéticos internos.

Exigen la decisión B13 · Otros trabajos relacionados B02, B85, B17, B37, B92, B63, B64

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D06-01 | ¿Qué puede quedar de una consulta para repetirla sin identificar al comprador? | A | Caso reconstruido sin identidad | B13 aprueba el ejemplo. B63 usa un código sin datos personales. |
| D06-02 | ¿Para qué se pueden utilizar los casos una vez seleccionados? | B | Comparación acordada con Romero | B13 define el uso. B63 compara y B64 evalúa sin avisos. |
| D06-03 | ¿Quién puede ver los casos y las evidencias del ensayo? | B | Acceso limitado por función | B13 fija custodios. B85 y B92 verifican trazas depuradas. |
| D06-04 | ¿Cuándo se elimina o revisa el material de prueba y quién lo comprueba? | A | Fecha acordada por conjunto | B13 anota plazos. Añadir verificación manual al acta de B64. |


## D04 · R04 · Romero y producto

**Supuesto para preparar el trabajo**

Campo con superficie ofrecida confirmada. Casa con cubierta, terreno separado opcional. Un lote por oferta con fracción y medida confirmadas. Precio confirmado o consulta expresa, precisión aproximada salvo permiso y ficha textual autorizada sin fotos. Sólo R aprueba cada versión.

**Validación pendiente**

Romero y Producto deben ratificar mínimos, etiquetas, monedas y bases, derechos, precisión y ejemplos por tipo. No inferir autorización sobre ninguna ficha individual. Acordar seis tipos, retiro de acceso, revisión de origen, redondeo y filtros.

Exigen la decisión B18, B20, B22, B23, B24, B25, B77, B86, B88, B28, B29 · Otros trabajos relacionados B05, B08, B21, B26, B27, B32, B33, B34, B35, B90, B82

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D04-01 | ¿Qué debe tener un campo para pasar de borrador a revisión? | A | Exigir hectáreas ofrecidas confirmadas | B18 y B20 capturan datos. B77 y B28 prueban el faltante. |
| D04-02 | ¿Qué medidas debe mostrar una casa y cuáles pueden faltar? | B | Exigir cubierta y separar terreno | B20 y B77 documentan el mínimo. B34 verifica los 120 m². |
| D04-03 | ¿Qué unidad se ofrece cuando llega un plano de loteo? | B | Una oferta por lote confirmado | B24 y B25 revisan el lote 8. B77 y PR09 cubren el bloqueo. |
| D04-04 | ¿Cuándo se muestra un precio, cuándo queda pendiente y cuándo figura «a consultar»? | A | Precio confirmado o elección expresa | B20 y B28 rechazan ambigüedad. B33 omite financiación no informada. |
| D04-05 | ¿Cómo se interpretan los límites de superficie y presupuesto? | A | Respetar las palabras del filtro | B20, B34 y B35 verifican el límite con PR11 y PR24. |
| D04-06 | ¿Qué ubicación puede ver un visitante y cuándo se indica el acceso exacto? | B | Aproximada salvo permiso expreso | B22, B23 y B27 comprueban ficha, navegación y foto con PR08. |
| D04-07 | ¿Se puede publicar sin fotos y qué pasa si se revoca la portada? | A | Admitir ficha textual autorizada | B26 y B88 impiden contarlas. B27 y B33 prueban la vista sin foto. |
| D04-08 | ¿Quién aprueba una versión y qué cambios obligan a revisarla de nuevo? | B | Responsable aprueba cada versión | B28 revisa y B29 registra. B32 corta la difusión si hay riesgo. |


## D05 · R08 · Responsable comercial

**Supuesto para preparar el trabajo**

Reserva bloqueante sin liberación automática. Sólo R libera con motivo o registra un cierre directo documentado. Mantener el QR, respetar la baja y revalidar antes de copiar o cancelar sin abrir un canal.

**Validación pendiente**

Validar texto por estado, hechos y respaldo de cierre directo, rol, liberación, impresión y límite de salida. Un supuesto de diseño no autoriza cierres reales. Validar matriz comercial, cierre sólo en publicada disponible si es directo y saludo local.

Exigen la decisión B30, B31, B32, B33, B36, B37 · Otros trabajos relacionados B04, B06, B07, B16, B89, B38, B39, B63

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D05-01 | ¿Qué debe mostrar un enlace ya compartido cuando se reserva la propiedad? | A | Indicar «Reservada» sin ofrecer | B30 y B33 muestran estado. B38 y PR10 comprueban bloqueo. |
| D05-02 | ¿Qué permite levantar una reserva o retirar una oferta reservada? | B | Confirmación del responsable | B30 libera con confirmación. B32 retira tras resolver la reserva. |
| D05-03 | ¿Se admite cerrar una venta o alquiler sin reserva previa? | B | Permitir cierre directo documentado | B31 prueba venta y alquiler con y sin reserva. B04 evita doble cierre. |
| D05-04 | ¿Qué puede seguir mostrando una impresión o un QR antiguo? | A | QR estable y baja visible | B36 usa el navegador. B89 y PR40 verifican respuesta 410. |
| D05-05 | ¿Qué datos debe contener la respuesta y cuándo se interrumpe? | A | Revisar y volver a consultar | B37 prepara y B38 vuelve a leer. Si cambia, descartar y repetir PR10. |
| D05-06 | ¿Dónde termina el ensayo de respuesta? | B | Preparar, copiar o cancelar | B37 y B38 rechazan pedido, teléfono y apertura. B63 mide hasta estar listo. |


## D07 · R11 · Operación de Coevo

**Supuesto para preparar el trabajo**

Conciliar ante diferencias, mantener la baja, asignar titular y suplente por canal y exigir constancia propia. Probar el retorno a la planilla sin reactivar retiradas.

**Validación pendiente**

Operaciones confirma con Romero la fuente, dos canales de ensayo, responsables, suplencias, plazos y comprobantes. Canal sin dueño o sin verificación queda pendiente.

Exigen la decisión B60a, B60b · Otros trabajos relacionados B32, B93, B56, B57, B64

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D07-01 | ¿Dónde se resuelve una diferencia entre planilla y catálogo de ensayo? | B | Conciliar antes de reactivar | B56 identifica la diferencia. B60b demuestra retorno sin reactivar. |
| D07-02 | ¿Quién controla cada canal y cuánto puede tardar? | A | Titular y suplente identificados | B60a documenta el acuerdo. B60b cronometra dos canales de prueba. |
| D07-03 | ¿Qué prueba alcanza para marcar una baja externa como completa? | B | Comprobar cada canal | B60b prueba una baja confirmada y una pendiente con AC3. |
| D07-04 | ¿Cómo volverían a la planilla si el catálogo deja de ser fiable? | A | Congelar y conciliar antes de seguir | B60b prueba la guía tras B56. B57 repite AC3 con esa evidencia. |


## D08 · R11 · Responsable del servicio

**Supuesto para preparar el trabajo**

Definir pérdida tolerable, tiempo hasta volver a manual y plazo máximo de recuperación. Restaurar SQL, objetos, permisos, trabajos y RN08 juntos. Conciliar resultados inciertos sin repetir el efecto.

**Validación pendiente**

Faltan los tres umbrales, horario, contacto de soporte, suplente, escalamiento, mediciones y aceptación del servicio. Sin límites ratificados no se declara cumplimiento.

Exigen la decisión B54, B55, B94, B59, B61 · Otros trabajos relacionados B12, B84, B87, B88, B91, B81, B48, B60a, B92, B93, B60b, B57

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D08-01 | ¿Cuánto trabajo habría que poder recuperar tras una falla? | A | Fijar un límite verificable | B54 mide la pérdida. B94 repite con imágenes y reglas. |
| D08-02 | ¿Cuánto puede estar detenido el circuito y cuándo se vuelve a la planilla? | B | Fijar dos umbrales y medirlos | B55 cronometra. B60b ensaya el paso manual y B94 la recuperación. |
| D08-03 | ¿Qué elementos deben recuperarse juntos para volver a operar? | B | Base, objetos, permisos, cola y RN08 | B54 y B94 ejecutan PR46. B59 recibe el acta de diferencias resueltas. |
| D08-04 | ¿Quién responde si se corta la conexión al confirmar una reserva? | A | Consultar y conciliar el intento | B55 simula la pérdida. B92 alerta y B61 verifica la cobertura. |


## D10 · R13 · Producto y Romero

**Supuesto para preparar el trabajo**

Comparar doce pares en diez días hábiles hasta la primera respuesta correcta. Alternar métodos. Meta propuesta de 30 % con fallos no crecientes, menos minutos combinados y evaluación de pago por separado. Reservar cierre posterior al corte.

**Validación pendiente**

Acordar casos, sustituciones, orden, criterio de error, meta, agenda y decisor económico. Los importes, las mediciones y la voluntad de pago siguen desconocidos. Ratificar reloj hasta E04_06 y ventana posterior al corte.

Exigen la decisión B61, B63, B64 · Otros trabajos relacionados B37, B38, B39

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D10-01 | ¿Qué consultas representan el trabajo que quieren comparar? | B | Cuatro campos, cuatro casas y cuatro lotes | B61 fija la muestra. B63 mide diez días hábiles y registra exclusiones. |
| D10-02 | ¿Qué resultado se considera correcto y cuándo se para el reloj? | A | Hasta texto y enlace correctos | B37 y B38 verifican datos. B63 conserva el intento y el total. |
| D10-03 | ¿Cómo se evita que el segundo método gane porque ya conocen el caso? | A | Alternar el primer método | B61 aprueba el orden. B63 anota método y secuencia. |
| D10-04 | ¿Qué hacemos si un intento falla o falta una respuesta de un método? | B | Repetir o sustituir el par completo | B63 repite ambos métodos si cambia el caso. Extender si faltan pares. |
| D10-05 | ¿Qué mejora de tiempo justificaría seguir evaluando? | A | Probar una meta del 30 % | B61 registra la meta. B63 calcula y B64 revisa las demás condiciones. |
| D10-06 | ¿Qué pesa más si se responde más rápido pero aumenta el trabajo o hay errores? | B | No aumentar fallos y reducir trabajo total | B63 conserva intentos y minutos. B64 revisa si suben errores o no hay ahorro. |
| D10-07 | ¿Qué estarían dispuestos a pagar si el resultado cumple lo acordado? | A | Compromiso identificable | B61 acuerda la pregunta. B64 documenta los tres conceptos y evidencia, sin cobrar. |
| D10-08 | ¿Cuándo podrán analizar el resultado después del último caso? | B | Reservar una ventana posterior | Mover B64 si hace falta. Sus 18 h y USD 510 ya están incluidos. Estimar sólo excedentes. |


## D12 · R13 · Producto, Romero y técnica

**Supuesto para preparar el trabajo**

Evaluar sólo faltantes de RN08 con tres tipos y tres variantes por agencia. Comparar versiones y discrepancias en sombra sin efectos. Ante fallo bloquear lo dependiente y volver al lote sano. RN31 y RN33 quedan inactivos.

**Validación pendiente**

Faltan lote y versión por agencia, cotejo de casos, prueba de retorno y conformidad de Producto, Romero y técnica. B59 requiere aceptación real del lote. El ejemplo RN08-S2.1 queda pendiente de ensayos en ambos servicios.

Exigen la decisión B59 · Otros trabajos relacionados B83, B75, B76, B77, B78, B28, B29, B81, B82, B94, B57

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D12-01 | ¿Qué puede decidir el motor de reglas en esta prueba? | A | Únicamente mínimos de publicación | B77 configura y B29 valida. B59 acepta sólo ese lote. |
| D12-02 | ¿Qué ejemplos demostrarían que la tabla refleja la práctica de Romero? | B | Probar completos, incompletos y límites | B77 y B82 comparan casos. B28 repite PR21 y PR29. |
| D12-03 | ¿Qué hacer si dos agencias o dos réplicas evalúan distinto? | A | Comparar por agencia y versión | B76 separa políticas. B82 compara en sombra sin efectos. B59 contrasta réplicas. |
| D12-04 | ¿Qué operaciones deben seguir disponibles al fallar la evaluación? | B | Frenar lo dependiente y volver a la versión sana | B78 prueba retorno. B81 revalida y B59 exige PR32. |


## D17 · R13 · Romero y titular del servicio

**Supuesto para preparar el trabajo**

Exigir candidata vigente, ocho críticos y 43 pruebas con evidencia. Tras B59 y B60b, exigir autorización expresa de Romero y titular del servicio, acotada por fecha, versión, soporte y participantes. B61 la comprueba antes de B63.

**Validación pendiente**

No hay firmas ni permiso de inicio en esta edición. Faltan actas de D08, D10 y D12, alcance, fechas, suplentes, autoridad de detención y dos conformidades. Sólo ensayos internos autorizados. Exigir ambas conformidades para la misma versión y período.

Exigen la decisión B61 · Otros trabajos relacionados B60b, B57, B59, B63

| ID | Pregunta original | Opción | Recomendación | Efecto inicial |
| --- | --- | --- | --- | --- |
| D17-01 | ¿Qué versión y qué evidencia tienen delante para decidir si se inicia? | A | Misma candidata con evidencia completa | B57 reúne la regresión. B59 acepta y B61 verifica la coincidencia. |
| D17-02 | ¿Qué actividades autorizan exactamente las dos partes? | B | Ensayo acotado con Romero | B61 verifica D08, D10 y D12. B63 sólo usa la muestra acordada. |
| D17-03 | ¿Quién puede detener la prueba y cómo se retoma el trabajo manual? | A | Detener, preservar y volver al circuito probado | B60b y B57 demuestran AC3. B61 identifica quién detiene B63 y coordina retorno. |
| D17-04 | ¿Existe conformidad expresa de ambas partes para estas condiciones y fechas? | B | Ambas partes confirman el alcance vigente | B61 verifica las dos firmas después de B59 y B60b. Sólo entonces iniciar B63. |
