# Reparto de las 50 reglas · R2

[Índice](../LEEME.md) · [CSV filtrable](Matriz-reglas.csv) · [Regla inicial y antecedente](../Especificacion-funcional/Reglas.csv) · [Contratos y fallas](Politicas.md)

Cada regla tiene un titular para contarla una vez. Los módulos que aportan hechos o consumen resultados se detallan en el CSV. Una regla compartida conserva controles en el backend. Las restantes 47 se mantienen fuera del motor, incluidas las actividades humanas y las funciones diferidas. El ejemplo de control es una prueba propuesta.

## E01 · Agencias, usuarios y permisos

Sin llamadas al motor. Clerk acredita identidad. La API resuelve agencia, membresía y permisos en cada acción. El cliente no elige el paquete.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN04 | MVP | Sin evaluación | Resolver agencia por identidad estable y restringir duplicados y membresías en PostgreSQL. | Rechazar una segunda dirección de agencia idéntica. |
| RN05 | MVP | Sin evaluación | Comprobar agencia, vínculo activo, perfil y permiso por recurso en cada operación. | Un soporte asignado a A no consulta B. |
| RN06 | MVP | Sin evaluación | Verificar sesión de Clerk y aceptación de invitación. Mantener la muestra aislada. | Una invitación pendiente no abre el panel. |

**Prueba integrada.** Suspender una membresía entre previa y aprobación. Se deniega la aprobación antes de llamar a ZEN.

## E02 · Inventario y publicación

RN08 determina requisitos adicionales por tipo de inmueble. Guardar borradores incompletos, validar datos universales, permisos y difusión. Sólo la API publica una revisión concreta.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN07 | MVP | Sin evaluación | Conservar la sugerencia separada del tipo y operación confirmados. | Un texto ambiguo deja ambos datos sin confirmar. |
| RN08 | MVP | Elegir faltantes adicionales de foto o medida según el tipo y la política D04. | Permitir borrador. Comprobar mínimos universales, precio, vigencia, autorización, versión, zona y acceso al material. Sólo R aprueba. | Una ficha conforme sin permiso sigue privada. |
| RN09 | MVP | Sin evaluación | Validar catálogo de tipos y operaciones de origen y longitudes al aprobar. | Un título de 81 caracteres impide aprobar. |
| RN13 | MVP | Sin evaluación | Imponer unicidad de referencia por agencia y versionar escrituras y referencias históricas. | Dos altas con la misma clave en una agencia generan un conflicto. |
| RN15 | MVP | Sin evaluación | Vincular aprobación a revisión, actor y fecha. Preservar la ocultación al editar. | Aprobar una ficha oculta no la vuelve visible. |
| RN19 | MVP | Sin evaluación | Comprobar consulta explícita y omitir financiación desconocida. La opción textual depende de los mínimos de RN08. | Sin importe ni consulta explícita la oferta no se publica. |

**Prueba integrada.** Si la tabla pide una foto, mostrarla en faltantes. Si cambia la política desde la previa, reevaluar antes de aprobar.

## E03 · Ubicación y lotes

Sin evaluación directa. Entrega a E02 evidencia de medidas confirmadas. PostGIS valida geometría. La API conserva áreas declaradas, acceso, derechos y precisión de la representación pública.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN10 | MVP | Sin evaluación | Separar punto privado y representación pública en PostGIS y la API. | La zona aproximada no revela la coordenada. |
| RN11 | MVP | Sin evaluación | Validar geometría y fuente y admitir carga manual con control de visibilidad. | La búsqueda falla y se puede registrar una posición privada. |
| RN12 | MVP | Sin evaluación | Exigir confirmación del acceso y permiso exacto antes de habilitar indicaciones. | Un centroide sin confirmar no abre navegación. |
| RN37 | Sólo lote individual | Sin evaluación | Mantener identidad y estado por lote. La agregación por loteo queda diferida. | No inferir existencias a partir de una imagen. |
| RN38 | MVP | Sin evaluación | Aislar el destino de llegada de geometría, edición de fotos y generación de piezas. | Redibujar el polígono no altera el acceso. |
| RN39 | MVP | Sin evaluación | Exigir revisión humana de fracción, superficie y derechos antes de publicar. | Una parcela sugerida no reemplaza el área declarada. |

**Prueba integrada.** Un campo con contorno y sin medida confirmada informa medidaApta=false. Nunca enviar el contorno a ZEN.

## E04 · Catálogo y respuesta comercial

Sin evaluación directa. Comparte los cálculos de elegibilidad de E06. Resolver catálogo, enlaces y mensajes contra datos públicos vigentes. Aplicar los límites en SQL y releer antes de abrir el canal.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN01 | MVP | Sin evaluación | Preparar desde la versión vigente. El asesor revisa y decide salir al canal. | Cambiar el precio después de preparar y exigir nueva lectura. |
| RN17 | MVP | Sin evaluación | Aplicar operadores inclusivos o estrictos y normalizar únicamente superficies homólogas. | 100 ha no supera 100 ha, pero sí cumple desde 100 ha. |
| RN18 | Diferida | Sin evaluación | Mantener desactivada la sugerencia de similares. Si se retoma, reutilizar la elegibilidad. | Una retirada nunca aparece como similar. |
| RN20 | MVP | Sin evaluación | Vincular la consulta a la referencia vigente sin cambiar inventario. | Recibir una consulta no reserva la oferta. |
| RN21 | MVP | Sin evaluación | Resolver enlace estable y filtrar QR e impresión con la versión pública autorizada. | Después de retirar, el QR deja de mostrar detalles. |
| RN22 | MVP | Sin evaluación | Construir el mensaje desde datos públicos autorizados y pedir revisión. | La respuesta por ha conserva moneda y base. |
| RN23 | MVP | Sin evaluación | Reutilizar elegibilidad en todos los canales y releer antes de compartir. | Una baja posterior a la preparación frena la salida. |
| RN24 | MVP | Sin evaluación | Validar destino, separar abrir, marcar y recibir. El asesor confirma las acciones. | Abrir WhatsApp no genera una marca de aviso. |

**Prueba integrada.** Con ZEN degradado el catálogo sigue disponible si se puede comprobar la oferta. Una retirada prevalece sobre una coincidencia anterior.

## E05 · Disponibilidad y operaciones

Sin evaluación directa. Aporta a E06 hechos sobre disponibilidad y reingreso. Reservar, liberar, vender y alquilar son transacciones. El servidor asigna versión, ordena bloqueos y conserva el cierre privado.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN16 | MVP | Sin evaluación | Aplicar un único filtro de oferta vigente, publicada y disponible. E02 y E04 lo consumen. | Una reserva concurrente impide volver a ofrecer. |
| RN25 | MVP | Sin evaluación | Ejecutar transiciones de reserva, liberación y cierre con bloqueo y control de versión. | Dos cierres simultáneos producen un solo cierre. |
| RN26 | MVP | Sin evaluación | Restringir importe privado, operación y fecha. Para reofertar crear una oferta distinta. | Rechazar venta con importe de USD 1.000 millones. |
| RN27 | MVP | Sin evaluación | Interpretar y validar decimales en origen y pedir revisión ante ambigüedad. | Mostrar el importe normalizado antes de guardar. |

**Prueba integrada.** Una reserva invalida la opción pendiente aunque ZEN devuelva COINCIDE. La reserva no espera al motor.

## E06 · Interesados y seguimiento

RN31 clasifica la coincidencia y RN33 distingue una novedad que merece revisión. Verificar consentimiento, pedido, disponibilidad, monto y versión. Persistir una opción única y exigir una acción humana para marcar.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN02 | MVP | Sin evaluación | Registrar origen, fecha y actividad por separado de entrega o respuesta. | Una consulta telefónica no cuenta como mensaje entregado. |
| RN28 | MVP | Sin evaluación | Validar nombre, teléfono, rangos y referencias al responsable. | Impedir un mínimo superior al máximo. |
| RN29 | MVP | Sin evaluación | Guardar tipo, zona, operación y versión por pedido independiente. | Editar un pedido no altera otro del mismo contacto. |
| RN30 | MVP | Sin evaluación | Convertir ha a m² con precisión y anular pendientes al revocar consentimiento. | Una baja anula el pendiente incluso sin motor. |
| RN31 | MVP | Combinar hechos normalizados en orden y explicar si coincide, se revisa o se excluye. | Filtrar agencia, permiso, pedido activo y oferta elegible. Calcular indicadores exactos con PostGIS y RN17/RN32 y validar la clasificación. | Zona incompatible prevalece sobre precio incomparable. |
| RN32 | MVP | Sin evaluación | Calcular con decimal el total y cada tope en moneda y base compatibles. E02 y E04 reutilizan el cálculo. | 100 ha a USD 2.000 por ha superan un tope total de USD 190.000. |
| RN33 | MVP | Clasificar la novedad para proponer, pedir revisión u omitir según D06. | Detectar evento y versión comercial, comprobar consentimiento y unicidad. Confirmación humana y escritura transaccional. | Dos tareas del mismo pedido, oferta y versión dejan un solo aviso. |
| RN44 | Diferida | Sin evaluación | Mantener deshabilitada la captura pública hasta acordar consentimiento y operación. | La muestra no crea un contacto real. |

