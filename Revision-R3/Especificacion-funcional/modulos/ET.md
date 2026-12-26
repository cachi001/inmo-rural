# ET | Coordinación de decisiones y tolerancia a fallas

[Índice](../LEEME.md) · [Políticas](../../ZEN/Politicas.md) · [Versiones y persistencia](../datos/Modelo.md) · [Lista completa de trabajos](../../Backlog-MVP/Backlog-MVP-Coevo.md)

ET es trabajo transversal a los nueve módulos. El equipo de plataforma empaqueta el SDK, verifica el lote y administra el despliegue. Producto y Romero son responsables de las políticas comerciales. Quien edita una regla no obtiene facultad para aprobar una publicación o confirmar un aviso. En el MVP no se habilita edición desde el panel.

## R3 · Condiciones de operación

Separar capacidad de lectura, escritura y tareas. Propagar correlación desde la entrada hasta el trabajador. Promover imágenes y lotes conjuntamente mediante CI/CD.

**Resultado verificable.** Controlar recuperación de datos, imágenes y decisiones. Medir disponibilidad por ruta, p95, p99, saturación del pool y edad del pendiente más antiguo.

**Ante una falla.** Si no se puede demostrar un único escritor, detener mutaciones. Aplicar el procedimiento de conciliación antes de reanudar.

Los siguientes trabajos afectan al módulo. Se presupuestan una vez, en la épica titular del [backlog](../../Backlog-MVP/Backlog-MVP-Coevo.md).

| ID | Sprint | Prioridad | Tramo | Titular | Mejora |
| --- | --- | --- | --- | --- | --- |
| B83 | S04 | P0 | MVP | ET | Automatizar entregas y reversión |
| B84 | S04 | P0 | MVP | ET | Limitar conexiones y separar capacidad |
| B85 | S04 | P0 | MVP | ET | Instrumentar rutas y estado de las réplicas |
| B86 | S09 | P0 | MVP | E07 | Preparar almacenamiento privado de objetos |
| B87 | S09 | P0 | MVP | ET | Reclamar trabajos pendientes en forma atómica |
| B88 | S09 | P1 | MVP | E07 | Preparar derivados en segundo plano |
| B89 | S13 | P0 | MVP | E04 | Demostrar acceso puntual y vigencia del QR |
| B90 | S13 | P0 | MVP | E04 | Validar índices, paginado y costo espacial |
| B91 | S13 | P0 | MVP | ET | Controlar presión por agencia y ruta |
| B92 | S20 | P0 | MVP | ET | Crear paneles y alertas operativas |
| B93 | S20 | P0 | MVP | ET | Ensayar saturación y recuperación de colas |
| B94 | S20 | P0 | MVP | ET | Verificar una recuperación integral del piloto |
| B95 | S24 | P1 | Producción | ET | Comparar SQL directo y Redis con tráfico representativo |
| B96 | S24 | P1 | Producción | ET | Centralizar registros de operación |
| B97 | S25 | P0 | Producción | ET | Validar el presupuesto al perder una réplica |
| B98 | S30 | P2 | Opciones | ET | Evaluar y habilitar PgBouncer si hay presión |
| B99 | S30 | P2 | Opciones | E07 | Distribuir recursos públicos inmutables por CDN |
| B100 | S31 | P2 | Opciones | ET | Coordinar límites de carga con Redis |
| B101 | S31 | P2 | Opciones | ET | Activar una caché sólo en el caso aprobado |

**Pruebas R3 del módulo.** Los resultados indicados son condiciones de aceptación pendientes.

| Prueba | Escenario | Resultado esperado | Trabajo |
| --- | --- | --- | --- |
| PR33 | Entrega defectuosa | El tráfico se mantiene en la versión sana y se documenta reversión | B83 |
| PR44 | Guardia y métricas | Se correlaciona el incidente, se activa la alerta y se acredita la recuperación sin exponer datos del usuario | B92 |
| PR46 | Restauración conjunta | Conciliar trabajos y versiones por agencia. No reactivar imágenes revocadas ni avisos ya confirmados | B94 |
| PR48 | Pérdida de nodo | No hay dos escritores. Medir conmutación, reserva del pool y conciliación. Conservar sólo operaciones confirmadas | B97, B68, B70 |

