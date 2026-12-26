# Once decisiones por validar · R14-S6

**Romero · Arquitectura R3 · Propuesta para validar.** Las once decisiones permanecen pendientes. Este documento no autoriza el piloto.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

Las 54 opciones siguen como hipótesis. Las precisiones de S6 se incluyen en la columna de trabajo y quedan sujetas a validación. Conservar la respuesta real y su evidencia en [Supuestos-54](trazabilidad/Supuestos-54.csv) y [Decisiones](trazabilidad/Decisiones.csv).

## D01 · R01 · Producto y Romero

**Supuesto de trabajo**

Revisar las once referencias una por una. Si faltan fuente, vigencia o permiso, mantener oculta la oferta. Confirmar importes argentinos. R u O reservan y sólo R cierra. Reofertar crea una referencia nueva.

**Validación pendiente**

Verificar las once fichas, en especial la de 188 ha, el evento de reserva, los responsables y el respaldo de cierre. No se supone que las fichas estén vigentes.

Requisito de B01, B03, B04 · Otras tareas relacionadas B05, B06, B09, B21, B30, B31, B56

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D01-01 | ¿Qué evidencia alcanza para dar por vigente cada una de las once referencias? | B | Validar cada referencia | Validar cada referencia. Permite verificar cada oferta por separado sin frenar la revisión de las demás. | B01 registra la decisión y B56 vuelve a cotejarla. |
| D01-02 | ¿Cómo se confirma el importe si cambia la puntuación? | A | Confirmar la lectura local | Confirmar la lectura local. Mostrar el valor interpretado evita cambiar el monto por un error de formato. | B03 prueba ambos valores. B31 verifica el cierre guardado. |
| D01-03 | ¿Qué hecho permite reservar y quién puede confirmar el cierre? | B | Operador o responsable reserva, responsable cierra | Operador o responsable reserva, responsable cierra. Separa el bloqueo comercial rápido del cierre y de la consulta del importe privado. | B04 y B30 prueban concurrencia. B31 controla el rol. |
| D01-04 | ¿Qué hacemos si el inmueble vendido vuelve como alquiler? | A | Crear otra oferta | Crear otra oferta. Otra referencia evita que el enlace viejo parezca ofrecer el nuevo negocio. | B04 impide conversión directa. B31 y PR07 verifican la reoferta. |

## D02 · R01 · Responsable técnico

**Supuesto de trabajo**

Trabajar en aislamiento con datos sintéticos y dos puntos geográficos distintos. Exigir contención y recuperación verificables, versiones compatibles, cupos, trazas y reversión probada.

**Validación pendiente**

Responsable técnico debe identificar recursos, aprobar cambios sensibles y adjuntar las pruebas de aislamiento y recuperación. No se presume acceso ni entorno listo. Aprobar antes de B93 la ficha de carga por agencia, operación y versión.

Requisito de B02, B08, B10, B12, B83, B84, B85, B75, B86, B93 · Otras tareas relacionadas B09, B11, B22, B23, B87, B27, B91, B92

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D02-01 | ¿Qué información autorizan a reproducir en el entorno técnico? | A | Datos inventados de prueba | Datos inventados de prueba. Un conjunto sintético permite repetir la prueba sin copiar la cartera real completa. | B02 aísla ejemplos. B12 carga datos controlados. |
| D02-02 | ¿Qué ubicación podemos usar para demostrar que una entrada es privada? | B | Puntos ficticios separados | Puntos ficticios separados. Con dos puntos distintos se puede comprobar que la edición no mueve el acceso. | B08 compara antes y después. B22 y B23 repiten con PR08. |
| D02-03 | ¿Qué debe demostrar Coevo antes de levantar los servicios y cambiar datos de prueba? | A | Verificar y ensayar antes | Exigir autorización y prueba antes de cambios. El supuesto no concede permisos técnicos. | B09 precede a B10. B12 prueba interrupción y recuperación. |
| D02-04 | ¿Qué evidencia necesita el responsable técnico para autorizar una versión? | B | Entrega reversible y medible | Entrega reversible y medible. Una versión debe poder retirarse sin perder la capacidad de frenar una publicación. | B83 prueba reversión, B84 reserva capacidad, B85 mide y B75 compara RN08. |

