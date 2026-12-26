# Modelo de datos · PostgreSQL y PostGIS · S6

**R14 · S6 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](../Supuestos.md) · [Reglas](../Reglas.md) · [Backlog](../Backlog.md) · [Casos de RN08](../Publicacion.md)

[Índice](../LEEME.md) · [DBML declarativo](Modelo-Coevo.dbml) · [Diccionario del piloto](Diccionario.csv) · [Claves foráneas](Relaciones.csv) · [Impacto por atributo](Impacto-301-campos.csv) · [Impacto por relación](Impacto-81-relaciones.csv)



## Extensión del perfil R3

Se agrega una tabla propia del piloto para respaldos de precisión. El inventario de impacto conserva sólo el universo R3 de origen. Diccionario, Relaciones y DBML son la proyección S6. Las acciones proteger_ubicacion y revocar reutilizan estructuras de control existentes.

## Alcance lógico propuesto

El perfil usa 19 de las 28 tablas de R3, 197 de 301 atributos y 54 de 81 relaciones originales. El piloto añade permiso_precision como vigésima tabla. Las extensiones del piloto suman doce atributos y cinco relaciones respecto del subconjunto de R3. En total, 209 atributos y 59 relaciones. Los elementos no utilizados siguen en la referencia. Si la base existente ya contiene los objetos diferidos se conservan, sin habilitar lectura, escritura ni tareas. En una base nueva y aislada el DBML representa el núcleo mínimo. No ejecutar eliminaciones ni usar este diseño como migración.

| Ámbito | Tablas necesarias | Tablas futuras | Atributos activos | Relaciones de salida |
| --- | --- | --- | --- | --- |
| E01 | agencia, persona, invitacion, membresia | — | 38 | 7 |
| E02 | inmueble, oferta, revision, autorizacion, publicacion | — | 58 | 16 |
| E03 | ubicacion, permiso_precision | — | 27 | 8 |
| E04 | preparacion | — | 10 | 4 |
| E05 | reserva, cierre, importe_cierre | — | 27 | 11 |
| E06 | — | contacto, pedido, aviso | 0 | 0 |
| E07 | archivo, foto_revision | pieza | 18 | 6 |
| E08 | actividad | — | 10 | 3 |
| E09 | — | anuncio, verificacion, lote_carga, fila_carga, origen_pedido | 0 | 0 |
| ET | comando, trabajo | — | 21 | 4 |

### Relaciones principales

El diagrama resume las relaciones de negocio. El CSV y el DBML detallan las claves compuestas por agencia y las referencias cruzadas.


[Mermaid editable](../diagramas/Relaciones.mmd) · [Gráfico](../diagramas/Relaciones.svg)

```mermaid
erDiagram
    agencia ||--o{ invitacion : emite
    agencia ||--o{ membresia : delimita
    persona ||--o{ membresia : participa
    agencia ||--o{ inmueble : contiene
    inmueble ||--o{ oferta : origina
    oferta ||--o{ revision : versiona
    revision ||--o| autorizacion : documenta
    oferta ||--o{ publicacion : registra
    revision ||--o| ubicacion : ubica
    revision ||--o{ foto_revision : ordena
    archivo ||--o{ foto_revision : ilustra
    revision ||--o{ preparacion : sustenta
    oferta ||--o{ reserva : admite
    oferta ||--o| cierre : concluye
    cierre ||--o{ importe_cierre : historiza
    agencia ||--o{ comando : delimita
    comando ||--o{ actividad : identifica
    comando ||--o{ trabajo : difiere
    revision ||--o{ archivo : origina
    revision ||--o| permiso_precision : respalda
    membresia ||--o{ permiso_precision : acredita
    agencia ||--o{ permiso_precision : delimita
```



## Invariantes que no se pueden recortar