[Controles compartidos](../Infraestructura.md) · [Casos completos](../Pruebas-de-integracion.csv) · [API](../api/Contratos.md)

## ZEN · Secuencia de control

1. Validar sesión, agencia, vínculo, permiso y pertenencia del recurso. Resolver un reintento confirmado antes de volver a evaluar, previa verificación de la autorización actual.
2. Obtener los hechos comerciales desde la API o el trabajador. Validar tipos, campos permitidos y vigencia del paquete por agencia. Determinar si la acción requiere ZEN.
3. Evaluar sólo entradas válidas. Rechazar salidas fuera del catálogo y resultados contradictorios con los límites duros. En sombra, informar la diferencia y no ejecutar el efecto candidato.
4. Al confirmar comprobar versiones, validez del contacto, permisos y vigencia del recurso según corresponda. Usar transacción para los cambios de dominio y su evidencia. Si la escritura queda incierta, consultar ET_01 y conciliar antes de repetir.
5. Al restaurar el servicio, recuperar el manifiesto y comprobar que las versiones de las imágenes y los modelos sean compatibles. Reprocesar sólo pendientes cuya elegibilidad pueda demostrarse.

## Prueba integrada PR32

Intentar activar un lote con una salida desconocida. Mantener la versión sana y demostrar integridad del inventario y los avisos antes de autorizar la candidata.

## Pruebas de aceptación y esfuerzo propio

