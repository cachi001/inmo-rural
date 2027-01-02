# Operación y soporte para la agencia

**2 de enero de 2027.** Guía de ensayo con identidades, archivos y referencias ficticias. Si se divulga información equivocada, suspender la difusión afectada y avisar al encargado. Si se corta una confirmación, primero consultar el resultado de ese intento. Registrar únicamente lo necesario en la [planilla de incidentes](incidentes.csv).

**Identificá primero la pantalla.** Si la dirección corresponde al sitio de maquetas, la acción es simulada. Para investigar un incidente de la aplicación, registrá el entorno, la versión, la agencia de ensayo y una referencia ficticia. Si la consulta queda bloqueada por un cambio de disponibilidad, volvé a abrir la oferta antes de reintentar.

[Seguimiento P01–P30](produccion.md) · [Guía para la agencia](carga.md) · [Versiones verificadas](versiones.md)

## Qué falta verificar en el servidor

El antecedente del 30 de diciembre solo registra la portada, la pantalla de ingreso y la respuesta de salud. Queda pendiente la consulta autorizada a EasyPanel. Completar el [inventario de los siete servicios](servicios.csv) con referencias de versiones y evidencia sin credenciales. Distinguir la preparación que finaliza de los servicios que deben seguir funcionando.

| Comprobación pendiente | Resultado necesario |
|---|---|
| Versión | Identificar imagen activa y anterior de cada servicio, commit, esquema de base y responsable de la validación. |
| Funcionamiento | Con identidades de ensayo, demostrar ingreso, permisos, aislamiento entre agencias, carga, autorización, procesamiento y retiro de una imagen. |
| Continuidad | Verificar el destino externo de las copias y ensayar una recuperación en destino independiente con registro de conciliación. |
| Atención | Definir titular, suplente, medio de contacto y horario. Medir ambos acuses y el paso a planilla. |

La decisión [D08 del 30 de diciembre](../../knowledge-base/09_decisiones_y_supuestos.md#d08-pérdida-y-caída-aceptables) fija tres objetivos. Hasta 15 minutos de pérdida, paso a manual dentro de los 30 minutos desde la detección y recuperación integral en 4 horas en horario de atención. El [formulario histórico](../../Definitiva/anexos/limites-recuperacion-D08.csv) sigue pendiente de medición. En un simulacro registrar la hora del último dato recuperable, detección, paso a manual y reapertura verificada. La restauración técnica de 29 segundos del PR 69 cubre solo una parte de ese recorrido.

## Si una persona no puede trabajar

1. Identificar la agencia, la referencia interna, el paso, el horario y si afecta solo a esa cuenta. Anotar el identificador técnico del pedido cuando esté disponible. No copiar documentos, correos, credenciales, enlaces privados, coordenadas ni fotos en el registro.
2. Si el ingreso falla, no usar cuentas compartidas. Comprobar el vínculo con la agencia, la vigencia de la sesión y si el proveedor pide el segundo factor. Recuperar mediante el procedimiento del proveedor autorizado. No apagar el control como alternativa.
3. Si se interrumpe la carga, volver al borrador por referencia y revisar la recepción y el estado de la foto antes de repetir. Una foto recibida o procesada aún puede carecer de autorización. El encargado verifica la constancia de cada imagen y el permiso de difusión antes del envío. Una foto revocada no se reactiva. Si falta consentimiento, mantenerla fuera de la ficha.
4. Si cambia el precio, la propiedad deja de estar disponible o falla la consulta al compartir, descartar el texto anterior. Volver a consultar la oferta y usar una respuesta nueva. Si no hay confirmación, no difundir.
5. Si se pudo ver un dato ajeno, una foto retirada o una zona no autorizada, suspender la difusión afectada, conservar únicamente referencias del incidente y escalar de inmediato. Una baja en InmoRural debe comprobarse también en cada portal manual.

## Guardia y planilla

| Función | Responsabilidad | Titular, suplente, horario y canal |
|---|---|---|
| Encargado de agencia | Confirmar disponibilidad, permisos, bajas y trabajo manual | Sin confirmar por agencia |
| Operación | Medir impacto, preservar evidencia, recuperar y verificar el servicio | Sin confirmar |
| Responsable de salida | Frenar el cambio o decidir la reapertura tras la conciliación | Sin confirmar |
| Responsable de datos | Conducir el tratamiento de una posible exposición | Sin confirmar |

El receptor comprobado es local. No hay compromiso de atención ni envío verificado a personas. Acordar ventana, canal alternativo y tiempos antes del piloto. Ante un incidente crítico, registrar hora y pedir acuse inmediato al titular. Sin acuse, escalar al suplente y luego al responsable de salida por el canal acordado. Si persiste la interrupción, pasar al circuito manual antes de 30 minutos según la [guía de alertas](../../infra/alertas/README.md). No esperar para interrumpir una difusión incorrecta. Registrar los dos acuses reales por separado.

Usar una copia por inmobiliaria de [registro manual](../operacion/registro-manual.csv) y [control de canales](../operacion/planilla-de-control.csv) según [el procedimiento de canales](../operacion/canales.md). Un responsable por referencia. Anotar en orden reservas, cambios de precio, retiros, fotos y permisos revocados. Si hay dudas, suspender la difusión. Al volver, cotejar versiones y cargar primero las bajas con su autor. Verificar ficha, QR, enlaces antiguos y constancias en portales. Conciliar fila por fila antes de reabrir. Conservar hora de retorno y segunda revisión.

## P16. Respuesta a los avisos

| Señal | Primera comprobación y acción | Cómo confirmar el retorno |
|---|---|---|
| API o web caída | Probar salud y una lectura sintética. Congelar el cambio y evaluar retorno. | Salud, sesión, lectura y reserva de prueba correctas. |
| Trabajador detenido o tarea demorada | Comprobar latido y antigüedad, revisar conectividad con base y almacén. | Vuelve el latido, baja la antigüedad y hay una sola copia. |
| Copia atrasada | Identificar base, WAL o fotos. Confirmar espacio y disponibilidad del destino. No borrar la última copia. | Registro nuevo en destino, antigüedad bajo umbral y restauración de control registrada. |
| Telemetría ausente | Confirmar colector y recepción por una vía independiente. No concluir que el silencio es salud. | Vuelven series de los servicios y se normaliza el aviso. |
| Disco bajo o sin medición | Seguir el procedimiento de capacidad. | Verificar medida válida y acuse de normalización. |

### PocoEspacio

Propuesta solo para el laboratorio. Una única instancia ficticia y el volumen de ejemplo `/datos`. Se propone avisar tras cinco minutos por debajo de 10 % libre o sin una pareja válida de tamaño y disponibilidad. Validar el umbral, el volumen real y la fuente de métricas antes de adoptarla. Las reglas de ejemplo del laboratorio no se cargan en la aplicación. Comprobar crecimiento, detener cargas de ensayo si corresponde y gestionar capacidad. No borrar originales, registros, copias ni segmentos WAL por esta alerta. Comprobar de nuevo la disponibilidad, la cola y los respaldos antes de reanudar.

## P18. Tareas en revisión

El inventario de objetos sin registro se limita a una agencia y se conserva privado. Operación compara referencia, revisión, tarea, copia y permisos con el encargado. Distinguir una subida en curso de un resto abandonado. Registrar el motivo y evitar borrado automático. No reintentar una tarea mientras persista la revocación. Ante una caída transitoria del almacén, confirmar recuperación y estado de la tarea. Después del máximo de intentos, solo una persona autorizada decide el reintento individual. Verificar una única copia, estado de permiso y denegación de la URL anterior. Consultar los [procedimientos de alertas](../../infra/alertas/README.md).

## P11, P12 y P17. Actualización y vuelta

El [relevo local de la candidata](https://github.com/cachi001/inmo-rural/blob/4121e4c1e92efaccc815347e7309e1be7e5fd580/infra/README.md) conserva la entrada si coinciden la imagen y la configuración. Si la activación y la vuelta fallan, dejar atendiendo las candidatas mientras se revisan los servicios habituales. Consultar el [procedimiento de normalización](../../infra/README.md#cambiar-de-versión-y-volver-atrás). Prever ventana de mantenimiento si cambia la entrada.

**Compose local.** Los comandos de [infra](../../infra/README.md), [entrega](../../infra/entregar.sh), [respaldos](../../infra/respaldos/README.md) y [recuperación](../../infra/recuperacion/README.md) operan sobre proyectos de Compose. El ensayo de copia crea y destruye sus propios recursos temporales. No utilizar volúmenes existentes ni el servidor como destino de prueba.

**EasyPanel, pasos pendientes para personal autorizado.** La [guía específica](../../infra/easypanel.md) describe el armado de los servicios. No ejecutar el guion de Compose en la consola del panel. Separar la actualización de la autorización para atender tráfico.

1. Operación registra identificadores de las siete imágenes activas y anteriores, versión de esquema, recursos y último respaldo externo ensayado. Identificar también los procesos de preparación que terminan. Sin posibilidad de recuperar, no iniciar.
2. Preparar nuevas imágenes sin sustituir la versión activa. En réplica aislada, probar lectura y escritura cruzadas entre versión actual y previa con la migración nueva. Confirmar que ambas entienden ofertas, revisiones, solicitudes de difusión y fotos. Sin compatibilidad, exigir una estrategia revisada y una ventana con escrituras cerradas.
3. Separar preparación de usuarios y almacén, migración única y arranque. Ante fallo de preparación o migración detener el cambio, identificar el esquema que quedó y comprobar compatibilidad antes de seguir. No repetir a ciegas una migración ni degradar la base sobre datos nuevos.
4. Antes de cambiar el tráfico verificar salud, certificado, cabeceras, sesión real de ensayo, lectura y guardado de borrador en A, ausencia de acceso desde B, foto, cola y copia reciente. Exigir controles y revisión externa sobre el mismo commit. Si falla, mantener la versión anterior solo si sigue siendo compatible.
5. Tras activar, repetir por cada agencia y comprobar lectura de lo recién escrito. Si falla y hay compatibilidad, volver al conjunto de imágenes anterior, comprobar de nuevo y registrar. Si no la hay, cerrar escrituras y público, pasar a planilla y corregir hacia delante o recuperar en destino independiente con aprobación.
6. Para una pérdida total, recuperar base, fotos y cola en destino vacío, sin trabajador ni acceso público. Conciliar la fecha recuperada con retiros posteriores, permisos de ubicación y foto, roles y tareas. Cada encargado coteja su lista. Validar que las bajas no vuelven con el QR, enlace o catálogo, y que una agencia no cambia la otra. Sin actas completas conservar el cierre. No confundir la copia de un objeto con permiso de servirlo.

## Validación por otra persona

Validación pendiente. Dar a quien no participó en la redacción tres casos ficticios, sin indicar la sección. Pedir que localice qué hacer con una foto retirada que reaparece, una actualización incompatible y una alarma sin acuse. Registrar hora de inicio, dónde buscó, a quién escalaría, si encontró la planilla y errores. Aprobar únicamente cuando se identifiquen la vía alternativa y los límites de reapertura. Anotar las dificultades antes de actualizar la guía.


[Índice de documentación](../README.md)