1. **Agencia.** Verificar permiso y pertenencia por acción. No unir personas por correo. Las claves de dominio incluyen la agencia. Al reutilizar conexiones fijar el contexto sólo en la transacción. Impedir revocar al último responsable.
2. **Identidad comercial.** Referencia única por agencia incluso tras la baja. Separar inmueble, oferta, revisión de trabajo y versión pública. La revisión pública debe pertenecer a la misma oferta. No reutilizar una referencia para otro negocio. Aplicar los índices únicos parciales descritos en el DBML.
3. **Precio.** Importe decimal con dos posiciones, área positiva con cuatro. Convertir 12.500,00 a 12500.00 tras confirmación. Comparar el total por ha multiplicando importe por ofrecida_m2 y dividiendo por 10.000 antes de redondear para mostrar. No sustituir superficie ofrecida por terreno o cubierta. Con moneda incompatible o base desconocida excluir de un filtro numérico. En ventas, monto privado ausente es pendiente. Precio pendiente bloquea publicación, a consultar es explícito.
4. **Geografía.** Point y MultiPolygon con SRID 4326. Coordenadas en orden longitud y latitud. Rechazar geometría vacía o inválida. Comprobar autorizaciones antes del filtro espacial y aplicar GiST sobre punto_publico. El punto de entrada no deriva del contorno. No inferir el área comercial del cálculo de PostGIS.
5. **Concurrencia.** Una reserva activa por oferta y un solo cierre compatible. Claves de idempotencia por agencia y persona, vinculadas a operación e intención. El reintento no duplica un efecto ni sustituye la política registrada. En una mutación, confirmar dominio, comando y actividad de negocio aplicable juntos. La carga de foto agrega su trabajo en la misma transacción. Un fallo no deja efectos parciales.
6. **Versiones.** Distinguir version de concurrencia, version_comercial de oferta y versión del lote de RN08. No adelantar una generación de caché. El lote vigente y motivo se guardan en comando.politicas cuando procede. Las ejecuciones en sombra no alteran los hechos.
7. **Objetos privados.** La base registra referencias de objetos y evidencia de uso. Una revocación prevalece sobre el resultado tardío. Conciliar objetos externos después de una interrupción. No servir el original ni reabrir la descarga sin comprobar derechos tras restaurar.
8. **Cola.** En trabajo, sólo preparar_copia con recurso de la misma agencia. Reclamar atómicamente con plazo en disponible_en e intentos creciente sin reinicio. Confirmar con estado, agencia, ID, plazo e intento vigentes. Si el efecto es incierto, conciliar antes de reintentar. Separar reintento y revisión humana.

## Diferencias respecto de R3

| Ubicación | Efecto en ensayo | Al reactivar |
| --- | --- | --- |
| revision.texto_origen | Omitido. No se conserva el aviso pegado. | B19 exige revisar almacenamiento privado y distinguir sugerencia de confirmación. |
| preparacion.pedido_id | Omitido junto con la FK compuesta hacia pedido. No hay alta ni lectura de contactos. | Tras D06 completa y B44, restituir la FK por agencia y comprobar permiso también al salir. |
| oferta.version_comercial | Se conserva sin originar eventos de aviso. | Revisar disparadores antes de habilitar RN33. |
| actividad | Se conserva, sin endpoints del panel. No duplicar montos ni teléfonos. | Verificar históricos, intervalos, permisos y actividad de prueba antes de E08. |
| trabajo.tipo | Sólo preparar_copia. El consumidor no procesa tareas futuras. | Activar productores y consumidores compatibles por versión y después de pruebas específicas. |
| archivo.tipo | Sólo image/jpeg e image/png. | Video requiere D09 y PR15. |
| Nueve tablas diferidas | No asumir que no existen en una base previa. | Antes de habilitar, revisar datos existentes, claves compuestas, roles y reversión en un entorno aislado. |

## Verificación de recuperación

B54 ensaya SQL y versiones de objetos. B94 agrega manifiesto de políticas, trabajos e integridad por agencia. Registrar punto recuperado, duración, faltantes, comprobación del acceso y autorización de reapertura. D08 debe fijar límites propios. La caída de un nodo o un sitio completo pertenece a la salida distribuida y no queda demostrada por el piloto.

## Medidas y evidencia fuera del sistema

Las columnas de medida conservan la posibilidad de valores nulos para borradores. Aplicar la exigencia por tipo al validar la revisión, sin convertir todas las superficies en obligatorias en la tabla. La confirmación comercial se coteja en el proceso de revisión con evidencia de la fuente. La fracción usa ubicacion.fraccion_confirmada. El terreno no sustituye a la cubierta. Sin fotos y con autorización textual, no inventar un archivo ni una portada.

Sólo el cierre con reserva consume una reserva previa. Para el directo, cierre.reserva_id queda nulo. En S6 no se crea una columna de comprobante. Custodia de casos, firmas, plazos, ofertas de pago y evidencias por canal se llevan fuera de la base del piloto.


## Fotos y autorización

**Origen y derechos.** Crear primero la revisión de trabajo. E07_01 exige X-Revision-Id, agencia local, autenticación y clave. Verificar borrador editable antes de la carga. Conservar revisión de origen, huella del contenido y ruta en la intención. El objeto es privado. 201 acredita recepción. Registrar el comando, archivo y trabajo en una transacción. Conciliar objetos huérfanos tras respuesta incierta.

El trabajador sólo genera una copia depurada por agencia, revisión de origen y archivo. El intento vigente verifica baja, estado, origen, vencimiento y versión antes de confirmar. Listo acredita saneamiento técnico. Sólo R autoriza luego con evidencia. Si R revoca mientras se procesa, marcar Revocado, incrementar versión y cancelar la posibilidad de confirmar en la misma transacción. Eliminar o aislar residuos privados sin servirlos. El permiso nunca se recupera por reintento.

