# Modelo de datos

Perfil R14-S6. Las once decisiones siguen pendientes: esto no autoriza el piloto. Esquema editable: [modelo.dbml](anexos/modelo.dbml).

[Índice](LEEME.md) · [DBML declarativo](anexos/modelo.dbml) · Diccionario del piloto · Claves foráneas · Impacto por atributo · Impacto por relación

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

Mermaid editable · Gráfico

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

## Corte de acceso exacto

**Cuando se retira el permiso de ubicación exacta**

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

1. O, S asignado o R carga una zona y propone la entrada de una revisión en borrador con E03_02, manteniendo precisión aproximada, confirmar_entrada falso y permitir_llegada falso. La propuesta queda privada. El respaldo de precisión se tramita antes del PUT exacto y es independiente de E02_10.
2. R verifica la fuente y solicita OP-P alta con clave, versión de concurrencia, agencia, revisión, referencia del documento e intervalo. El servicio comprueba vínculo activo de R, pertenencia a la oferta, borrador editable, entrada propuesta y plazo. Toma entrada del primario, responsable de la sesión y registrada_en del servidor. Registrar una sola fila por agencia y revisión, comando y actividad en una transacción. No escribir el documento ni el punto en trazas. Devolver confirmación privada, clave y versión actualizada de oferta. Misma clave e intención sólo reconcilian. Una segunda constancia distinta exige nueva revisión.
3. El PUT exacto posterior de R usa la versión actual. Verificar en la misma transacción agencia, revisión, entrada idéntica en SRID 4326 y fecha de servidor en [desde, hasta), con revocada_en nulo. Un permiso de otra agencia no se busca ni se revela. Con recurso local y permiso ausente, no iniciado, ajeno al punto, vencido o revocado devolver 422. Un recurso ajeno sigue sujeto al control de acceso. Con primario incierto devolver 503. Un cuerpo válido no crea la constancia. La navegación requiere además permitir_llegada verdadero. Guardar lugar invalida el permiso de difusión previo, nunca la prueba ya verificada para la misma entrada. Tras el cambio R debe confirmar difusión sobre el contenido final.
4. Al enviar, aprobar, mostrar, recuperar, copiar o entregar contenido exacto revalidar el respaldo. No deducir vigencia de Redis, un QR, el lote ZEN o el estado previo. Si se modifica o sustituye la entrada respaldada, no trasladar la autorización. Para otra entrada usar nueva revisión. Si la anterior es pública y existe riesgo, proteger primero.
5. OP-P baja de R exige motivo y versión actuales. Marcar revocada_en, revocada_por y motivo_revocacion juntos. Si la revisión respalda la oferta pública exacta, aplicar en esa transacción la barrera de E02_13, ocultar, incrementar contadores una vez y caducar preparaciones, incluso con reserva. Si sólo hay borrador, bloquear su exactitud sin afectar la versión pública independiente. La barrera de emergencia E02_13 puede activarse antes de completar el trámite de baja. Jamás depende de ZEN.
6. En el instante hasta, la lectura corta la precisión por la fecha incluso si el trabajador está detenido. Excluir de mapa y lista, denegar descarga y devolver 404 neutro en ficha y QR antes de exhibir antecedentes. Una retirada conserva 410 según el contrato. Ante incertidumbre devolver 503 sin material. En conciliación, un R registra la protección pendiente antes de cualquier reexhibición. Reabrir sólo tras aprobar una sucesora aproximada sin llegada y mostrarla expresamente. Una exacta posterior requiere respaldo nuevo. Conciliar permisos y bajas en B94 antes de abrir. Nunca asumir autorización para datos históricos.

## Invariantes de S6

El diseño conserva las 20 tablas, 209 campos, 59 relaciones y seis índices parciales. Requiere ampliar el dominio de revision.estado y probar las condiciones de comando al implementar la migración. El motivo del relevo sólo se registra en revision.motivo. El estado reemplazada no se confunde con sustituida. El índice parcial de revisión abierta sigue incluyendo únicamente borrador y en_revision. El enlace entre revisión anterior y nueva se reconstruye por oferta, numeración consecutiva y comando de relevo. El servidor valida que exista una única sucesora en el commit.

## Condiciones de aceptación de S6

Los invariantes usan los campos existentes de comando, actividad, revision y preparacion. No se crea una nueva tabla. Se debe probar la migración de restricciones sobre datos sintéticos.

## Campos por tabla

### Tablas de E01