| ID | Sprint | Prio. | Escenario | Criterio 1 | Criterio 2 | Previas | Horas | USD equipo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B09 | S02 | P0 | Aceptar la contención inicial | La matriz contiene versión, entrada, resultado y evidencia por hallazgo. Se repiten los ocho escenarios sobre datos de prueba. | Un fallo abierto bloquea el avance a la versión siguiente. La contención sólo vale si la ruta afectada queda inaccesible. | B01, B02, B03, B04, B05, B06, B07, B08 | 18 | 530 |
| B10 | S03 | P0 | Arrancar los servicios en Docker | En un entorno limpio arrancan NGINX, web, API y PostgreSQL con PostGIS. La guía explica cómo preparar datos sintéticos. | Al reiniciar la API los datos persisten. Las pruebas distinguen servicio iniciado de servicio listo y no exponen la base al navegador. | B09, D02 | 27 | 850 |
| B11 | S03 | P0 | Separar la API del frontend | Una lectura de prueba recorre NGINX, Next.js y la API por rutas diferenciadas. Se comprueban respuesta válida y error conocido. | La web no requiere acceso directo a la base. Si la API no responde, muestra indisponibilidad sin datos simulados. | B10 | 26 | 800 |
| B12 | S03 | P0 | Ensayar el esquema de datos | Sobre una base limpia se verifican la extensión espacial, referencias por agencia, versiones y relación inmueble-oferta. | Una segunda ejecución no duplica registros. Ante una migración interrumpida se recupera el estado comprobado y se concilian recuentos. | B10, D02 | 24 | 735 |
| B83 | S04 | P0 | Automatizar entregas y reversión | En CI/CD validar contrato, migración compatible, pruebas y versión de imagen de web, API y trabajador. Tras B75, comprobar también el lote JDM. | Una versión deliberadamente defectuosa no recibe tráfico. Volver a la versión sana y comprobar una lectura y una escritura de ensayo. | B10, B11, B12, D02 | 28 | 870 |
| B84 | S04 | P0 | Limitar conexiones y separar capacidad | Documentar conexiones máximas al pico de réplicas, incluidas las de transición, reserva de administración y cupos de lectura, escrituras y trabajos. | Agotar el cupo de lectura. La cola tiene límite y plazo. Rechazar exceso sin agotar la reserva de escritura. Medir la espera de conexión. | B11, B12, D02 | 27 | 825 |
| B85 | S04 | P0 | Instrumentar rutas y estado de las réplicas | OpenTelemetry correlaciona petición, SQL y trabajo por identificador opaco sin registrar teléfono, token, mensaje o coordenada privada. Separar vida y disponibilidad. | Desconectar el exportador. Las operaciones independientes continúan, los búferes tienen límite y una réplica incapaz de usar SQL sale del tráfico que lo requiera. | B11, B83, D02 | 27 | 825 |
| B75 | S08 | P0 | Empaquetar ZEN en la API y el trabajador | En la imagen Linux objetivo, API y trabajador cargan el mismo paquete y superan casos conocidos sin red. Se fijan SDK, arquitectura y versiones. | Un archivo alterado, nodo no admitido o dependencia nativa ausente frena la nueva versión. Sigue disponible la última versión sana. | B10, B11, B17, B83, D02 | 23 | 710 |
| B76 | S08 | P0 | Aislar y versionar las decisiones | Dos agencias con el mismo identificador de oferta usan sus políticas asignadas. Falta de asignación, tipo inválido o salida inesperada bloquean la decisión. | Persistir sólo versión, huella y códigos en el comando o aviso. Un reintento confirmado devuelve el mismo resultado sin ejecutar la regla otra vez. | B75, B12 | 23 | 690 |
| B78 | S08 | P0 | Ensayar fallas y reversión del paquete | En el adaptador, forzar error, demora y paquete inválido. Las acciones obligatorias se detienen. La ruta de ocultación queda independiente. | Restaurar el paquete aprobado anterior, comprobar huellas y repetir casos. Registrar divergencias en modo sombra sin efectos ni entradas privadas. | B77 | 16 | 480 |
| B87 | S09 | P0 | Reclamar trabajos pendientes en forma atómica | Usar trabajo como bandeja transaccional. Probar reversión de negocio y tarea juntos. Reclamar con vencimiento y un número de intento creciente. | Al vencer la concesión otro trabajador reclama. El anterior no puede confirmar después. Probar reintento acotado y paso a revisión ante efecto incierto. | B12, B84, B85 | 30 | 915 |
| B91 | S13 | P0 | Controlar presión por agencia y ruta | Limitar solicitudes y tareas caras por agencia y operación en la API. Usar NGINX para control grueso. Una cuota superada produce 429 y referencia de reintento. | Saturar mapas y cargas en A. Probar consultas y baja en B y retiro en A con capacidad separada. Una dependencia obligatoria caída da 503. | B17, B84, B89, B90 | 27 | 825 |
| B81 | S16 | P0 | Revalidar trabajos y cambios de versión | Congelar una tarea, cambiar la versión o reservar la oferta y reanudar. La API o el trabajador relee, reevalúa o anula antes del efecto. | Con ZEN indisponible los trabajos afectados esperan con límite y alerta. Descartar, ocultar, dar de baja y reservar siguen disponibles. | B78, B80 | 18 | 550 |
| B82 | S16 | P0 | Comparar resultados en modo sombra | Ejecutar una muestra sintética por agencia, modelo y versión en el adaptador. Registrar discrepancias, duración y errores sin crear efectos reales. | Clasificar y resolver cada discrepancia bloqueante y entregar evidencia para D12. Las pruebas integradas se repiten en B55 y B57. | B81 | 15 | 460 |
| B48 | S17 | P0 | Reintentar sin duplicaciones | Al interrumpir y reanudar el procesamiento de una marca sólo queda un efecto por clave. Se registra cada intento. | Agotados los reintentos, la tarea queda visible para conciliación y no se informa éxito. No se envían mensajes automáticos. | B46, B87 | 16 | 480 |
| B54 | S19 | P0 | Restaurar base y archivos | Se restauran base, versiones de objetos y permisos. Se cotejan conteos, importes, referencias y archivos privados por agencia. | Se anotan punto recuperado, duración y faltantes. Una diferencia sin explicar o una meta incumplida impide usar datos reales. | B12, B27, B31, B48, B86, B87, D08 | 29 | 895 |
| B55 | S19 | P0 | Simular fallos parciales | En pruebas se interrumpe mapa, autenticación, API y respuesta de escritura. La lista sólo sigue si dispone de datos comprobables. | Los registros correlacionan la petición sin datos privados. Se avisa al responsable y se concilia antes de reintentar un resultado incierto. Una falla de ZEN sólo detiene las decisiones que lo necesitan. | B11, B15, B35, B38, B48, B82, B84, B85, B91, D08 | 29 | 870 |
| B92 | S20 | P0 | Crear paneles y alertas operativas | Con Prometheus y Grafana visualizar p95, p99, errores, espera del pool, profundidad y edad de cola, intentos, retraso de réplica si existe y versión de ZEN. | Provocar demora y fallo de exportación. Adjuntar alerta con responsable, procedimiento, tiempos y evidencia de normalización. Excluir datos personales y etiquetas ilimitadas. | B48, B55, B85, B87 | 24 | 730 |
| B93 | S20 | P0 | Ensayar saturación y recuperación de colas | Pausar un consumidor durante una importación, forzar vencimiento y repetir con dos agencias. Conservar un efecto por clave y el rechazo de confirmaciones tardías. | Con respuesta externa incierta derivar a conciliación. Verificar que no se contacta tras una baja y que el lote pesado no consume toda la capacidad. | B48, B53, B55, B87, B88, B91 | 30 | 915 |
| B94 | S20 | P0 | Verificar una recuperación integral del piloto | Sobre la restauración de ensayo de B54, recuperar manifiesto JDM, conciliar trabajos y comprobar permisos, imágenes, referencias y versiones por agencia. | Verificar ausencia de datos obsoletos sin caché, medir puntos y tiempos de recuperación y registrar faltantes. Cualquier diferencia sin explicar bloquea B57. | B54, B78, B82, B92, B93, D08 | 28 | 850 |
| B57 | S21 | P0 | Repetir los controles del MVP | Se ejecutan los ocho críticos y A01 a A14 con dos agencias, dos teléfonos, reservas simultáneas y baja de permisos. Cada caso tiene evidencia. | Se comprueban enlaces antiguos, cachés, QR, descargas, avisos y lista por canal. Se registran y bloquean fallos de importe, vigencia, privacidad o aislamiento. Repetir las pruebas R2 con ambas agencias y la versión candidata. | B17, B39, B47, B50, B52, B53, B54, B55, B82, B92, B93, B94 | 29 | 870 |
| B59 | S22 | P0 | Aceptar la versión candidata | Cada defecto bloqueante tiene prueba de corrección o aislamiento validado. Se cotejan versiones y se ejecuta la batería completa tras el último cambio. | Si quedan fallos críticos, la versión no se habilita aunque finalice el sprint. Se identifica quién puede detenerla y cómo revertirla. Comprobar D12 y que cada réplica use el mismo lote. Ensayar la vuelta atrás. | B56, B57, B82, B94, D08, D12 | 31 | 940 |
| B61 | S22 | P1 | Autorizar el ensayo con Romero | Romero revisa doce casos anónimos, cuatro por tipo, criterios de exactitud, orden alternado y método de cronometraje. Se ensaya sin mensajes reales. | Se documenta decisión de iniciar o aplazar, permisos de datos y soporte. Sin aprobación se sigue en entorno sintético. | B39, B56, B59, B60, D08, D17 | 19 | 555 |
| B66 | S24 | P1 | Dimensionar la demanda | Se documenta demanda prevista, presupuesto, guardia, jurisdicción de datos y límites de interrupción. Se registra la validación adicional con otras dos agencias o la decisión de aplazar. | Un ensayo repetible de búsquedas y escrituras registra latencias, errores y saturación. Se exige aprobación antes de contratar. | B64, B92, D11 | 24 | 715 |
| B95 | S24 | P1 | Comparar SQL directo y Redis con tráfico representativo | Repetir la misma mezcla de búsquedas, ediciones y retiros en frío, caliente y sin Redis, con concurrencia prevista. Registrar p95, p99, CPU por solicitud, errores y costo. | Verificar paridad, generación desactualizada y presión sobre SQL al perder la caché. Si no mejora, presentar evidencia para continuar con SQL directo. | B66, B90, B91, B92, D11 | 39 | 1190 |
| B96 | S24 | P1 | Centralizar registros de operación | Configurar Loki u otro destino equivalente bajo una política de acceso y retención aprobada. Vincular logs con trazas por ID técnico. | Probar rotación, límite de tamaño y caída del destino. Evitar credenciales, teléfonos y textos comerciales en registros. Documentar consumo. | B66, B85, B92, D11 | 24 | 735 |
| B67 | S25 | P0 | Distribuir los servicios | La entrada y las réplicas de web y API conservan capacidad tras perder un host. Las pruebas de salud apartan las instancias no aptas. | Se mide la vuelta a servicio normal con carga acordada. La referencia propuesta es menos de 60 segundos sin rutas a datos de prueba. | B66, B95, B96, D11 | 50 | 1580 |
| B97 | S25 | P0 | Validar el presupuesto al perder una réplica | Recalcular máximos de conexiones y cupos considerando réplicas simultáneas de una entrega y pérdida de un host. Probar apagado gradual y drenaje de tareas. | Registrar saturación, demoras y recuperación. Si se agota la reserva necesaria, detener la promoción y ajustar antes de las pruebas de datos. | B67, B95, B96, D11 | 26 | 780 |
| B68 | S26 | P0 | Conmutar PostgreSQL y PostGIS | Se aísla el primario anterior y se comprueba un único escritor, extensión espacial y recuento de operaciones confirmadas. | En la pérdida de un nodo se ensaya conmutación en hasta cinco minutos con cero confirmadas perdidas. Sin garantías se suspenden escrituras. | B67, B54, B97, D11 | 44 | 1375 |
| B69 | S26 | P0 | Recuperar datos y objetos | Se ensaya recuperar la base hasta un punto con pérdida máxima propuesta de 15 minutos y reponer el servicio en hasta cuatro horas. | Se cotejan fotos y permisos bajo la meta propia acordada para objetos. Una inconsistencia impide reabrir las descargas. | B67, B54, B97, D11 | 30 | 920 |
| B70 | S27 | P0 | Probar fallos bajo carga | Con carga aceptada se retira un componente por vez y se comprueban conmutación, alertas, tiempos y conciliación de comandos inciertos. | Se registran interrupciones y escrituras detenidas. Cualquier duplicación, acceso cruzado o pérdida de confirmadas bloquea el cambio. | B68, B69, B55, B95, B97 | 39 | 1215 |
| B71 | S27 | P0 | Ensayar migración y vuelta | Se ensaya con copia controlada, se detienen escrituras conflictivas, se comparan referencias y se revierte la ruta de entrada. | Se reconcilian cambios recibidos durante la transición y se documentan punto de corte y autoridad de reversión. | B68, B69, B56 | 35 | 1080 |
| B72 | S28 | P0 | Aceptar la salida restringida | Se reejecutan los controles de B57 con el entorno distribuido. Hay evidencia de tiempos, presupuesto, guardia y plan de vuelta. | La decisión humana queda fechada. Un umbral incumplido o una revisión pendiente mantiene el tráfico anterior. | B70, B71, D11 | 39 | 1190 |
| B73 | S28 | P0 | Habilitar por grupos | Se habilita sólo el grupo aprobado y se reconcilian operaciones, latencia, descargas y consultas con la fuente de referencia. | Ante un criterio de parada se interrumpe el despliegue y se ejecuta la vuelta ensayada antes de sumar agencias. | B72, D11, D18 | 35 | 1105 |
| B74 | S29 | P0 | Observar y decidir la expansión | Se revisan diez días hábiles de incidentes, tiempos de recuperación, costos y pendientes sin extrapolar a una caída regional. | Se firma ampliar, mantener limitado o revertir. Una falla crítica reabre su control y pospone la expansión. | B73, D11, D18 | 26 | 735 |
| B98 | S30 | P2 | Evaluar y habilitar PgBouncer si hay presión | Comparar los dos modos aceptables para el cliente. En agrupación transaccional comprobar contexto local, sentencias y cambio de agencia con conexiones reutilizadas. | Retirar el intermediario y medir recuperación. Rechazar si hay acceso cruzado, esperas peores o pérdida de trazabilidad. | B74, B95, B97, D13 | 36 | 1100 |
| B100 | S31 | P2 | Coordinar límites de carga con Redis | Probar contador atómico por agencia, función y ventana con vencimiento y límites. Separar de claves expulsables. No usar para pagos, permisos ni estado del inventario. | Al desconectar Redis, aplicar límite local conservador cuando sea aproximado o suspender sólo la tarea estricta con 503. Comprobar continuidad de retiros. | B74, B91, B95, D15 | 33 | 1005 |
| B101 | S31 | P2 | Activar una caché sólo en el caso aprobado | Elegir un agregado histórico o una página de IDs. Aplicar clave por agencia y filtros, generación transaccional, TTL, presupuesto de memoria y capacidad de apagar por función. | Probar cambio entre lectura y uso, pérdida de Redis, restauración y base caída. Mantener validación en SQL y desactivar si hay regresiones. El mapa queda directo por defecto. | B74, B95, D16 | 44 | 1350 |