foto_revision permite usar un archivo en otras revisiones de la misma oferta. Verificar la pertenencia de origen y destino. Una revocación alcanza todas sus asociaciones e invalida las preparaciones afectadas. La ficha textual sólo sigue visible si mantiene autorización y elegibilidad independientes. Volver a autorizar exige otro archivo. Probar el adaptador en R07 y el enlace público en R09.


## Corte de acceso exacto

**Cuando se retira el permiso de ubicación exacta**

1. O o S informa al R de guardia sin copiar coordenadas privadas al registro de soporte. Escalar al suplente si no responde. Si el riesgo persiste, suspender el canal afectado por el procedimiento de contingencia. La alerta por sí sola no cambia permisos.
2. R solicita proteger_ubicacion por E02_13, con motivo, versión de oferta e idempotencia. Desde publicada u oculta, registrar el evento en publicacion con la revisión pública y su versión resultante. Mantener Oculta, incrementar versión comercial e invalidar preparaciones juntos. No consultar ZEN. En conflicto recargar y repetir con la intención actual. Si no se puede verificar vigencia, interrumpir la entrega.
3. Toda lectura controlada consulta elegibilidad en el primario. Hasta aprobar una sucesora aproximada, prohibir mostrar la protegida, también después de restaurar. Mientras está oculta devolver 404 público. Editar un borrador por sí solo no produce ese corte.
4. R valida punto público independiente y sin llegada, confirma difusión de la nueva revisión y la aprueba. Sigue oculta hasta mostrar expresamente. Para volver a exacta exigir una revisión posterior con nueva autorización y entrada confirmada. Nunca calcular el portón desde el contorno. Ver [invariantes](../datos/Modelo.md).


## Regla de concurrencia y recuperación

Serializar por oferta. Comparar publicacion.version_resultado de la última barrera con el último evento publicar. Una barrera obliga a aprobar una sucesora distinta, aproximada y sin llegada antes de permitir mostrar. No basta un valor anterior de autorizacion. Consultar el historial completo incluso tras volver a ocultar. Si el registro de bajas posterior a la copia no puede conciliarse en B94, bloquear el acceso. En nuevas cargas no permitir un origen nulo. Para material previo, aislar hasta atribuir origen verificable o recargar. Sin migración ejecutada.

## Base previa de precisión incorporada al piloto

Partir del esquema previo y agregar permiso_precision en B12. El diseño incorpora 11 campos y 4 relaciones respecto de las 19 tablas iniciales. No asignar permisos por defecto ni reconstruir avales con datos de navegación. Ensayar migración y reversión en entorno aislado. Al volver atrás, mantener bloqueadas las exactas que no puedan comprobarse.

Descartar significa E02_13 con accion retirar y motivo desde Borrador disponible. Sólo R, con versión y clave. Puede no existir revisión. Cambiar a Retirada y conservar referencia, comando y actividad de oferta descartada en una transacción. Sin revisión no insertar publicacion ni simular una FK. Si hay borrador, conservarlo inmutable y registrar retirar con su ID. Con revisión enviada, resolverla antes o devolver 422. Repetir la misma intención no duplica el hecho. La referencia retirada responde 410 neutro.

PR36 usa en R07 datos sintéticos precargados en B12 con una revisión histórica aprobada y un solo borrador de la misma oferta. La foto histórica ya autorizada se asocia al borrador, sin alterar la histórica. Probar la carga nueva en el borrador por separado. En R08 completar el ciclo real de aprobación y copia por E02_12 y E02_08. En R09 comprobar PR39. El origen de archivo es inmutable y foto_revision identifica cada destino.

Una preparación habilitada caduca ante vencimiento o pérdida de vigencia por versión, disponibilidad, precisión o derechos. E04_05 autorizado devuelve 200 con estado caducada sin texto ni url. El GET proyecta ese estado sin escribir. La mutación invalidante registra la caducidad y aumenta versión cuando corresponde. E04_06 no reproduce una copia vencida ni al reintentar la misma clave. Requiere nueva preparación. Una copia local anterior no puede retirarse.

Supuesto D04 pendiente. En casa admitir total informado o consulta expresa. Con base ha, aun con ofrecida_m2, conservar borrador y devolver previa con base_no_admitida sin ficha. Enviar, aprobar o mostrar falla con 422. Campo y lote pueden usar ha con ofrecida confirmada. El backend calcula, sin sustituir cubierta ni terreno. max_ha excluye casas y bases no comparables, max_total compara importes conocidos. Mapa y lista comparten resultado.

En el descarte usar actividad.tipo oferta_descartada, recurso oferta, recurso_id de la oferta y comando_id único para la intención. El motivo es obligatorio en el comando. No copiar el texto libre a actividad ni a telemetría. En un descarte sin revisión el motivo queda respaldado en el registro operativo externo, identificado por comando. El historial E02_14 sólo muestra eventos editoriales existentes.

### Respaldo privado de precisión

| Campo | Tipo PostgreSQL | Admite nulo | Clave | Destino | Descripción |
| --- | --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | agencia | Agencia propietaria del permiso. |
| revision_id | uuid | No | PK FK | revision | Una única constancia por revisión. Sin herencia al copiar. |
| entrada | geometry(Point,4326) | No |  |  | Punto autorizado exacto y privado. Comparar coordenadas sin redondeo. |
| evidencia | text | No |  |  | Folio de la fuente externa comprobada por R. Nunca difundir. |
| responsable_id | uuid | No | FK | membresia | Responsable activo de la agencia que verificó la constancia. |
| registrada_en | timestamptz | No |  |  | Instante de alta por el servidor en OP-P. |
| desde | timestamptz | No |  |  | Inicio inclusivo de vigencia. |
| hasta | timestamptz | No |  |  | Fin exclusivo, posterior a desde. Nunca prorrogar automáticamente. |
| revocada_en | timestamptz | Sí |  |  | Instante de baja terminal. Nulo mientras no se revoque. |
| revocada_por | uuid | Sí | FK | membresia | R local que revoca. Obligatorio al registrar la baja. |
| motivo_revocacion | text | Sí |  |  | Motivo privado obligatorio y significativo al revocar. |

| Tabla hija | Columnas | Tabla padre | Clave referenciada | Al borrar | Al cambiar clave |
| --- | --- | --- | --- | --- | --- |
| permiso_precision | agencia_id | agencia | id | RESTRICT | RESTRICT |
| permiso_precision | agencia_id, revision_id | revision | agencia_id, id | RESTRICT | RESTRICT |
| permiso_precision | agencia_id, responsable_id | membresia | agencia_id, id | RESTRICT | RESTRICT |
| permiso_precision | agencia_id, revocada_por | membresia | agencia_id, id | RESTRICT | RESTRICT |

La clave primaria es (agencia_id, revision_id). Las referencias a revisión y membresía incluyen agencia. Exigir desde anterior a hasta y baja con fecha, autor y motivo juntos o los tres nulos. El folio y el motivo informado requieren texto significativo. El punto es privado y se coteja contra la entrada propuesta. No almacenar una decisión de vigencia calculada con el reloj. La restricción de unicidad la aporta la clave primaria, sin otro índice parcial.

OP-P es el procedimiento interno propuesto para R en el entorno aislado. Reutiliza la identidad, la autorización local y la transacción de la API. Usa un comando operativo restringido, sin agregar una ruta HTTP abierta, otro motor ni acceso directo de personas a SQL. El alta se implementa con B22 y B23. La baja integrada con E02_13 se verifica en B32. El registro de verdad es permiso_precision en el primario. La planilla de control sólo referencia evidencia del ensayo.

1. O, S asignado o R carga una zona y propone la entrada de una revisión en borrador con E03_02, manteniendo precisión aproximada, confirmar_entrada falso y permitir_llegada falso. La propuesta queda privada. El respaldo de precisión se tramita antes del PUT exacto y es independiente de E02_10.
2. R verifica la fuente y solicita OP-P alta con clave, versión de concurrencia, agencia, revisión, referencia del documento e intervalo. El servicio comprueba vínculo activo de R, pertenencia a la oferta, borrador editable, entrada propuesta y plazo. Toma entrada del primario, responsable de la sesión y registrada_en del servidor. Registrar una sola fila por agencia y revisión, comando y actividad en una transacción. No escribir el documento ni el punto en trazas. Devolver confirmación privada, clave y versión actualizada de oferta. Misma clave e intención sólo reconcilian. Una segunda constancia distinta exige nueva revisión.
3. El PUT exacto posterior de R usa la versión actual. Verificar en la misma transacción agencia, revisión, entrada idéntica en SRID 4326 y fecha de servidor en [desde, hasta), con revocada_en nulo. Un permiso de otra agencia no se busca ni se revela. Con recurso local y permiso ausente, no iniciado, ajeno al punto, vencido o revocado devolver 422. Un recurso ajeno sigue sujeto al control de acceso. Con primario incierto devolver 503. Un cuerpo válido no crea la constancia. La navegación requiere además permitir_llegada verdadero. Guardar lugar invalida el permiso de difusión previo, nunca la prueba ya verificada para la misma entrada. Tras el cambio R debe confirmar difusión sobre el contenido final.
4. Al enviar, aprobar, mostrar, recuperar, copiar o entregar contenido exacto revalidar el respaldo. No deducir vigencia de Redis, un QR, el lote ZEN o el estado previo. Si se modifica o sustituye la entrada respaldada, no trasladar la autorización. Para otra entrada usar nueva revisión. Si la anterior es pública y existe riesgo, proteger primero.
5. OP-P baja de R exige motivo y versión actuales. Marcar revocada_en, revocada_por y motivo_revocacion juntos. Si la revisión respalda la oferta pública exacta, aplicar en esa transacción la barrera de E02_13, ocultar, incrementar contadores una vez y caducar preparaciones, incluso con reserva. Si sólo hay borrador, bloquear su exactitud sin afectar la versión pública independiente. La barrera de emergencia E02_13 puede activarse antes de completar el trámite de baja. Jamás depende de ZEN.
6. En el instante hasta, la lectura corta la precisión por la fecha incluso si el trabajador está detenido. Excluir de mapa y lista, denegar descarga y devolver 404 neutro en ficha y QR antes de exhibir antecedentes. Una retirada conserva 410 según el contrato. Ante incertidumbre devolver 503 sin material. En conciliación, un R registra la protección pendiente antes de cualquier reexhibición. Reabrir sólo tras aprobar una sucesora aproximada sin llegada y mostrarla expresamente. Una exacta posterior requiere respaldo nuevo. Conciliar permisos y bajas en B94 antes de abrir. Nunca asumir autorización para datos históricos.

## Versiones, concurrencia y caducidad

| Objeto | Versión que se compara | Ejemplo de PR10 |
| --- | --- | --- |
| Guardar edición privada | Oferta.version, concurrencia de la oferta | 12 pasa a 13. La comercial sigue en 7. |
| Preparar o recuperar | Oferta.version_comercial y revision_publica_id | E04_04 recibe version_oferta 7. La edición privada aislada conserva la preparación. |
| Habilitar copia | Preparacion.version en cabecera y comprobación de vigencia pública | Se revalida la oferta, la precisión y los derechos. La copia local no acredita envío. |
| Cambio comercial | La aprobación con nuevo precio incrementa version_comercial | 7 pasa a 8. GET propio 200 caducada. Copiar 409 sin texto ni URL. |

La versión de concurrencia Oferta.version cambia con toda mutación del agregado, incluso privada. Se usa en las cabeceras de escritura de oferta y en Revision, Ubicacion, VistaPrevia, Reserva y Cierre cuando exponen version_oferta. Oferta.version_comercial aumenta una sola vez por cambio de material o elegibilidad pública de la oferta. No aumenta por abrir, editar, enviar o rechazar un borrador sin impacto público.

E02_06 aporta ambos contadores. Sólo Preparar.version_oferta, Preparacion.version_oferta y preparacion.version_oferta toman el valor de Oferta.version_comercial. E04_04 coteja ese valor al preparar, devuelve 409 ante desfase y captura la revisión pública. E04_06 usa X-Version-Esperada de la propia preparación. Una copia válida incrementa su versión y pasa a Habilitada. Cada nueva lectura o copia relee la revisión pública, versión comercial, disponibilidad, visibilidad, agencia, habilitación del actor, permiso exacto, canal y derechos de imagen en el primario, también al reintentar. Un actor sin autorización no obtiene contenido. Un fallo de lectura indispensable devuelve 503.

Al publicar otra revisión, modificar precio publicado, ocultar, proteger, retirar, mostrar, reservar, liberar o cerrar, actualizar el contador comercial y caducar las preparaciones previas en la transacción. Cambios externos a la oferta, como suspensión, cambio de canal institucional o baja de imagen, invalidan todas las preparaciones afectadas aunque no cambie el contador de la oferta. Un vencimiento por reloj se proyecta en lectura sin escribir. La reactivación no revive material inválido. Una invalidación persistida incrementa la versión de preparación una sola vez. Con autor autorizado, E04_05 da 200 caducada sin texto ni url y E04_06 copiar da 409 sin contenido incluso con una clave previa. Una cancelación tampoco entrega material. ET_01 sólo concilia el resultado mínimo.

## Conciliación del motivo sin revisión

OP-D se aplica al descarte sin revisión. El responsable R custodia el motivo en el registro externo restringido de la agencia. Antes de enviar, preparar el respaldo con agencia, persona_id de E01_01, Idempotency-Key, oferta, operación E02_13, acción retirar, folio y fecha. La clave única del registro es (agencia_id, persona_id, clave). No copiar el motivo a planillas compartidas ni a actividad, telemetría o resultado de API. El ejemplar externo conserva el motivo y el cotejo con el pedido. El folio nunca es la clave de otra agencia.

R coteja la constancia preparada y la versión antes de ejecutar. El adaptador operativo de la API comprueba por la clave compuesta un respaldo preparado e inmutable de esa intención y motivo, sin almacenar el texto en SQL. Falta o diferencia da 422. Si la consulta no es fiable, 503 y sin descarte. Si existe un comando confirmado, conciliar el resultado verificando identidad e intención antes de tratarlo como una acción nueva. El registro externo es una dependencia de este descarte y no condiciona el retiro de una publicación con revisión ni la protección de ubicación.

En el commit local conservar comando con su clave y una sola actividad oferta_descartada enlazada por comando_id. Si no hay revisión no crear publicacion. Con borrador existente conservar la revisión inmutable y el evento editorial. Tras la confirmación, R actualiza el estado externo y referencia el resultado mínimo. El registro externo y SQL no forman una única transacción. Si se pierde la respuesta, el autor con permiso consulta ET_01 y coteja recurso_id y versión. Si falta el resultado, mantener pendiente y reintentar con idéntica clave. El custodio autorizado reconcilia el folio mediante la clave compuesta sin exponer comando.id al cliente. Si el autor perdió acceso, escalar a conciliación operativa, sin otorgar acceso a terceros a ET_01. En B94 verificar que el mismo folio corresponde a un hecho y no rehacer el descarte.

## Invariantes de S6

El diseño conserva las 20 tablas, 209 campos, 59 relaciones y seis índices parciales. Requiere ampliar el dominio de revision.estado y probar las condiciones de comando al implementar la migración. El motivo del relevo sólo se registra en revision.motivo. El estado reemplazada no se confunde con sustituida. El índice parcial de revisión abierta sigue incluyendo únicamente borrador y en_revision. El enlace entre revisión anterior y nueva se reconstruye por oferta, numeración consecutiva y comando de relevo. El servidor valida que exista una única sucesora en el commit.

### S5-A02 · Falta una salida para un borrador con permiso

El reemplazo resuelve un error en la revisión de trabajo de una oferta que debe conservarse. Puede existir o no una publicación anterior. E02_12 admite la acción reemplazar_borrador con revision_id y motivo significativo de tipo Texto. Sólo R habilitado. Exigir Idempotency-Key y X-Version-Esperada de la oferta. El identificador debe apuntar al borrador actual de esa misma oferta y agencia. No aplicar a una oferta retirada o cerrada. Una revisión enviada debe resolverse por su circuito de decisión.

En una transacción del primario bloquear la oferta, comprobar versión, cerrar primero v2 como reemplazada y registrar el motivo sólo en esa revisión. Abrir v3 con nuevo ID, número consecutivo y autor actual. Copiar el contenido editorial de v2 y recalcular pendientes. No copiar asociaciones de fotos, ubicación, entrada, contorno, permisos de precisión, autorización de difusión ni aprobaciones. Conservar los antecedentes de v2 inmutables e inelegibles. El nuevo estado de ubicación es Sin punto. Asociar de nuevo sólo fotos con derechos verificados. Nunca modificar el origen del archivo.

La misma transacción registra comando y una actividad revision_reemplazada que apunta a v2, incrementa Oferta.version una vez y devuelve 200 ReciboRelevo con revision_trabajo_id de v3. Mantener referencia, revision_publica_id, visibilidad, disponibilidad, preparación elegible y version_comercial. Sin evento de publicación, OP-D ni RN08. En fallo revertir ambas transiciones. Una repetición autorizada recupera el mismo resultado. Dos intenciones distintas con igual versión producen un éxito y un 409. Motivo ausente o blanco da 400, rol insuficiente con cuerpo válido 403, origen inválido 422 e incertidumbre esencial 503.

Ejemplo de AC6. v1 publicada permanece igual. En v2 falta superficie y el permiso corresponde a A. No se obliga a completar o enviar v2 para poder sustituirla. R la reemplaza, propone B en v3 y obtiene otro respaldo si requiere precisión exacta. Si el riesgo se refiere a la ubicación publicada, protegerla primero.

### S5-A04 · La confirmación puede omitir datos de cotejo

ET_01 devuelve 200 Resultado al consultar un comando accesible. El campo operacion identifica el comando HTTP y codigo conserva su estado HTTP original. Para E02_12 y E02_13 exigir ID de oferta, código 200 y versión resultante de oferta. Para E05_02 exigir ID de reserva, código 200 y versión resultante de oferta. Para E04_04 exigir ID de preparación, código 201 y versión propia inicial. El identificador de operación es el operationId registrado por el servicio. La confirmación de estas cuatro operaciones requiere los tres campos no nulos y versión positiva. En pendiente pueden faltar. No imponerlos indiscriminadamente al resto de operaciones.

La invariante se verifica al confirmar comando en la misma transacción. Un confirmado incompleto tras restauración bloquea la conciliación. No inventar una versión con el estado actual. Si el resultado indispensable no se puede verificar, 503 sin contenido y revisión operativa. Ausencia no demuestra ausencia del efecto. Mantener comprobación de autor, pertenencia e intención y excluir motivos, coordenadas y textos comerciales de la respuesta.

### S5-A06 · Faltan vínculos de baja y recuperación

H02 incluye explícitamente B32 en R08 para integrar la baja OP-P. H08 incluye B94 en R12 para conciliar el descarte OP-D. PR46 parte de una copia anterior a ambos hechos y del registro posterior bajo custodia. Verificar que la revocación, la barrera, el corte de descarga y la caducidad sobreviven a la restauración. Para el descarte sin revisión localizar por agencia, persona y clave un único folio, un comando confirmado y una actividad de oferta descartada, sin evento de publicación. Cotejar oferta, acción, código y versión, sin duplicar la operación.

Repetir con el folio faltante, duplicado, de otra agencia o con versión discordante. Mantener aislamiento y retorno manual mientras exista una diferencia. B94 exige además los tres objetivos D08 acordados y medidos. Sin conciliación completa B57 queda bloqueado. AC3 comprueba el retorno manual por separado. Registrar sólo referencias de prueba en Conciliacion-PR46.csv.

### S5-A10 · El total rural puede superar el formato de salida

Se propone conservar Importe con dos decimales y hasta 16 enteros. Con precio por ha calcular el total exacto en decimal de precisión suficiente antes de filtrar. Para la salida, si el total positivo exacto es inferior a 0,01 omitir total. En los demás casos redondear mitad hacia arriba y verificar el máximo 9.999.999.999.999.999,99. Para consulta expresa no hay total. Nunca truncar un exceso, convertirlo en consulta ni publicar una ficha monetaria incompleta para eludir la validación.

Si precio y superficie individuales son válidos, permitir el borrador. E02_11 devuelve 200 con total_fuera_rango en faltantes y sin ficha. E02_12 al enviar o aprobar y E02_13 al mostrar devuelven 422, sin transición. Para un dato previo fuera de rango, cortar proyección, excluirlo de lista y mapa y exigir corrección. La forma inválida de un importe individual sigue dando 400. ZEN RN08 no recibe importes.

PR11 compara un campo de 1 ha por 9.999.999.999.999.999,99 con otro de 2 ha por 5.000.000.000.000.000,00 por ha. El segundo excede el máximo en un centavo. Con 1,5 ha por 100,01 el total de 150,015 se compara sin redondear y se muestra como 150,02. Estos importes de frontera son sintéticos.


## Condiciones de aceptación de S6

Los invariantes usan los campos existentes de comando, actividad, revision y preparacion. No se crea una nueva tabla. Se debe probar la migración de restricciones sobre datos sintéticos.

### F02 · Una baja durante la suspensión carece de salida operativa

Propuesta para D03. Ante un aviso en una agencia suspendida, operación registra fecha, referencia reservada, agencia y responsable en el expediente restringido. Deja la comprobación de reactivación pendiente. El canal debe serializar la recepción de avisos y la comprobación de reapertura por agencia. Si no puede demostrar que revisó el último aviso, mantener suspensión. La planilla sólo documenta el ensayo.

Excepción limitada a la baja interna OP_P_BAJA. Sólo R identificado y con vínculo local vigente puede solicitar el corte usando la referencia del aviso verificado. El adaptador resuelve permiso y versión en el primario sin entregar inventario a R. Exigir motivo, clave y versión confirmada por el procedimiento. No conceder acceso comercial, consulta pública, alta de permisos ni otras mutaciones. Una discrepancia de versión requiere cotejo y nueva confirmación. Un vínculo inactivo jamás opera. Si no hay R habilitado o el aviso no está identificado, operación conserva el bloqueo y escala al titular.

El primario registra revocación y actividad y, cuando afecta a la revisión pública exacta, barrera, ocultación y caducidad en un único cambio. Conciliar por el canal interno y cotejar el expediente. P recibe sólo el resultado del control administrativo. E01_03 devuelve 422 si falta una constancia o queda un aviso pendiente y 503 si la comprobación es incierta. Con los requisitos completos puede reactivar. Recalcular entrega por recurso sin levantar la barrera. Verificar que B permanece independiente.

### F03 · La identidad del comando no está cerrada

El conjunto OperacionConciliable se deriva de las 24 mutaciones HTTP incluidas. Coincidencia literal, sin recorte ni alias. Un código mal formado invalida el resultado. Un cliente no debe interpretar una respuesta inválida como confirmación ni iniciar una intención distinta. El productor debe rechazar su propia proyección inconsistente con 503, sin material. Al confirmar E02_12 y E02_13 usar ID y versión resultante de oferta con código 200. E05_02 usa ID de reserva y versión de oferta con 200. E04_04 usa ID y versión inicial de preparación con 201.

OP_P_ALTA y OP_P_BAJA son identificadores internos de comando. La conciliación se realiza por el adaptador privado, previa verificación de autor, agencia y facultad vigente. El ámbito de unicidad sigue siendo agencia, persona y clave. La firma de intención vincula operación, destino, versión y contenido validado. Una clave reutilizada para otro propósito genera conflicto, sin efecto. ET_01 nunca devuelve esos nombres. Ante intento de consultar una clave exclusivamente interna por HTTP, aplicar las denegaciones de acceso y, sin recurso HTTP visible, 404 neutro.