**Prueba integrada.** Dos trabajadores procesan una rebaja. Sólo se conserva un pendiente. Si se revoca el permiso se anula, incluso con el motor caído.

## E07 · Contenido y archivos

Sin evaluación directa. Entrega a RN08 sólo el indicador de foto apta. Verificar titularidad, autorización, cantidad, metadatos y vigencia en cada descarga. El video permanece opcional.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN14 | MVP | Sin evaluación | Validar cantidad, titularidad y autorización de imágenes y datos asociados. | Rechazar la foto 31 y cortar la descarga de la revocada. |
| RN34 | MVP | Sin evaluación | Vincular hechos y material autorizado a la versión e invalidar derivados obsoletos. | Cambiar el precio impide reutilizar la pieza anterior. |
| RN35 | Video opcional | Sin evaluación | Limitar el ensayo opcional y validar permisos de exportación sin publicación automática. | Una foto pendiente impide exportar. |
| RN36 | Video opcional | Sin evaluación | Distinguir guardado, validación y exportación con versión y manejo de errores. | Fallo de exportación conserva el aviso y exige revisión. |
| RN49 | MVP | Sin evaluación | Proteger originales y derivados, retirar metadatos y cortar rutas revocadas. | Una URL vieja no devuelve la imagen revocada. |

**Prueba integrada.** Una foto revocada antes de aprobar deja de contar como apta y la descarga queda cerrada aunque hubiera previa conforme.

## E08 · Panel de control

Sin evaluación directa. Lee resultados confirmados. Calcular indicadores por hechos y fecha histórica. Separar las métricas técnicas de las acciones comerciales.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN40 | MVP | Sin evaluación | Contar por fecha de cierre y operación, distinguiendo importes omitidos. | Reofertar no elimina la venta histórica. |
| RN41 | Diferida | Sin evaluación | Aplazar el indicador comparativo hasta acordar período y población. | El panel omite comparaciones sin definición. |
| RN42 | MVP | Sin evaluación | Ordenar hechos persistidos e identificar actor, recurso y tarea vigente. | Una simulación de ZEN no aparece como actividad comercial. |

**Prueba integrada.** Repetir una decisión en sombra no crea actividad, cierre, contacto ni cambio en el panel.

## E09 · Operación asistida y portales

Sin evaluación directa. Una fila importada sigue el circuito ordinario de E02 o E06. Conciliar origen y permisos, deduplicar y controlar la baja por canal con evidencia independiente.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN03 | MVP | Sin evaluación | Producto y agencia acuerdan responsabilidades. El sistema separa el tiempo de cada equipo. | Conciliar las horas de asistencia por responsable. |
| RN43 | MVP | Sin evaluación | Guardar evidencia y responsable de cada canal y distinguir baja interna de externa. | El portal sigue pendiente hasta recibir comprobante. |
| RN45 | MVP | Sin evaluación | Conciliar por clave de origen e importar sin duplicados. Exigir permiso antes del contacto. | Repetir la planilla no duplica pedidos ni genera avisos. |

**Prueba integrada.** Reimportar una fila sin consentimiento no autoriza contacto ni publica una revisión aunque cumpla mínimos.

## ET · Plataforma y validación

Ejecutar el SDK y las tres tablas como dependencia interna. Resolver y verificar el lote, validar entradas y salidas, aislar agencias y preparar reversión y métricas.

| RN | Alcance | ZEN | Backend o equipo | Prueba de frontera |
| --- | --- | --- | --- | --- |
| RN46 | MVP | Sin evaluación | Operar NGINX, web y API separadas y empaquetar ZEN dentro de la API y el trabajador. | Sin ruta HTTP de reglas y sin acceso directo del navegador a SQL. |
| RN47 | MVP | Sin evaluación | Exigir evidencia versionada y resolución de fallos críticos antes de avanzar. | Un caso obligatorio fallido impide promover el paquete. |
| RN48 | MVP | Sin evaluación | Conciliar comandos, versiones y copias antes de reejecutar o reabrir. | Reintentar un comando confirmado no recalcula políticas. |
| RN50 | Salida condicional | Sin evaluación | Validar conmutación, reversión, objetivos y autorización para producción. | Sin ensayo de recuperación se suspende la puesta en producción. |

**Prueba integrada.** Una réplica con archivo alterado queda fuera de la promoción. La versión sana sigue atendiendo.