#### agencia

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| version | bigint | No |  | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| slug | text | No |  | Segmento web estable, único y normalizado. |
| nombre | text | No |  | Marca visible. |
| contacto | text | No |  | Canal institucional de prueba de la agencia. No representa un comprador. |
| estado | text | No |  | activa o suspendida. |
| motivo_estado | text | Sí |  | Justificación interna del último cambio. |
| zona_horaria | text | No |  | Zona IANA para informes. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### persona

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| emisor | text | No |  | Emisor verificado de Clerk. |
| sujeto | text | No |  | Identificador textual de Clerk. |
| nombre | text | No |  | Nombre interno. |
| legado_id | uuid | Sí |  | Referencia anterior para conciliar migración. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### invitacion

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| version | bigint | No |  | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| destino | text | No |  | Correo restringido para la invitación. |
| referencia_prueba | text | No |  | Referencia privada del comprobante de un uso. |
| perfil | text | No |  | responsable, operador o soporte. |
| vence_en | timestamptz | No |  | Fin de la vigencia. |
| estado | text | No |  | pendiente, aceptada, vencida o cancelada. |
| motivo_cancelacion | text | Sí |  | Causa de anulación. |
| aceptada_por | uuid | Sí | FK | Identidad que aceptó. |
| emitida_por | uuid | No | FK | Actor de alta. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### membresia

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| version | bigint | No |  | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| persona_id | uuid | No | FK | Identidad verificada. |
| perfil | text | No |  | responsable, operador o soporte. |
| estado | text | No |  | pendiente, activa, suspendida o revocada. |
| invitacion_id | uuid | Sí | FK | Origen aceptado. Nulo sólo en alta inicial autorizada. |
| cambio_en | timestamptz | No |  | Última modificación. |
| cambio_por | uuid | No | FK | Autor de la decisión. |
| motivo | text | Sí |  | Justificación interna del cambio. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

### Tablas de E02

#### inmueble

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| tipo | text | No |  | campo, lote, loteo, casa, departamento o local. |
| codigo | text | No |  | Código privado persistente. |
| conjunto_id | uuid | Sí | FK | Conjunto superior para un lote simple. |
| numero_lote | text | Sí |  | Identificador dentro del conjunto. |
| fuente | text | No |  | Referencia privada de procedencia. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### oferta

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| version | bigint | No |  | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| inmueble_id | uuid | No | FK | Bien que se negocia. |
| referencia | text | No |  | Identificador de ruta de 1 a 40 caracteres. |
| operacion | text | No |  | venta o alquiler, inmutable. |
| visibilidad | text | No |  | borrador, publicada, oculta o retirada. |
| disponibilidad | text | No |  | disponible, reservada, vendida o alquilada. |
| revision_publica_id | uuid | Sí | FK | Última versión aprobada, aun si se ocultó. |
| version_comercial | bigint | No |  | Contador de vigencia comercial. Una edición privada sin impacto público lo conserva. |
| origen_id | uuid | Sí | FK | Oferta anterior en una reoferta. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### revision

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| oferta_id | uuid | No | FK | Propietaria de la versión. |
| numero | integer | No |  | Secuencia editorial ascendente. |
| estado | text | No |  | borrador, en_revision, aprobada, rechazada, sustituida o reemplazada. Reemplazada es terminal y no ocupa el índice de trabajo. |
| autor_id | uuid | No | FK | Quien preparó la versión. |
| titulo | text | Sí |  | 1 a 80 caracteres al publicar. |
| zona | text | Sí |  | Zona comercial normalizada de 1 a 80 caracteres. |
| descripcion | text | Sí |  | Texto público de hasta 2000 caracteres. |
| precio_tipo | text | No |  | pendiente, consultar o informado. |
| importe | numeric(18,2) | Sí |  | Importe de la base elegida. |
| moneda | text | Sí |  | USD o ARS propuestos. |
| base | text | Sí |  | total o ha. En una casa, ha sólo se conserva en borrador y bloquea difusión bajo D04. |
| ofrecida_m2 | numeric(18,4) | Sí |  | Superficie comercial confirmada. Se exige para difundir campos y lotes individuales. Admite nulo en borrador. |
| terreno_m2 | numeric(18,4) | Sí |  | Terreno separado de la superficie cubierta. En casa es opcional. |
| cubierta_m2 | numeric(18,4) | Sí |  | Superficie cubierta. Obligatoria en una casa al solicitar aprobación. Admite nulo en borrador. |
| financiacion | text | Sí |  | Texto autorizado de hasta 200 caracteres. |
| destacados | jsonb | Sí |  | Lista ordenada de hasta 12 textos. |
| pendientes | jsonb | No |  | Lista de campos aún sin confirmar. |
| motivo | text | Sí |  | Motivo privado obligatorio y significativo al reemplazar un borrador. Conservarlo en la revisión anterior. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### autorizacion

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| revision_id | uuid | No | FK | Alcance exacto. |
| decision | text | No |  | autorizada o bloqueada. |
| evidencia | text | No |  | Folio privado de difusión con contenido significativo. No sustituye permiso_precision. |
| confirmada_en | timestamptz | No |  | Fecha de verificación. |
| responsable_id | uuid | No | FK | Responsable local. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### publicacion

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| oferta_id | uuid | No | FK | Oferta afectada. |
| revision_id | uuid | No | FK | Referencia obligatoria en un evento editorial. Descarte previo a la primera revisión sólo genera comando y actividad. |
| accion | text | No |  | enviar, rechazar, publicar, ocultar, proteger_ubicacion, mostrar o retirar. |
| actor_id | uuid | No | FK | Autor de la acción. |
| motivo | text | Sí |  | Justificación del rechazo o baja. |
| version_resultado | bigint | No |  | Versión de oferta tras el cambio. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