Ante pérdida de confirmación recuperar primero el estado interno con la misma clave. Confirmado exige ID de permiso y versión resultante de la oferta. Pendiente mantiene la espera, sin una segunda escritura. Ante ausencia verificar antes de repetir la intención exacta. Si no se puede conciliar, bloquear y escalar. En suspensión sólo se permite conciliar la propia baja restrictiva. No transportar el punto, motivo ni documento en la confirmación.

### F04 · El reintento tardío del relevo queda ambiguo

Cambio contractual de ensayo. E02_12 devuelve 200 ResultadoRevision. Enviar, aprobar y rechazar devuelven Oferta. Sólo reemplazar_borrador devuelve ReciboRelevo. La operación de relevo no devuelve una instantánea de la oferta. El recibo registra accion, oferta_id, revision_reemplazada_id de v2, revision_trabajo_id de la sucesora v3 al confirmar y version_resultado de oferta en ese momento.

En la misma transacción conservar comando.recurso_id de la oferta, codigo 200 y version_resultado. La actividad revision_reemplazada de ese comando identifica v2. La sucesora corresponde a la misma agencia y oferta con número de v2 más uno. Exigir una única coincidencia y dos ID distintos. Validar estos invariantes en dominio y tras restauración. Si no se pueden reconstruir, bloquear con 503 y conciliar sin recrear el relevo. No añadir una tabla ni copiar motivos en el recibo.

Al perder la respuesta, consultar ET_01. Con acceso vigente, repetir exactamente la intención, incluida la versión inicial, antes de comparar con la versión actual. El resultado repetido identifica v3 aun si v4 ya existe. E02_06 determina la revisión editable y versión vigentes. Para otra intención con versión perdida responder 409. Comprobar en el cliente la rama correspondiente a la acción.

### F06 · La restauración no exige repetir toda la consulta

B38 y AC7 definen en R10 dos casos, uno con preparación todavía preparada y otro ya habilitado. Conservar ID, autor, agencia, versión y clave de habilitación cuando exista. B94 repite los casos con la candidata de recuperación en R12. Partir de una copia anterior a la baja, reconciliar primero los hechos posteriores y mantener aislamiento durante la comprobación.

En PR46 recuperar como autor vigente mediante E04_05. Exigir 200 caducada sin texto ni URL en ambos casos. E04_06 copiar con clave nueva devuelve 409 sin material. Para la que había sido habilitada repetir además la clave original con el mismo resultado de denegación. Verificar ausencia de nuevos efectos. Adjuntar las dos constancias a Conciliacion-PR46 junto con el expediente de baja y descarte. Cualquier omisión o diferencia bloquea B94 y B57. Comparar además las tres medidas D08 y renovar evidencia al cambiar de candidata.

### F07 · Un motivo puede carecer de texto legible

Texto exige de 1 a 500 caracteres y al menos una letra A–Z, Ñ, vocal acentuada, Ü, su minúscula o una cifra 0–9. Los espacios, controles invisibles y signos solos no justifican una acción. Conservar el texto legítimo, incluidas tildes y puntuación. Este criterio lingüístico es una propuesta para el piloto en castellano. Antes de ampliar idiomas revisar el alfabeto de control.

Con identidad y acceso válidos, rechazar un motivo inválido con 400 antes de mutar, consumir la intención o crear actividad de negocio. Validar en E02_12 rechazar y reemplazar_borrador y en E02_13 retirar. Mantener los controles de pertinencia, autoridad y expediente en el dominio. La prueba estructural no acredita estos últimos.

### F08 · El texto revisado y el habilitado tienen límites distintos

Usar TextoComercial en Preparacion, su alta y Habilitacion. De 1 a 2.000 caracteres, con la misma comprobación de contenido significativo que los motivos. Revisar también operación, estado, precio o consulta, moneda y base cuando corresponda, zona y referencia. El saludo local no integra el material. La URL revisada debe ser exactamente el enlace habilitado. No truncar, agregar texto ni transformar separadores al copiar.

Fijar una única composición determinista por versión de candidata, revisión y canal. Antes de cambiar plantilla o canal, invalidar las preparaciones afectadas. Releer en primario y contrastar con la proyección revisada. Ante cambio de material caducar y devolver 409 sin contenido. Ante datos esenciales inciertos o una proyección interna inválida devolver 503 sin material. El cliente rechaza una salida que no coincida con su revisión. Incluir las correcciones en el reloj hasta habilitar una respuesta correcta.

Tras invalidar, la misma clave del alta no restaura contenido. La clave nueva de copia tampoco revive la anterior. Una clave nueva de alta con versión comercial vigente y oferta elegible puede crear otra preparación con ID distinto. Cancelar sigue sin entregar material.