## D03 · R03 · Romero y Coevo

**Supuesto de trabajo**

Dos agencias de ensayo con marca y canal institucional autorizados. Clerk identifica. La API requiere membresía activa por agencia. R administra y aprueba, O prepara y reserva, S sólo ayuda donde se lo asignó. P recupera acceso administrativo mínimo durante suspensión. Verificar el tratamiento restrictivo de avisos en suspensión.

**Validación pendiente**

Completar canal, nombre, identificadores, matriz por persona, suplente y autorización técnica de acceso. Comprobar revocación y protección del último R. Validar quién controla identidad, permisos y reactivación.

Requisito de B13, B14, B15, B16 · Otras tareas relacionadas B11, B17, B76, B29, B31, B33

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D03-01 | ¿Qué nombre, dirección del catálogo y canal identifican a la agencia de ensayo? | A | Marca autorizada y canal de ensayo | Usar marca autorizada y canal institucional de ensayo sólo tras confirmación. Antes, datos ficticios diferenciados en pruebas internas. | B14 configura ambas agencias. B33 comprueba la marca. |
| D03-02 | ¿Cuándo puede entrar alguien invitado por la agencia? | B | Al activar el vínculo correcto | Al activar el vínculo correcto. Identificar a una persona no decide en qué inmobiliaria puede trabajar. | B13 registra autorización. B15 y B16 verifican acceso y revocación. |
| D03-03 | ¿Qué puede hacer el asesor y qué se reserva a la persona responsable? | A | Operador prepara, responsable decide | Operador prepara, responsable decide. La aprobación identificada permite saber quién autorizó cada versión. | B13 fija roles. B16, B29 y B31 prueban la separación. |
| D03-04 | ¿Qué acceso necesita soporte y quién reemplaza al último responsable? | B | Soporte asignado con límites | Soporte asignado con límites. Una asignación por agencia limita la intervención y deja una persona a cargo. P es plataforma, distinto de soporte. Sólo P puede reactivar una agencia suspendida tras la verificación requerida. | B16 y B17 prueban revocación y PR02 protege al último responsable. B17 exige AC4 con respuesta perdida. |

## D06 · R03 · Romero y Coevo

**Supuesto de trabajo**

Reconstruir consultas sin datos de compradores para comparar métodos. Acceso por función. Definir custodia y retiro por conjunto. Excluir pedidos guardados, captación y recontacto. Exigir RN28 en las muestras aunque el CRM esté fuera.

**Validación pendiente**

Acordar finalidad, campos, custodio, repositorio, acceso, fecha de retiro y comprobación sobre copias. Hasta entonces sólo casos sintéticos internos. Identificar custodio, permisos y evidencia de retiro comprobado.

Requisito de B13 · Otras tareas relacionadas B02, B85, B17, B37, B92, B63, B64

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D06-01 | ¿Qué puede quedar de una consulta para repetirla sin identificar al comprador? | A | Caso reconstruido sin identidad | Caso reconstruido sin identidad. Recrear la necesidad comercial evita conservar texto, números o combinaciones identificables. Exigir custodio y retiro de muestras. | B13 aprueba el ejemplo. B63 usa un código sin datos personales. |
| D06-02 | ¿Para qué se pueden utilizar los casos una vez seleccionados? | B | Comparación acordada con Romero | Comparación acordada con Romero. Un permiso para medir no acredita autorización para recontactar. | B13 define el uso. B63 compara y B64 evalúa sin avisos. |
| D06-03 | ¿Quién puede ver los casos y las evidencias del ensayo? | B | Acceso limitado por función | Acceso limitado por función. Separar evidencias y accesos reduce la información que circula durante el soporte. | B13 fija custodios. B85 y B92 verifican trazas depuradas. |
| D06-04 | ¿Cuándo se elimina o revisa el material de prueba y quién lo comprueba? | A | Fecha acordada por conjunto | Acordar eliminación por conjunto y comprobarla. El plazo y el custodio no están confirmados. | B13 anota plazos. Añadir verificación manual al acta de B64. |

## D04 · R04 · Romero y producto

**Supuesto de trabajo**

Campo con superficie ofrecida confirmada. Casa con cubierta, terreno separado opcional. Un lote por oferta con fracción y medida confirmadas. Precio confirmado o consulta expresa, precisión aproximada salvo permiso y ficha textual autorizada sin fotos. Sólo R aprueba cada versión. Para casa sólo total o consulta. Exacta confirmada puede carecer de navegación. La precisión exacta exige respaldo local por entrada y revisión, distinto de navegación.

**Validación pendiente**

Romero y Producto deben ratificar mínimos, etiquetas, monedas y bases, derechos, precisión y ejemplos por tipo. No inferir autorización sobre ninguna ficha individual. Acordar seis tipos, retiro de acceso, revisión de origen, redondeo y filtros. Ratificar exclusión por ha en casa y tratamiento de exacta sin llegada. Definir emisor, alcance, vencimiento y baja del respaldo.

Requisito de B18, B20, B22, B23, B24, B25, B77, B86, B88, B28, B29 · Otras tareas relacionadas B05, B08, B21, B26, B27, B32, B33, B34, B35, B90, B82

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D04-01 | ¿Qué debe tener un campo para pasar de borrador a revisión? | A | Exigir hectáreas ofrecidas confirmadas | Exigir hectáreas ofrecidas confirmadas. Sin superficie ofrecida confirmada, el total calculado puede corresponder a otra fracción. | B18 y B20 capturan datos. B77 y B28 prueban el faltante. |
| D04-02 | ¿Qué medidas debe mostrar una casa y cuáles pueden faltar? | B | Exigir cubierta y separar terreno | Exigir cubierta y separar terreno. Un terreno grande no cumple por sí solo un pedido de superficie cubierta. Casa por ha permanece en borrador. Ratificar total o consulta. | B20 y B77 documentan el mínimo. B34 verifica los 120 m². |
| D04-03 | ¿Qué unidad se ofrece cuando llega un plano de loteo? | B | Una oferta por lote confirmado | Una oferta por lote confirmado. Cada fracción necesita identidad y disponibilidad propias. | B24 y B25 revisan el lote 8. B77 y PR09 cubren el bloqueo. |
| D04-04 | ¿Cuándo se muestra un precio, cuándo queda pendiente y cuándo figura «a consultar»? | A | Precio confirmado o elección expresa | Precio confirmado o elección expresa. La falta de un dato no debería aparentar una estrategia comercial. | B20 y B28 rechazan ambigüedad. B33 omite financiación no informada. |
| D04-05 | ¿Cómo se interpretan los límites de superficie y presupuesto? | A | Respetar las palabras del filtro | Respetar las palabras del filtro. La misma consulta debe devolver lo mismo en mapa y lista sin redondear primero. | B20, B34 y B35 verifican el límite con PR11 y PR24. |
| D04-06 | ¿Qué ubicación puede ver un visitante y cuándo se indica el acceso exacto? | B | Aproximada salvo permiso expreso | Aproximada salvo permiso expreso. Permite buscar por zona sin convertir el contorno en una indicación de llegada. Separar permiso de precisión y de navegación. Se propone constancia privada en permiso_precision antes de confirmar. Validar emisor, plazo, ubicación y baja. | B22, B23 y B27 comprueban ficha, navegación y foto con PR08. B22 y B23 distinguen registro de respaldo y PUT. |
| D04-07 | ¿Se puede publicar sin fotos y qué pasa si se revoca la portada? | A | Admitir ficha textual autorizada | Admitir ficha textual autorizada. Una ficha textual puede seguir siendo útil cuando ninguna foto es apta, si se autoriza esa modalidad. | B26 y B88 impiden contarlas. B27 y B33 prueban la vista sin foto. |
| D04-08 | ¿Quién aprueba una versión y qué cambios obligan a revisarla de nuevo? | B | Responsable aprueba cada versión | Responsable aprueba cada versión. El enlace debe conservar la última revisión aprobada mientras se comprueba la corrección. | B28 revisa y B29 registra. B32 corta la difusión si hay riesgo. |

## D05 · R08 · Responsable comercial

**Supuesto de trabajo**

Reserva bloqueante sin liberación automática. Sólo R libera con motivo o registra un cierre directo documentado. Mantener el QR, respetar la baja y revalidar antes de copiar o cancelar sin abrir un canal.

**Validación pendiente**

Validar texto por estado, hechos y respaldo de cierre directo, rol, liberación, impresión y límite de salida. Un supuesto de diseño no autoriza cierres reales. Validar matriz comercial, cierre sólo en publicada disponible si es directo y saludo local.

Requisito de B30, B31, B32, B33, B36, B37 · Otras tareas relacionadas B04, B06, B07, B16, B89, B38, B39, B63

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D05-01 | ¿Qué debe mostrar un enlace ya compartido cuando se reserva la propiedad? | A | Indicar «Reservada» sin ofrecer | Indicar «Reservada» sin ofrecer. Comunicar el estado evita seguir ofreciendo algo bloqueado. | B30 y B33 muestran estado. B38 y PR10 comprueban bloqueo. |
| D05-02 | ¿Qué permite levantar una reserva o retirar una oferta reservada? | B | Confirmación del responsable | Confirmación del responsable. Un vencimiento supuesto puede volver a ofrecer el inmueble por error. | B30 libera con confirmación. B32 retira tras resolver la reserva. |
| D05-03 | ¿Se admite cerrar una venta o alquiler sin reserva previa? | B | Permitir cierre directo documentado | Permitir cierre directo documentado. Un cierre respaldado evita inventar una reserva. Acordar los supuestos de excepción. | B31 prueba venta y alquiler con y sin reserva. B04 evita doble cierre. |
| D05-04 | ¿Qué puede seguir mostrando una impresión o un QR antiguo? | A | QR estable y baja visible | QR estable y baja visible. Podemos controlar futuras consultas y nuevas impresiones, no recuperar copias ya entregadas. | B36 usa el navegador. B89 y PR40 verifican respuesta 410. |
| D05-05 | ¿Qué datos debe contener la respuesta y cuándo se interrumpe? | A | Revisar y volver a consultar | Revisar y volver a consultar. La comprobación final evita reutilizar un precio o una disponibilidad que ya cambiaron. | B37 prepara y B38 vuelve a leer. Si cambia, descartar y repetir PR10. |
| D05-06 | ¿Dónde termina el ensayo de respuesta? | B | Preparar, copiar o cancelar | Preparar, copiar o cancelar. La copia local mide preparación sin solicitar teléfonos ni abrir una vía de envío. | B37 y B38 rechazan pedido, teléfono y apertura. B63 mide hasta estar listo. |

## D07 · R11 · Operación de Coevo

**Supuesto de trabajo**

Conciliar ante diferencias, mantener la baja, asignar titular y suplente por canal y exigir constancia propia. Probar el retorno a la planilla sin reactivar retiradas.

**Validación pendiente**

Operaciones confirma con Romero la fuente, dos canales de ensayo, responsables, suplencias, plazos y comprobantes. Canal sin dueño o sin verificación queda pendiente.

Requisito de B60a, B60b · Otras tareas relacionadas B32, B93, B56, B57, B64

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D07-01 | ¿Dónde se resuelve una diferencia entre planilla y catálogo de ensayo? | B | Conciliar antes de reactivar | Conciliar antes de reactivar. Mientras se investiga, evitar ofrecer la referencia discordante. | B56 identifica la diferencia. B60b demuestra retorno sin reactivar. |
| D07-02 | ¿Quién controla cada canal y cuánto puede tardar? | A | Titular y suplente identificados | Titular y suplente identificados. Un nombre, un reemplazo y un plazo permiten detectar una baja desatendida. | B60a documenta el acuerdo. B60b cronometra dos canales de prueba. |
| D07-03 | ¿Qué prueba alcanza para marcar una baja externa como completa? | B | Comprobar cada canal | Comprobar cada canal. La acción local y la comprobación externa son dos hechos diferentes. | B60b prueba una baja confirmada y una pendiente con AC3. |
| D07-04 | ¿Cómo volverían a la planilla si el catálogo deja de ser fiable? | A | Congelar y conciliar antes de seguir | Congelar y conciliar antes de seguir. Un operador debe poder volver a la fuente acordada sin reintroducir bajas. | B60b prueba la guía tras B56. B57 repite AC3 con esa evidencia. |

## D08 · R11 · Responsable del servicio

**Supuesto de trabajo**

Definir pérdida tolerable, tiempo hasta volver a manual y plazo máximo de recuperación. Restaurar SQL, objetos, permisos, trabajos y RN08 juntos. Conciliar resultados inciertos sin repetir el efecto. Exigir PR46 con los dos estados de preparación.

**Validación pendiente**

Faltan los tres umbrales, horario, contacto de soporte, suplente, escalamiento, mediciones y aceptación del servicio. Sin límites ratificados no se declara cumplimiento.

Requisito de B54, B55, B94, B59, B61 · Otras tareas relacionadas B12, B84, B87, B88, B91, B81, B48, B60a, B92, B93, B60b, B57

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D08-01 | ¿Cuánto trabajo habría que poder recuperar tras una falla? | A | Fijar un límite verificable | Fijar y verificar pérdida tolerable en minutos y qué hechos conciliar siempre. Valor pendiente. | B54 mide la pérdida. B94 repite con imágenes y reglas. |
| D08-02 | ¿Cuánto puede estar detenido el circuito y cuándo se vuelve a la planilla? | B | Fijar dos umbrales y medirlos | Acordar tiempo hasta pasar a manual y máximo hasta recuperar el servicio. Ambos valores pendientes. | B55 cronometra. B60b ensaya el paso manual y B94 la recuperación. |
| D08-03 | ¿Qué elementos deben recuperarse juntos para volver a operar? | B | Base, objetos, permisos, cola y RN08 | Base, objetos, permisos, cola y RN08. Un catálogo que abre puede seguir exponiendo material que ya no se autorizó. | B54 y B94 ejecutan PR46. B59 recibe el acta de diferencias resueltas. |
| D08-04 | ¿Quién responde si se corta la conexión al confirmar una reserva? | A | Consultar y conciliar el intento | Consultar y conciliar el intento. Un segundo intento nuevo puede duplicar efectos si el primer cambio quedó guardado. | B55 simula la pérdida. B92 alerta y B61 verifica la cobertura. |

## D10 · R13 · Producto y Romero

**Supuesto de trabajo**

Comparar doce pares en diez días hábiles hasta la primera respuesta correcta. Alternar métodos. Meta propuesta de 30 % con fallos no crecientes, menos minutos combinados y evaluación de pago por separado. Reservar cierre posterior al corte. Registrar jornadas hábiles, fechas, inicio y fin por método, conciliando cada duración. Exigir orden temporal entre rondas de cada caso, aun intercaladas. Acordar el formato de folio y la coincidencia de texto entre revisión y copia.

**Validación pendiente**

Acordar casos, sustituciones, orden, criterio de error, meta, agenda y decisor económico. Los importes, las mediciones y la voluntad de pago siguen desconocidos. Ratificar reloj hasta E04_06 y ventana posterior al corte. Ratificar días completos, feriados, protocolo de sustitución y cronometraje. Acordar reloj local, precisión al segundo y conciliación de solapes.

Requisito de B61, B63, B64 · Otras tareas relacionadas B37, B38, B39

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D10-01 | ¿Qué consultas representan el trabajo que quieren comparar? | B | Cuatro campos, cuatro casas y cuatro lotes | Cuatro campos, cuatro casas y cuatro lotes. Separar inventario y casos evita crear una propiedad ficticia sólo para completar el conteo. | B61 fija la muestra. B63 mide diez días hábiles y registra exclusiones. |
| D10-02 | ¿Qué resultado se considera correcto y cuándo se para el reloj? | A | Hasta texto y enlace correctos | Hasta texto y enlace correctos. Medir sólo el primer intento premiaría una respuesta incompleta. Registrar fecha, inicio, fin y segundos de cada método. | B37 y B38 verifican datos. B63 conserva el intento y el total. |
| D10-03 | ¿Cómo se evita que el segundo método gane porque ya conocen el caso? | A | Alternar el primer método | Alternar el primer método. Alternar el orden reduce el efecto de aprendizaje y deja el procedimiento reproducible. | B61 aprueba el orden. B63 anota método y secuencia. |
| D10-04 | ¿Qué hacemos si un intento falla o falta una respuesta de un método? | B | Repetir o sustituir el par completo | Repetir o sustituir el par completo. Conservar el intento y sustituir sólo según un criterio previo evita elegir resultados favorables. Repetir ambos lados y mantener errores y minutos. El inicio de la nueva ronda nunca antecede al último fin del mismo código. Se admite igualdad al segundo. | B63 repite ambos métodos si cambia el caso. Extender si faltan pares. B63 y B64 rechazan inversión y solape. |
| D10-05 | ¿Qué mejora de tiempo justificaría seguir evaluando? | A | Probar una meta del 30 % | Probar el 30 % de reducción como hipótesis de D10. No hay medición real. | B61 registra la meta. B63 calcula y B64 revisa las demás condiciones. |
| D10-06 | ¿Qué pesa más si se responde más rápido pero aumenta el trabajo o hay errores? | B | No aumentar fallos y reducir trabajo total | No aumentar fallos y reducir trabajo total. Evita confundir velocidad con calidad o trasladar trabajo de Romero a Coevo. | B63 conserva intentos y minutos. B64 revisa si suben errores o no hay ahorro. |
| D10-07 | ¿Qué estarían dispuestos a pagar si el resultado cumple lo acordado? | A | Compromiso identificable | Preguntar por alta, abono y soporte con importe, moneda, periodicidad y decisor. Compromiso identificable es el criterio a contrastar. No hay respuesta, monto ni voluntad de pago confirmados. | B61 acuerda la pregunta. B64 documenta los tres conceptos y evidencia, sin cobrar. |
| D10-08 | ¿Cuándo podrán analizar el resultado después del último caso? | B | Reservar una ventana posterior | Reservar una ventana posterior. Con una persona por perfil y jornadas de ocho horas, ese corte requiere al menos el día hábil siguiente. Comprobar las fechas hábiles en Jornadas. | Mover B64 si hace falta. Sus 18 h y USD 510 ya están incluidos. Estimar sólo excedentes. |

## D12 · R13 · Producto, Romero y técnica

**Supuesto de trabajo**

Evaluar sólo faltantes de RN08 con tres tipos y tres variantes por agencia. Comparar versiones y discrepancias en sombra sin efectos. Ante fallo bloquear lo dependiente y volver al lote sano. RN31 y RN33 quedan inactivos. Cotejar versión y lotes por agencia con actas externas D12. Confirmar versión y lotes literales con salida validada por agencia.

**Validación pendiente**

Faltan lote y versión por agencia, cotejo de casos, prueba de retorno y conformidad de Producto, Romero y técnica. B59 requiere aceptación real del lote. El ejemplo RN08-S2.1 queda pendiente de ensayos en ambos servicios. Acreditar cada lote de API y trabajador, con ambas asignaciones en el acta.

Requisito de B59 · Otras tareas relacionadas B83, B75, B76, B77, B78, B28, B29, B81, B82, B94, B57

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D12-01 | ¿Qué puede decidir el motor de reglas en esta prueba? | A | Únicamente mínimos de publicación | Sólo RN08 como regla de publicación propuesta. Paquete y aceptación todavía pendientes. Cotejar actas con lotes A y B. | B77 configura y B29 valida. B59 acepta sólo ese lote. |
| D12-02 | ¿Qué ejemplos demostrarían que la tabla refleja la práctica de Romero? | B | Probar completos, incompletos y límites | Probar completos, incompletos y límites. Los casos contrarios detectan reglas demasiado permisivas y bloqueos indebidos. | B77 y B82 comparan casos. B28 repite PR21 y PR29. |
| D12-03 | ¿Qué hacer si dos agencias o dos réplicas evalúan distinto? | A | Comparar por agencia y versión | Comparar por agencia y versión. Una diferencia acordada entre agencias es válida. Una diferencia inexplicada dentro de la misma versión bloquea el cambio. | B76 separa políticas. B82 compara en sombra sin efectos. B59 contrasta réplicas. |
| D12-04 | ¿Qué operaciones deben seguir disponibles al fallar la evaluación? | B | Frenar lo dependiente y volver a la versión sana | Frenar lo dependiente y volver a la versión sana. Un error del motor no debe dejar una ficha expuesta contra la voluntad del responsable. | B78 prueba retorno. B81 revalida y B59 exige PR32. |

## D17 · R13 · Romero y titular del servicio

**Supuesto de trabajo**

Exigir candidata vigente, ocho críticos y 43 pruebas con evidencia. Tras B59 y B60b, exigir autorización expresa de Romero y titular del servicio, acotada por fecha, versión, soporte y participantes. B61 la comprueba antes de B63. Cotejar versión y ambos lotes con B59 y las dos firmas. Cotejar las dos firmas con folios distinguibles de formato S6.

**Validación pendiente**

No hay firmas ni permiso de inicio en esta edición. Faltan actas de D08, D10 y D12, alcance, fechas, suplentes, autoridad de detención y dos conformidades. Sólo ensayos internos autorizados. Exigir ambas conformidades para la misma versión y período. Renovar la aprobación al cambiar versión o lote. Exigir referencias normalizadas distintas.

Requisito de B61 · Otras tareas relacionadas B60b, B57, B59, B63

| ID | Pregunta | Opción | Recomendación original | Aplicación provisional | Efecto de origen |
| --- | --- | --- | --- | --- | --- |
| D17-01 | ¿Qué versión y qué evidencia tienen delante para decidir si se inicia? | A | Misma candidata con evidencia completa | Exigir versión coincidente y evidencia completa. La candidata y las pruebas reales están pendientes. | B57 reúne la regresión. B59 acepta y B61 verifica la coincidencia. |
| D17-02 | ¿Qué actividades autorizan exactamente las dos partes? | B | Ensayo acotado con Romero | Limitar la eventual autorización al ensayo. No hay autorización de clientes reales, de producción ni de inicio del piloto. | B61 verifica D08, D10 y D12. B63 sólo usa la muestra acordada. |
| D17-03 | ¿Quién puede detener la prueba y cómo se retoma el trabajo manual? | A | Detener, preservar y volver al circuito probado | Detener, preservar y volver al circuito probado. La detención no puede depender de localizar a una única persona mientras persiste el riesgo. | B60b y B57 demuestran AC3. B61 identifica quién detiene B63 y coordina retorno. |
| D17-04 | ¿Existe conformidad expresa de ambas partes para estas condiciones y fechas? | B | Ambas partes confirman el alcance vigente | Exigir ambas conformidades expresas para el alcance vigente. Ninguna consta aún. B61 y B63 permanecen bloqueados hasta su verificación. Renovar ambas conformidades ante cambio de lote o candidata. | B61 verifica las dos firmas después de B59 y B60b. Sólo entonces iniciar B63. |

## Decisiones que afectan esta revisión

D03 debe ratificar la baja restrictiva y su custodia. D08 requiere tres metas verificables para PR46. D10 debe confirmar el formato de folios y el criterio de respuesta correcta. D12 y D17 vinculan los lotes, versión, evidencia de salida y autoridad de quienes firman. Las once decisiones y las 54 propuestas siguen pendientes.