### Tablas de E03

#### ubicacion

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| revision_id | uuid | No | FK | Contenido al que pertenece. |
| precision | text | No |  | exacta, cercania, paraje, zona o partido. |
| punto_privado | geometry(Point,4326) | Sí |  | Referencia interna del inmueble. |
| punto_publico | geometry(Point,4326) | Sí |  | Representación apta para difusión. |
| entrada | geometry(Point,4326) | Sí |  | Punto de llegada real. |
| entrada_confirmada_por | uuid | Sí | FK | Persona que verificó el acceso. |
| entrada_confirmada_en | timestamptz | Sí |  | Fecha de comprobación. |
| permitir_llegada | boolean | No |  | Navegación autorizada por R. No otorga precisión exacta. |
| contorno | geometry(MultiPolygon,4326) | Sí |  | Geometría privada en coordenadas reales. |
| fuente | text | Sí |  | manual o arba. |
| validado_por | uuid | Sí | FK | Revisor de parcela. |
| area_calculada_m2 | numeric(18,4) | Sí |  | Medición técnica, nunca comercial. |
| fraccion_confirmada | boolean | No |  | La fracción del lote individual requiere confirmación expresa. Un plano por sí solo no confirma. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### permiso_precision

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Agencia propietaria del permiso. |
| revision_id | uuid | No | PK FK | Una única constancia por revisión. Sin herencia al copiar. |
| entrada | geometry(Point,4326) | No |  | Punto autorizado exacto y privado. Comparar coordenadas sin redondeo. |
| evidencia | text | No |  | Folio de la fuente externa comprobada por R. Nunca difundir. |
| responsable_id | uuid | No | FK | Responsable activo de la agencia que verificó la constancia. |
| registrada_en | timestamptz | No |  | Instante de alta por el servidor en OP-P. |
| desde | timestamptz | No |  | Inicio inclusivo de vigencia. |
| hasta | timestamptz | No |  | Fin exclusivo, posterior a desde. Nunca prorrogar automáticamente. |
| revocada_en | timestamptz | Sí |  | Instante de baja terminal. Nulo mientras no se revoque. |
| revocada_por | uuid | Sí | FK | R local que revoca. Obligatorio al registrar la baja. |
| motivo_revocacion | text | Sí |  | Motivo privado obligatorio y significativo al revocar. |

### Tablas de E04

#### preparacion

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| version | bigint | No |  | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| oferta_id | uuid | No | FK | Enlace seleccionado. |
| revision_id | uuid | No | FK | Versión mostrada al vendedor. |
| version_oferta | bigint | No |  | Copia de oferta.version_comercial al preparar. Conservar además revision_id y versión propia. |
| actor_id | uuid | No | FK | Usuario que prepara. |
| vence_en | timestamptz | No |  | Límite para revalidación. |
| estado | text | No |  | preparada, habilitada, caducada o cancelada. Habilitada puede caducar. La lectura proyecta el vencimiento sin modificar el registro. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

### Tablas de E05