## Decisiones de negocio y operación

| ID | Responsable | Definición pendiente | Si falta |
| --- | --- | --- | --- |
| D01 | Producto y Romero | Vigencia de cada referencia, formato monetario, reservas, permisos de cierre y cambio de operación. | Ocultar referencias dudosas. Detener la regla sin acuerdo. |
| D02 | Responsable técnico | Entorno aislado, copia sintética, muestra geográfica, restauración y autorización técnica de cambios sensibles. | Trabajar sólo con pruebas locales permitidas. |
| D03 | Romero y Coevo | Roles y permisos aprobados, marca, canal, agencia de ensayo, configuración de Clerk y autorización de implementación de acceso. | No abrir el panel sin atribuciones verificadas. |
| D04 | Romero y producto | Campos mínimos por tipo, superficie comparable, moneda, límites, derechos de fotos, precisión pública y quién aprueba. | Mantener el borrador privado. |
| D05 | Responsable comercial | Qué se ve al reservar, cuándo liberar, cierres directos admitidos, impresión y texto de respuesta por estado. | Suspender las acciones dudosas. No exponer montos. |
| D06 | Romero y Coevo | Muestra anonimizada, permisos, conservación, duplicados, reingresos y rebajas que justifican revisión. | No cargar contactos reales ni activar avisos. |
| D07 | Operación de Coevo | Canales utilizados, acceso autorizado, responsable, comprobante y plazo de revisión por portal. | Dejar la tarea pendiente por canal. |
| D08 | Responsable del servicio | Acordar recuperación de base y objetos, política de copias, retención, soporte y criterio de reversión para el ensayo. La autorización final se registra en D17. | No restaurar datos fuera del entorno autorizado ni dar por cumplidas las metas. |
| D09 | Agencia y editor | Derechos y autorización para ensayar una plantilla vertical. | Quitar las tres tareas P2 sin mover la fecha base. |
| D10 | Producto y Romero | Doce casos, disponibilidad del equipo, comparación, costo de asistencia y condiciones de pago. | Extender el piloto si faltan observaciones. |
| D11 | Titular del servicio | Autorizar el estudio y definir demanda, validación con otras agencias, presupuesto, proveedor y guardia por etapa. Registrar el permiso de tráfico por separado en D18. | Sin alcance aprobado, no contratar ni iniciar la fase distribuida. |
| D12 | Producto, Romero y técnica | Designar responsables y aprobar el lote de políticas, la evidencia exigida por agencia, el paso a modo activo y la reversión. | Evaluación de ensayo sin efectos. No activar el lote ni iniciar el piloto sin conformidad documentada. |
| D13 | Plataforma y datos | B95 y B70 demuestran presión persistente del pool. Aprobar costo, compatibilidad y prueba por agencia. | Mantener límites del cliente y acceso directo al líder. |
| D14 | Plataforma y producto | Acreditar presión de transferencia, costos y lista de recursos públicos inmutables. | Conservar el origen. No distribuir fichas ni archivos revocables por caché pública. |
| D15 | Plataforma y producto | Acreditar necesidad de coordinación entre réplicas, funciones elegibles, presupuesto y política de caída. | Mantener cupos locales conservadores o pausar la tarea costosa. |
| D16 | Plataforma, datos y producto | Exigir evidencia comparativa del caso elegido y costo neto favorable. Propuesta de al menos 20 % de mejora en p95 o CPU por consulta sin regresión material del otro indicador. | Conservar SQL directo. El ensayo sintético actual de mapa no habilita esta opción. |
| D17 | Romero y titular del servicio | Después de B59, adjuntar aceptación de versión, evidencias de D08 y D12 y permiso escrito para el piloto acotado. | No iniciar la prueba real. Mantener sólo ensayos controlados. |
| D18 | Titular del servicio y operaciones | Después de B72, registrar conformidad con recuperación, costos, guardia, grupo inicial y plan de retorno. | No trasladar tráfico ni ampliar el grupo. |

[Índice funcional](../LEEME.md)