#### reserva

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| oferta_id | uuid | No | FK | Oferta bloqueada. |
| responsable_id | uuid | No | FK | Actor de la reserva. |
| estado | text | No |  | activa, liberada o consumida. |
| final_en | timestamptz | Sí |  | Fecha de resolución. |
| final_por | uuid | Sí | FK | Actor que resolvió. |
| motivo | text | Sí |  | Referencia interna de liberación. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### cierre

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| version | bigint | No |  | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| oferta_id | uuid | No | FK | Negocio terminado. |
| reserva_id | uuid | Sí | FK | Reserva consumida si existía. Nulo para cierre directo documentado sin reserva artificial. |
| tipo | text | No |  | venta o alquiler compatible. |
| fecha | timestamptz | No |  | Fecha efectiva del negocio. |
| actor_id | uuid | No | FK | Responsable que confirma. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### importe_cierre

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| cierre_id | uuid | No | FK | Venta asociada. |
| numero | integer | No |  | Orden de la corrección. |
| importe | numeric(18,2) | No |  | Monto exacto positivo en USD. |
| moneda | text | No |  | USD para el piloto. |
| actor_id | uuid | No | FK | Responsable autorizado. |
| motivo | text | No |  | Carga inicial o motivo documentado de corrección. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

### Tablas de E07

#### archivo

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| revision_origen_id | uuid | No | FK | Revisión de trabajo de origen, obligatoria e inmutable. Misma agencia. Reutilización sólo por la misma oferta. |
| version | bigint | No |  | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| clave | text | No |  | Referencia interna de almacenamiento. |
| tipo | text | No |  | MIME verificado. Únicamente image/jpeg o image/png. |
| bytes | bigint | No |  | Tamaño positivo. |
| estado | text | No |  | pendiente, listo, autorizado, revocado o fallido. |
| copia | text | Sí |  | Clave de copia depurada. |
| derecho | text | Sí |  | Evidencia de autorización. |
| actor_id | uuid | No | FK | Último responsable. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

#### foto_revision

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| revision_id | uuid | No | FK | Revisión de destino de la asociación. Puede diferir de archivo.revision_origen_id dentro de la misma oferta y agencia. |
| archivo_id | uuid | No | FK | Imagen autorizada. |
| posicion | integer | No |  | De 1 a 30. El primer lugar es la portada. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

### Tablas de E08

#### actividad

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| comando_id | uuid | No | FK | Origen del cambio confirmado. |
| secuencia | integer | No |  | Posición dentro del resultado. |
| tipo | text | No |  | Hecho vinculado al comando. revision_reemplazada identifica el relevo de borrador. oferta_descartada identifica el descarte. La preparación no acredita envío. |
| recurso | text | No |  | Clase del objeto. |
| recurso_id | uuid | No |  | Identificador dentro de la agencia. |
| actor_id | uuid | Sí | FK | Responsable si pertenece a esa agencia. |
| ocurrido_en | timestamptz | No |  | Momento del hecho. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |

### Tablas de ET

#### comando

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| persona_id | uuid | No | FK | Autor autenticado. |
| clave | uuid | No |  | Clave del cliente. Con agencia_id y persona_id identifica la intención y el respaldo OP-D. |
| operacion | text | No |  | Identificador literal de una de 25 mutaciones HTTP conciliables o de OP_P_ALTA u OP_P_BAJA para uso interno. |
| firma | text | No |  | Identidad de operación, destino, versión e intención validada. Incluir ruta HTTP o destino interno de OP-P. |
| estado | text | No |  | pendiente, confirmado o rechazado. |
| recurso_id | uuid | Sí |  | En E02_12 y E02_13 identificar oferta. En E05_02 reserva y en E04_04 preparación. En OP-P identificar permiso. |
| codigo | integer | Sí |  | Al confirmar E02_12, E02_13 o E05_02 exigir 200. En E04_04 exigir 201. OP-P registra confirmación interna sin código HTTP. |
| version_resultado | bigint | Sí |  | Al confirmar E02_12, E02_13, E05_02 u OP-P exigir versión resultante de oferta. En E04_04 versión inicial de preparación. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |
| politicas | jsonb | Sí |  | Sólo la decisión activa RN08 cuando corresponde, con versión y motivo. Sin hechos privados ni ejecuciones en sombra. |

#### trabajo

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| comando_id | uuid | No | FK | Operación que generó la tarea. |
| tipo | text | No |  | Únicamente preparar_copia. No generar tareas de CRM, portales o planilla. |
| recurso_id | uuid | No |  | Archivo de la misma agencia verificado por el trabajador. No aceptar otros tipos de recurso. |
| estado | text | No |  | pendiente, procesando, completo o revision. |
| intentos | integer | No |  | Número de concesión creciente. Inicia en cero y aumenta en cada adquisición, incluso tras una expiración. |
| tope | integer | No |  | Límite de intentos. Inicia en cinco. Reintentar a mano lo amplía, sin reiniciar intentos. |
| disponible_en | timestamptz | No |  | Fecha del próximo intento o vencimiento de la concesión si está procesando. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |
