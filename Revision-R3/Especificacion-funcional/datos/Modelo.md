# Modelo PostgreSQL y PostGIS

[Índice](../LEEME.md) · [Contratos](../api/openapi.json) · [Diccionario de datos](../datos/Modelo.md) · [Matriz de permisos](../api/Permisos-y-operaciones.csv)

El modelo incluye 28 tablas, 301 atributos y 81 claves foráneas. El esquema visual resume relaciones de negocio. El inventario completo está en [Relaciones.csv](Relaciones.csv). El [DBML](Modelo-Coevo.dbml) es declarativo. No se ejecutó una migración.

[Abrir diagrama vectorial](../diagramas/Relaciones.svg) · [Fuente editable](../diagramas/Relaciones.mmd)

```mermaid
erDiagram
    agencia ||--o{ membresia : habilita
    persona ||--o{ membresia : recibe
    agencia ||--o{ inmueble : gestiona
    inmueble ||--o{ oferta : origina
    oferta ||--o{ revision : versiona
    revision ||--o| ubicacion : localiza
    revision ||--o{ foto_revision : ordena
    archivo ||--o{ foto_revision : participa
    oferta ||--o{ reserva : registra
    oferta ||--o| cierre : finaliza
    cierre ||--o{ importe_cierre : documenta
    oferta ||--o{ anuncio : difunde
    anuncio ||--o{ verificacion : comprueba
    contacto ||--o{ pedido : solicita
    pedido ||--o{ aviso : recibe
    oferta ||--o{ aviso : motiva
    comando ||--o{ actividad : identifica
    comando ||--o{ trabajo : difiere
```

## Registro mínimo de decisiones de ZEN

La agencia se hereda de la clave compuesta. Se proponen dos atributos JSONB internos, sin nuevas relaciones. El contrato es un arreglo de objetos con modelo, lote, versión, huella SHA-256 del archivo, decisión y motivo enumerado. Admitir una entrada por modelo. Validar estructura, tipos y catálogo en la API y limitar los modelos permitidos en la base. Prohibir entradas completas, textos libres, coordenadas, teléfonos, tokens e importes.

- **comando.politicas** conserva las decisiones activas del resultado definitivo junto con el estado del comando. Un reintento confirmado no las sustituye. Un fallo técnico transitorio no se guarda como rechazo definitivo.
- **aviso.politicas_origen** conserva la pareja RN31 y RN33 al insertar el pendiente. Permitir nulo en históricos. Sólo crear un pendiente con RN31 COINCIDE y RN33 PROPONER o REVISAR. El resultado de la revisión humana se conserva por separado. Una reevaluación al marcar queda en comando, sin reescribir el origen.
- **Lecturas y ensayos** sólo emiten contadores técnicos y códigos acotados. Ninguna escritura en tablas de negocio. Aplicar la retención acordada en D06 y los permisos existentes. Las columnas no se exponen a la web.
- **Migración propuesta** añadir ambos campos anulables, desplegar primero lectores compatibles y luego escritores. No fabricar evidencia histórica. Probar restricciones en una copia y conservar las columnas al revertir el lote. Un aviso antiguo sin pruebas de origen exige comprobación previa a cualquier marca.

## R3 · Acceso a datos y ejecución diferida

- **Ficha.** Aprovechar la unicidad existente de oferta por agencia y referencia. El índice compuesto de listado se propone para otra ruta de acceso. Revisar selectividad y planes antes de introducir índices redundantes.
- **Espacio.** Índice GiST en ubicacion.punto_publico para el mapa. Consultar en SRID 4326 y validar la ventana antes de buscar. El índice espacial se documenta en la nota de DBML. El contorno privado queda fuera del recorrido público. Verificar con EXPLAIN (ANALYZE, BUFFERS) en una copia sintética.
- **Trabajo.** Una sola tabla de entregas diferidas. Confirmar negocio, comando, actividad y tarea en una transacción. Mantener la restricción única por agencia, comando, tipo y recurso. El índice (estado, disponible_en, agencia_id, id) apoya la adquisición de pendientes y procesando vencidos con un desempate estable. Aplicar cupos justos por clase y agencia.
- **Concesión.** Al insertar, intentos es cero. Reclamar un trabajo elegible en una transacción corta con bloqueo de fila y SKIP LOCKED. Incrementar intentos en cada adquisición. Entregar al trabajador el nuevo valor y el vencimiento. No hacer llamadas externas con ese bloqueo abierto. Aceptar renovación o confirmación sólo si coinciden agencia, ID, estado procesando, intento y plazo vigente. Una actualización sin filas válidas exige conciliación. No reiniciar el contador al reencolar.
- **Efectos.** Enviar a revision al agotar reintentos o si hay efecto externo incierto. Un trabajo preparar_carga valida y concilia un lote recibido, sin aplicar altas automáticamente. El recurso es lote_carga.id y la clave de origen evita duplicar efectos. Una tarea preparar_copia termina antes de habilitar la revisión de la imagen. Antes de pasar a producción probar la compatibilidad de los consumidores con el nuevo tipo de tarea.
- **Extensión condicionada.** El piloto no utiliza Redis para la lectura pública. Sólo si D16 elige la caché de mapa, diseñar un contador persistido de generación por agencia y una época de restauración. Actualizar la generación en la misma transacción que altera visibilidad, precio, orden, disponibilidad o geografía pública. No reutilizar agencia.version como sustituto sin garantizar esa cobertura. Esta extensión todavía no está en el DBML base.

## Criterios físicos

**Modelo físico propuesto.** El archivo DBML describe el diseño y se complementa con este diccionario. Tipos de PostgreSQL y PostGIS. Los nombres de columnas y las restricciones entre entidades son propuestas. El modelo no es un script de instalación. Las referencias usan RESTRICT y las bajas del negocio preservan historia.

**Identificadores y relaciones.** UUID opacos para identificadores intercambiados entre servicios. agencia y persona son globales. Los demás registros incluyen agencia_id en su clave primaria. Una FK opcional usa MATCH SIMPLE. Exigir que toda clave informada pertenezca a su padre y a la misma agencia. Los vínculos entre oferta y revisión se resuelven insertando primero la oferta con referencia de revisión nula.

**Valores y dominio.** Recortar y validar texto. Los valores enumerados requieren CHECK o catálogo. Claves positivas de versión y contadores no negativos. Las columnas opcionales usan NULL sin equivaler a cero. Fechas de hechos en timestamptz. El servicio genera UUID, hora de alta y valores iniciales de cada alta.

**Controles entre filas.** Las reglas entre filas exigen una operación transaccional y revalidación al confirmar. No confiar en un CHECK para preservar el último responsable, concordancia de reserva y disponibilidad, versiones o estado de fotos. Serializar cambios sobre la raíz pertinente y comprobar las restricciones únicas como respaldo.

**Índices y medición.** Cubrir claves foráneas con índices por sus columnas en orden cuando la PK o un índice existente no las cubra ya. Usar B-tree por agencia y criterios de filtrado. Medir distribución y planes antes de extender índices o particionar. Las claves de búsqueda y la paginación deben evitar leer toda la cartera.

**Operaciones simultáneas.** Orden común para operaciones que combinan recursos. Resolver agencia, vínculo, inmueble y oferta, después revisión o reserva y los demás dependientes en orden de ID. La transición, el evento de actividad y el trabajo diferido se confirman juntos. Al reintentar trabajos, comprobar estado vigente y unicidad de efectos.

## Índices únicos parciales

| Tabla | Definición propuesta | Motivo |
| --- | --- | --- |
| invitacion | UNIQUE (agencia_id, lower(destino)) WHERE estado = 'pendiente' | Caducar antes de reenviar. |
| membresia | UNIQUE (agencia_id, persona_id) WHERE estado <> 'revocada' | Admitir histórico de vínculos revocados. |
| oferta | UNIQUE (agencia_id, inmueble_id) WHERE disponibilidad IN ('disponible','reservada') AND visibilidad <> 'retirada' | Propuesta conservadora D05. Bloquea venta y alquiler simultáneos. |
| revision | UNIQUE (agencia_id, oferta_id) WHERE estado IN ('borrador','en_revision') | Un solo trabajo editorial por oferta. |
| revision | UNIQUE (agencia_id, oferta_id) WHERE estado = 'aprobada' | Marcar sustituida antes de promover la nueva, en la misma transacción. |
| reserva | UNIQUE (agencia_id, oferta_id) WHERE estado = 'activa' | El segundo intento debe recibir conflicto o precondición fallida. |

## Superficie, moneda y geografía

**Coordenadas y lectura pública.** Usar geometry(Point,4326) en dos dimensiones. El orden GeoJSON es longitud y latitud. Validar de -180 a 180 y de -90 a 90. Al filtrar por ventana comparar únicamente punto_publico. Rechazar ventanas invertidas y el cruce de antimeridiano en esta versión. Para ubicación aproximada elegir otro punto independiente y autorizado.

**Parcela.** Guardar geometry(MultiPolygon,4326) y validar con ST_IsValid, no vacía, sin duplicar componentes, anillos cerrados con cuatro posiciones como mínimo, huecos y solapamientos controlados. ST_IsValid verifica validez bidimensional, no certifica propiedad ni aptitud catastral. Rechazar el dato dudoso para revisión humana.

**Cálculo y búsqueda.** Para medir el polígono válido usar ST_Area sobre geography en m². Para la ventana del mapa usar ST_Intersects sobre la geometría pública y una envolvente 4326, con GiST. La consulta del mapa no debe deducir ubicación privada a partir de la forma interna.

**Presupuesto.** Para base ha, total exacto igual a importe por ofrecida_m2 dividido por 10.000. Para base total, calcular el precio por hectárea sólo con superficie comercial positiva confirmada. Comparar con decimales exactos antes de redondear para exhibición. Si existen dos topes exigir ambos. Separar monedas y tipos de superficie.

**Valores y pendientes.** Usar importes positivos con dos decimales y áreas positivas con cuatro en la API. El frontend convierte 12.500,00 en 12500.00 tras confirmación. Rechazar desborde, precisión excesiva o ambigüedad antes de escribir. Precio pendiente exige importes, moneda y base ausentes y bloquea publicación. Consultar se elige expresamente.

**Ejemplo reproducible.** Con 500.000 m² y USD 2.000 por ha el inmueble vale USD 100.000. Entra con máximo total de USD 100.000 y máximo unitario de USD 2.000. No entra con USD 5.000 totales. Con superficie desconocida no inferir total. La consulta con ambos máximos lo separa para revisión.

## Límites de transacción y controles críticos

**Confirmar una publicación.** Bloquear oferta, validar revisión propia, versión, archivos, geografía, autorización y rol actual. Marcar sustituida la aprobada anterior, fijar la nueva y cambiar el puntero. Si estaba oculta, conservar oculta. Crear evento y efectos diferidos. La visibilidad final prevalece sobre los mensajes en cola.

**Mover la disponibilidad.** Bloquear la oferta y luego la reserva afectada. Sólo reservar desde disponible y publicada. Para cerrar, exigir oferta previamente aprobada y no retirada. No cerrar sobre una revisión abierta sin resolverla. Si se autoriza cierre directo, no inventar reserva. La venta crea como máximo un cierre, incluso con dos comandos concurrentes.

**Avisos y comercialización.** Las lecturas de catálogo, detalle y preparación vuelven a aplicar la misma política en la fuente autoritativa. No depender de que haya terminado un proceso de fondo. Si una rebaja, reingreso o retiro modifica la elegibilidad, revisar versión de cada aviso y de cada canal. Nunca enviar mensajes automáticamente.

**Vinculación de una carga.** Distinguir reintento de la misma petición, repetición del mismo lote y nueva entrega con una fila ya conocida. Controlar la primera por clave de operación, la segunda por origen y huella y la tercera por origen y clave del pedido. Un resultado incierto no se vuelve a aplicar a ciegas.

**Concurrencia de adjuntos.** Al revocar una foto, bloquear toda nueva lectura del archivo aunque la edición de una ficha siga abierta. El orden de portada le corresponde a foto_revision. Si la copia pierde derechos, la representación omite ese material y deshabilita toda pieza dependiente.

**Decisiones técnicas abiertas.** Definir vencimiento de invitaciones y respuestas, límites de bytes, cuotas, política de retención, autoridad que concede P y plazos de reintento. Antes de migrar medir carga y acordar la eliminación o conservación de contactos y objetos. El tope de 250 filas por carga y las monedas USD y ARS son propuestas para ensayo.

## E01 | Agencias, usuarios y permisos

### agencia

Inmobiliaria y punto de entrada público.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| slug | text | No | — | Segmento web estable, único y normalizado. |
| nombre | text | No | — | Marca visible. |
| contacto | text | No | — | Canal comercial público autorizado. |
| estado | text | No | — | activa o suspendida. |
| motivo_estado | text | Sí | — | Justificación interna del último cambio. |
| zona_horaria | text | No | — | Zona IANA para informes. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (id) · **Claves únicas** (slug)

Suspender cierra el panel de agencia y los canales públicos. Mantener slug reservado.

### persona

Identidad interna e independiente del proveedor.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| emisor | text | No | — | Emisor verificado de Clerk. |
| sujeto | text | No | — | Identificador textual de Clerk. |
| nombre | text | No | — | Nombre interno. |
| legado_id | uuid | Sí | — | Referencia anterior para conciliar migración. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (id) · **Claves únicas** (emisor, sujeto), (legado_id)

No unir por correo. Un identificador legado no nulo sólo se vincula una vez.

### invitacion

Solicitud de incorporación sin acceso efectivo.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| destino | text | No | — | Correo restringido para la invitación. |
| referencia_prueba | text | No | — | Referencia privada del comprobante de un uso. |
| perfil | text | No | — | responsable, operador o soporte. |
| vence_en | timestamptz | No | — | Fin de la vigencia. |
| estado | text | No | — | pendiente, aceptada, vencida o cancelada. |
| motivo_cancelacion | text | Sí | — | Causa de anulación. |
| aceptada_por | uuid | Sí | persona | Identidad que aceptó. |
| emitida_por | uuid | No | persona | Actor de alta. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** —

Una invitación vigente por destino normalizado y agencia. Aceptar exige vínculo comprobado con la invitación y no activa la membresía.

**Índices de consulta propuestos** (agencia_id, estado, vence_en)

Índice parcial propuesto `UNIQUE (agencia_id, lower(destino)) WHERE estado = 'pendiente'`. Caducar antes de reenviar.

### membresia

Permiso local de una persona en una agencia.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| persona_id | uuid | No | persona | Identidad verificada. |
| perfil | text | No | — | responsable, operador o soporte. |
| estado | text | No | — | pendiente, activa, suspendida o revocada. |
| invitacion_id | uuid | Sí | invitacion | Origen aceptado. Nulo sólo en alta inicial autorizada. |
| cambio_en | timestamptz | No | — | Última modificación. |
| cambio_por | uuid | No | persona | Autor de la decisión. |
| motivo | text | Sí | — | Justificación interna del cambio. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, invitacion_id)

Índice único parcial por agencia y persona mientras estado distinto de revocada. Evitar perder al último responsable activo. Reactivar sólo suspendidas.

**Índices de consulta propuestos** (persona_id, estado, agencia_id)

Índice parcial propuesto `UNIQUE (agencia_id, persona_id) WHERE estado <> 'revocada'`. Admitir histórico de vínculos revocados.

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| invitacion.agencia_id | agencia.id | RESTRICT |
| invitacion.aceptada_por | persona.id | RESTRICT |
| invitacion.emitida_por | persona.id | RESTRICT |
| membresia.agencia_id | agencia.id | RESTRICT |
| membresia.persona_id | persona.id | RESTRICT |
| membresia.(agencia_id, invitacion_id) | invitacion.(agencia_id, id) | RESTRICT |
| membresia.cambio_por | persona.id | RESTRICT |

## E02 | Inventario y publicación

### inmueble

Activo físico independiente del negocio comercial.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| tipo | text | No | — | campo, lote, loteo, casa, departamento o local. |
| codigo | text | No | — | Código privado persistente. |
| conjunto_id | uuid | Sí | inmueble | Conjunto superior para un lote simple. |
| numero_lote | text | Sí | — | Identificador dentro del conjunto. |
| fuente | text | No | — | Referencia privada de procedencia. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, codigo), (agencia_id, conjunto_id, numero_lote)

Tipo y código estables durante el MVP. Conjunto y número viajan juntos. Padre de tipo loteo y sin ciclos. No crear stock a partir de la foto.

### oferta

Negocio sobre un inmueble con referencia pública propia.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| inmueble_id | uuid | No | inmueble | Bien que se negocia. |
| referencia | text | No | — | Identificador de ruta de 1 a 40 caracteres. |
| operacion | text | No | — | venta o alquiler, inmutable. |
| visibilidad | text | No | — | borrador, publicada, oculta o retirada. |
| disponibilidad | text | No | — | disponible, reservada, vendida o alquilada. |
| revision_publica_id | uuid | Sí | revision | Última versión aprobada, aun si se ocultó. |
| version_comercial | bigint | No | — | Contador de cambios relevantes para avisos. |
| origen_id | uuid | Sí | oferta | Oferta anterior en una reoferta. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, referencia), (agencia_id, id, inmueble_id)

Referencia única incluso tras retiro. Verificar revisión pública propia. Índice único parcial por inmueble para una sola oferta abierta en piloto. Cierre compatible con la operación.

**Índices de consulta propuestos** (agencia_id, visibilidad, disponibilidad, referencia)

Índice parcial propuesto `UNIQUE (agencia_id, inmueble_id) WHERE disponibilidad IN ('disponible','reservada') AND visibilidad <> 'retirada'`. Propuesta conservadora D05. Bloquea venta y alquiler simultáneos.

### revision

Contenido completo de una propuesta editorial.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| oferta_id | uuid | No | oferta | Propietaria de la versión. |
| numero | integer | No | — | Secuencia editorial ascendente. |
| estado | text | No | — | borrador, en_revision, aprobada, rechazada o sustituida. |
| autor_id | uuid | No | membresia | Quien preparó la versión. |
| titulo | text | Sí | — | 1 a 80 caracteres al publicar. |
| zona | text | Sí | — | Zona comercial normalizada de 1 a 80 caracteres. |
| descripcion | text | Sí | — | Texto público de hasta 2000 caracteres. |
| precio_tipo | text | No | — | pendiente, consultar o informado. |
| importe | numeric(18,2) | Sí | — | Importe de la base elegida. |
| moneda | text | Sí | — | USD o ARS propuestos. |
| base | text | Sí | — | total o ha. |
| ofrecida_m2 | numeric(18,4) | Sí | — | Superficie comercial confirmada. |
| terreno_m2 | numeric(18,4) | Sí | — | Área del terreno. |
| cubierta_m2 | numeric(18,4) | Sí | — | Área construida. |
| financiacion | text | Sí | — | Texto autorizado de hasta 200 caracteres. |
| destacados | jsonb | Sí | — | Lista ordenada de hasta 12 textos. |
| pendientes | jsonb | No | — | Lista de campos aún sin confirmar. |
| texto_origen | text | Sí | — | Texto privado opcional. |
| motivo | text | Sí | — | Observación de revisión. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, oferta_id, numero), (agencia_id, oferta_id, id)

Índice único parcial por agencia y oferta para estados borrador y en_revision. Otra unicidad parcial para aprobada. Tras enviar sólo cambia por decisión. La publicación exige lista de pendientes vacía.

**Índices de consulta propuestos** (agencia_id, zona, moneda, importe)

Índice parcial propuesto `UNIQUE (agencia_id, oferta_id) WHERE estado IN ('borrador','en_revision')`. Un solo trabajo editorial por oferta.

Índice parcial propuesto `UNIQUE (agencia_id, oferta_id) WHERE estado = 'aprobada'`. Marcar sustituida antes de promover la nueva, en la misma transacción.

### autorizacion

Comprobación de vigencia y difusión por referencia y revisión.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| revision_id | uuid | No | revision | Alcance exacto. |
| decision | text | No | — | autorizada o bloqueada. |
| evidencia | text | No | — | Referencia privada de la fuente y permiso. |
| confirmada_en | timestamptz | No | — | Fecha de verificación. |
| responsable_id | uuid | No | membresia | Responsable local. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, revision_id)

Sin confirmación positiva no se publica. Un bloqueo exige nueva revisión para corregirse.

### publicacion

Historial editorial de aprobaciones, cambios de visibilidad y rechazos.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| oferta_id | uuid | No | oferta | Oferta afectada. |
| revision_id | uuid | No | revision | Versión evaluada. |
| accion | text | No | — | enviar, rechazar, publicar, ocultar, mostrar o retirar. |
| actor_id | uuid | No | membresia | Autor de la acción. |
| motivo | text | Sí | — | Justificación del rechazo o baja. |
| version_resultado | bigint | No | — | Versión de oferta tras el cambio. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, oferta_id, version_resultado)

Referencia compuesta a la revisión de esa oferta. Mantener eventos previos. No contiene el precio de cierre.

**Índices de consulta propuestos** (agencia_id, oferta_id, creado_en)

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| inmueble.agencia_id | agencia.id | RESTRICT |
| inmueble.(agencia_id, conjunto_id) | inmueble.(agencia_id, id) | RESTRICT |
| oferta.agencia_id | agencia.id | RESTRICT |
| oferta.(agencia_id, inmueble_id) | inmueble.(agencia_id, id) | RESTRICT |
| oferta.(agencia_id, origen_id) | oferta.(agencia_id, id) | RESTRICT |
| revision.agencia_id | agencia.id | RESTRICT |
| revision.(agencia_id, oferta_id) | oferta.(agencia_id, id) | RESTRICT |
| revision.(agencia_id, autor_id) | membresia.(agencia_id, id) | RESTRICT |
| autorizacion.agencia_id | agencia.id | RESTRICT |
| autorizacion.(agencia_id, revision_id) | revision.(agencia_id, id) | RESTRICT |
| autorizacion.(agencia_id, responsable_id) | membresia.(agencia_id, id) | RESTRICT |
| publicacion.agencia_id | agencia.id | RESTRICT |
| publicacion.(agencia_id, oferta_id) | oferta.(agencia_id, id) | RESTRICT |
| publicacion.(agencia_id, actor_id) | membresia.(agencia_id, id) | RESTRICT |
| oferta.(agencia_id, id, revision_publica_id) | revision.(agencia_id, oferta_id, id) | RESTRICT |
| publicacion.(agencia_id, oferta_id, revision_id) | revision.(agencia_id, oferta_id, id) | RESTRICT |

## E05 | Disponibilidad y operaciones

### reserva

Bloqueo comercial sobre una oferta, sin cobrar señas.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| oferta_id | uuid | No | oferta | Oferta bloqueada. |
| responsable_id | uuid | No | membresia | Actor de la reserva. |
| estado | text | No | — | activa, liberada o consumida. |
| final_en | timestamptz | Sí | — | Fecha de resolución. |
| final_por | uuid | Sí | membresia | Actor que resolvió. |
| motivo | text | Sí | — | Referencia interna de liberación. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, oferta_id, id)

Índice único parcial para reserva activa por oferta. Estado final exige fecha y autor. No vence automáticamente.

**Índices de consulta propuestos** (agencia_id, oferta_id, creado_en)

Índice parcial propuesto `UNIQUE (agencia_id, oferta_id) WHERE estado = 'activa'`. El segundo intento debe recibir conflicto o precondición fallida.

### cierre

Venta o alquiler definitivo, preservado al reofertar.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| oferta_id | uuid | No | oferta | Negocio terminado. |
| reserva_id | uuid | Sí | reserva | Reserva consumida cuando se cerró. |
| tipo | text | No | — | venta o alquiler compatible. |
| fecha | timestamptz | No | — | Fecha efectiva del negocio. |
| actor_id | uuid | No | membresia | Responsable que confirma. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, oferta_id), (agencia_id, reserva_id)

Un único cierre por oferta. La reserva pertenece a la oferta. Cerrar sin reserva queda sujeto a D05.

**Índices de consulta propuestos** (agencia_id, fecha, tipo)

### importe_cierre

Histórico restringido de valores de venta.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| cierre_id | uuid | No | cierre | Venta asociada. |
| numero | integer | No | — | Orden de la corrección. |
| importe | numeric(18,2) | No | — | Monto exacto positivo en USD. |
| moneda | text | No | — | USD para el piloto. |
| actor_id | uuid | No | membresia | Responsable autorizado. |
| motivo | text | No | — | Carga inicial o motivo documentado de corrección. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, cierre_id, numero)

Sólo ventas. Importe inferior a 1.000.000.000 USD. Gana el número más alto. Sin fila significa pendiente, nunca cero.

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| reserva.agencia_id | agencia.id | RESTRICT |
| reserva.(agencia_id, oferta_id) | oferta.(agencia_id, id) | RESTRICT |
| reserva.(agencia_id, responsable_id) | membresia.(agencia_id, id) | RESTRICT |
| reserva.(agencia_id, final_por) | membresia.(agencia_id, id) | RESTRICT |
| cierre.agencia_id | agencia.id | RESTRICT |
| cierre.(agencia_id, oferta_id) | oferta.(agencia_id, id) | RESTRICT |
| cierre.(agencia_id, actor_id) | membresia.(agencia_id, id) | RESTRICT |
| importe_cierre.agencia_id | agencia.id | RESTRICT |
| importe_cierre.(agencia_id, cierre_id) | cierre.(agencia_id, id) | RESTRICT |
| importe_cierre.(agencia_id, actor_id) | membresia.(agencia_id, id) | RESTRICT |
| cierre.(agencia_id, oferta_id, reserva_id) | reserva.(agencia_id, oferta_id, id) | RESTRICT |

## E03 | Ubicación y lotes

### ubicacion

Ubicación y privacidad congeladas por revisión.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| revision_id | uuid | No | revision | Contenido al que pertenece. |
| precision | text | No | — | exacta, cercania, paraje, zona o partido. |
| punto_privado | geometry(Point,4326) | Sí | — | Referencia interna del inmueble. |
| punto_publico | geometry(Point,4326) | Sí | — | Representación apta para difusión. |
| entrada | geometry(Point,4326) | Sí | — | Punto de llegada real. |
| entrada_confirmada_por | uuid | Sí | membresia | Persona que verificó el acceso. |
| entrada_confirmada_en | timestamptz | Sí | — | Fecha de comprobación. |
| permitir_llegada | boolean | No | — | Autorización expresa para navegar. |
| contorno | geometry(MultiPolygon,4326) | Sí | — | Geometría privada en coordenadas reales. |
| fuente | text | Sí | — | manual o arba. |
| validado_por | uuid | Sí | membresia | Revisor de parcela. |
| area_calculada_m2 | numeric(18,4) | Sí | — | Medición técnica, nunca comercial. |
| fraccion_confirmada | boolean | No | — | Fracción de terreno identificada. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, revision_id)

Rechazar coordenadas inválidas, geometría vacía o inválida. Confirmación de acceso requiere punto, autor y fecha. Sólo exacta con permiso puede navegar. Zona generalizada elegida independientemente.

**Índices de consulta propuestos** GiST (punto_publico) y GiST (contorno) para consultas espaciales autorizadas

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| ubicacion.agencia_id | agencia.id | RESTRICT |
| ubicacion.(agencia_id, revision_id) | revision.(agencia_id, id) | RESTRICT |
| ubicacion.(agencia_id, entrada_confirmada_por) | membresia.(agencia_id, id) | RESTRICT |
| ubicacion.(agencia_id, validado_por) | membresia.(agencia_id, id) | RESTRICT |

## E04 | Catálogo y respuesta comercial

### preparacion

Control mínimo de una respuesta comercial temporal.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| oferta_id | uuid | No | oferta | Enlace seleccionado. |
| revision_id | uuid | No | revision | Versión mostrada al vendedor. |
| version_oferta | bigint | No | — | Versión esperada al salir. |
| actor_id | uuid | No | membresia | Usuario que prepara. |
| pedido_id | uuid | Sí | pedido | Contexto del contacto, si se usa. |
| vence_en | timestamptz | No | — | Límite para revalidación. |
| estado | text | No | — | preparada, habilitada, caducada o cancelada. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** —

Vincular revisión y oferta. No guardar texto libre ni destinatario en el historial operativo. Habilitar no prueba entrega.

**Índices de consulta propuestos** (agencia_id, actor_id, vence_en)

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| preparacion.agencia_id | agencia.id | RESTRICT |
| preparacion.(agencia_id, oferta_id) | oferta.(agencia_id, id) | RESTRICT |
| preparacion.(agencia_id, actor_id) | membresia.(agencia_id, id) | RESTRICT |
| preparacion.(agencia_id, pedido_id) | pedido.(agencia_id, id) | RESTRICT |
| preparacion.(agencia_id, oferta_id, revision_id) | revision.(agencia_id, oferta_id, id) | RESTRICT |

## E06 | Interesados y seguimiento

### contacto

Interesado privado, puede tener varios pedidos.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| nombre | text | No | — | Nombre de 1 a 80 caracteres. |
| telefono | text | Sí | — | Hasta 30 caracteres, normalización revisable. |
| origen | text | No | — | Canal de la consulta. |
| permiso | text | No | — | pendiente, autorizado o baja. |
| evidencia | text | Sí | — | Referencia del consentimiento o de la baja. |
| permiso_en | timestamptz | Sí | — | Instante de la última decisión. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** —

No fusionar por teléfono sin revisión. Autorización explícita y evidencia antes de avisar.

**Índices de consulta propuestos** (agencia_id, telefono)

### pedido

Búsqueda independiente con restricciones comerciales.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| contacto_id | uuid | No | contacto | Persona solicitante. |
| tipo | text | No | — | Tipo de inmueble solicitado. |
| operacion | text | No | — | venta o alquiler. |
| zona | text | Sí | — | Zona normalizada. |
| medida | text | No | — | ofrecida, terreno o cubierta. |
| min_m2 | numeric(18,4) | Sí | — | Superficie mínima inclusiva. |
| max_m2 | numeric(18,4) | Sí | — | Máximo inclusivo. |
| moneda | text | Sí | — | Moneda común de los topes. |
| max_total | numeric(18,2) | Sí | — | Presupuesto total. |
| max_ha | numeric(18,2) | Sí | — | Presupuesto por hectárea. |
| estado | text | No | — | activo, pausado o cerrado. |
| responsable_id | uuid | Sí | membresia | Vendedor asignado. |
| accion | text | Sí | — | Próximo paso. |
| vence_en | timestamptz | Sí | — | Fecha de la acción. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** —

Mínimo hasta máximo, límites positivos. Moneda necesaria con presupuesto. Pendientes incompletos visibles. Una baja pausa los pedidos.

**Índices de consulta propuestos** (agencia_id, estado, responsable_id, vence_en)

### aviso

Seguimiento de una versión comercial para un pedido.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| pedido_id | uuid | No | pedido | Pedido asociado. |
| oferta_id | uuid | No | oferta | Negocio candidato. |
| version_comercial | bigint | No | — | Versión comercial al evaluar. |
| estado | text | No | — | pendiente, marcado, descartado o anulado. |
| decision | text | Sí | — | Motivo de la decisión del asesor. |
| motivo | text | No | — | Criterio y novedad que disparan revisión. |
| actor_id | uuid | Sí | membresia | Quien registró la decisión. |
| decidido_en | timestamptz | Sí | — | Hora de la marca o descarte. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |
| politicas_origen | jsonb | Sí | — | Resultados RN31 y RN33 que originaron el aviso. Obligatorio para nuevos pendientes con ZEN activo. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, pedido_id, oferta_id, version_comercial)

Revalidar coincidencia, permisos y versión antes de marcar. La misma versión marcada permanece única. No registrar entrega de WhatsApp.

**Índices de consulta propuestos** (agencia_id, pedido_id, estado)

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| contacto.agencia_id | agencia.id | RESTRICT |
| pedido.agencia_id | agencia.id | RESTRICT |
| pedido.(agencia_id, contacto_id) | contacto.(agencia_id, id) | RESTRICT |
| pedido.(agencia_id, responsable_id) | membresia.(agencia_id, id) | RESTRICT |
| aviso.agencia_id | agencia.id | RESTRICT |
| aviso.(agencia_id, pedido_id) | pedido.(agencia_id, id) | RESTRICT |
| aviso.(agencia_id, oferta_id) | oferta.(agencia_id, id) | RESTRICT |
| aviso.(agencia_id, actor_id) | membresia.(agencia_id, id) | RESTRICT |

## E07 | Contenido y archivos

### archivo

Objeto original privado y copia derivada.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| clave | text | No | — | Referencia interna de almacenamiento. |
| tipo | text | No | — | MIME validado. |
| bytes | bigint | No | — | Tamaño positivo. |
| estado | text | No | — | pendiente, listo, autorizado, revocado o fallido. |
| copia | text | Sí | — | Clave de copia depurada. |
| derecho | text | Sí | — | Evidencia de autorización. |
| actor_id | uuid | No | membresia | Último responsable. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, clave)

Un archivo autorizado requiere derecho y copia depurada. Revocar prima sobre toda publicación y composición.

**Índices de consulta propuestos** (agencia_id, estado)

### foto_revision

Posición de un archivo dentro de una ficha.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| revision_id | uuid | No | revision | Revisión de origen. |
| archivo_id | uuid | No | archivo | Imagen autorizada. |
| posicion | integer | No | — | De 1 a 30. El primer lugar es la portada. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, revision_id, archivo_id), (agencia_id, revision_id, posicion)

Una foto por posición y ninguna repetida. Orden consecutivo verificado al aprobar.

### pieza

Ensayo optativo de video vertical vinculado a una revisión.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| revision_id | uuid | No | revision | Fuente editorial exacta. |
| version_oferta | bigint | No | — | Control al preparar y exportar. |
| estado | text | No | — | borrador, lista, exportada o invalidada. |
| plantilla | text | No | — | Una plantilla vertical admitida. |
| salida_id | uuid | Sí | archivo | Resultado privado de exportación. |
| autor_id | uuid | No | membresia | Editor. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** —

Usar fotos de la revisión. El retiro y la pérdida de derechos invalidan. Nunca escribir geometrías desde este proceso.

**Índices de consulta propuestos** (agencia_id, revision_id, estado)

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| archivo.agencia_id | agencia.id | RESTRICT |
| archivo.(agencia_id, actor_id) | membresia.(agencia_id, id) | RESTRICT |
| foto_revision.agencia_id | agencia.id | RESTRICT |
| foto_revision.(agencia_id, revision_id) | revision.(agencia_id, id) | RESTRICT |
| foto_revision.(agencia_id, archivo_id) | archivo.(agencia_id, id) | RESTRICT |
| pieza.agencia_id | agencia.id | RESTRICT |
| pieza.(agencia_id, revision_id) | revision.(agencia_id, id) | RESTRICT |
| pieza.(agencia_id, salida_id) | archivo.(agencia_id, id) | RESTRICT |
| pieza.(agencia_id, autor_id) | membresia.(agencia_id, id) | RESTRICT |

## E08 | Panel de control

### actividad

Hechos para la jornada vinculados al comando original.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| comando_id | uuid | No | comando | Origen del cambio confirmado. |
| secuencia | integer | No | — | Posición dentro del resultado. |
| tipo | text | No | — | Hecho de negocio, no clic de interfaz. |
| recurso | text | No | — | Clase del objeto. |
| recurso_id | uuid | No | — | Identificador dentro de la agencia. |
| actor_id | uuid | Sí | membresia | Responsable si pertenece a esa agencia. |
| ocurrido_en | timestamptz | No | — | Momento del hecho. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, comando_id, secuencia)

Referencia polimórfica validada al registrar y al navegar, sin copia del importe, teléfono ni coordenadas. Los cierres se cuentan en cierre.

**Índices de consulta propuestos** (agencia_id, ocurrido_en, id)

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| actividad.agencia_id | agencia.id | RESTRICT |
| actividad.(agencia_id, comando_id) | comando.(agencia_id, id) | RESTRICT |
| actividad.(agencia_id, actor_id) | membresia.(agencia_id, id) | RESTRICT |

## E09 | Operación asistida y portales

### anuncio

Relación de una publicación con un portal externo.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| oferta_id | uuid | No | oferta | Oferta de la agencia. |
| portal | text | No | — | Nombre normalizado del canal. |
| referencia_externa | text | No | — | Identificador de origen. |
| url | text | Sí | — | Enlace del aviso. |
| responsable_id | uuid | No | membresia | Encargado de verificación. |
| estado | text | No | — | pendiente, vigente, actualizar, retirar, incierto o baja. |
| version_objetivo | bigint | No | — | Último cambio comercial o editorial pertinente. |
| proxima_en | timestamptz | Sí | — | Siguiente control. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, portal, referencia_externa)

Sin URL verificable no acreditar baja. Cada canal conserva su situación aunque otros hayan terminado.

**Índices de consulta propuestos** (agencia_id, estado, proxima_en)

### verificacion

Evidencia de una comprobación manual de portal.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| anuncio_id | uuid | No | anuncio | Aviso comprobado. |
| actor_id | uuid | No | membresia | Encargado. |
| resultado | text | No | — | vigente, baja o incierto. |
| evidencia | text | No | — | Observación o comprobante privado. |
| version_objetivo | bigint | No | — | Cambio que se controló. |
| fecha | timestamptz | No | — | Momento observado. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** —

Un resultado de una versión antigua no resuelve un pendiente más reciente.

**Índices de consulta propuestos** (agencia_id, anuncio_id, fecha)

### lote_carga

Conciliación asistida de pedidos desde la planilla.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| version | bigint | No | — | Contador de concurrencia de este registro. Empieza en 1 y sólo aumenta. |
| origen | text | No | — | Nombre estable de fuente. |
| huella | text | No | — | Referencia de la entrega recibida. |
| estado | text | No | — | recibido, revisado, aplicado, fallido o revertido. |
| autor_id | uuid | No | membresia | Operador. |
| total | integer | No | — | Cantidad de filas de origen. |
| motivo_reversion | text | Sí | — | Causa del retroceso operativo. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, origen, huella)

Repetir la misma entrega no genera otro lote. Aplicar una vez tras revisar diferencias.

### fila_carga

Resultado de una fila y control de reversión.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| lote_id | uuid | No | lote_carga | Entrega recibida. |
| numero | integer | No | — | Orden original. |
| clave | text | No | — | Identificador externo del pedido. |
| datos | jsonb | No | — | Entrada privada mínima sujeta a retención. |
| resultado | text | No | — | alta, coincide, revisar o rechazo. |
| detalle | text | Sí | — | Causa o decisión documentada. |
| pedido_id | uuid | Sí | pedido | Pedido creado o conciliado. |
| version_aplicada | bigint | Sí | — | Versión de control para revertir. |
| contacto_creado | boolean | No | — | Indica si el alta creó además el contacto. |
| version_contacto | bigint | Sí | — | Versión inicial de contacto creado. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, lote_id, numero)

Una clave ambigua requiere revisión. Revertir sólo altas propias sin cambios ni dependientes posteriores. Resolver retención de datos según D06.

**Índices de consulta propuestos** (agencia_id, lote_id, resultado)

### origen_pedido

Identidad del registro de planilla entre cargas.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| origen | text | No | — | Fuente normalizada. |
| clave | text | No | — | Identificador persistente del pedido de origen. |
| pedido_id | uuid | No | pedido | Destino consolidado. |
| fila_id | uuid | No | fila_carga | Fila que lo vinculó. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, origen, clave), (agencia_id, fila_id)

Una única identidad por fuente, clave y agencia. Conservar la relación o su marca de reversión al repetir la carga.

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| anuncio.agencia_id | agencia.id | RESTRICT |
| anuncio.(agencia_id, oferta_id) | oferta.(agencia_id, id) | RESTRICT |
| anuncio.(agencia_id, responsable_id) | membresia.(agencia_id, id) | RESTRICT |
| verificacion.agencia_id | agencia.id | RESTRICT |
| verificacion.(agencia_id, anuncio_id) | anuncio.(agencia_id, id) | RESTRICT |
| verificacion.(agencia_id, actor_id) | membresia.(agencia_id, id) | RESTRICT |
| lote_carga.agencia_id | agencia.id | RESTRICT |
| lote_carga.(agencia_id, autor_id) | membresia.(agencia_id, id) | RESTRICT |
| fila_carga.agencia_id | agencia.id | RESTRICT |
| fila_carga.(agencia_id, lote_id) | lote_carga.(agencia_id, id) | RESTRICT |
| fila_carga.(agencia_id, pedido_id) | pedido.(agencia_id, id) | RESTRICT |
| origen_pedido.agencia_id | agencia.id | RESTRICT |
| origen_pedido.(agencia_id, pedido_id) | pedido.(agencia_id, id) | RESTRICT |
| origen_pedido.(agencia_id, fila_id) | fila_carga.(agencia_id, id) | RESTRICT |

## ET | Servicios transversales

### comando

Resultado conciliable de cada mutación.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| persona_id | uuid | No | persona | Autor autenticado. |
| clave | uuid | No | — | Clave de idempotencia del cliente. |
| operacion | text | No | — | Identificador de operación API. |
| firma | text | No | — | Identidad del contenido y ruta solicitados. |
| estado | text | No | — | pendiente, confirmado o rechazado. |
| recurso_id | uuid | Sí | — | Resultado mínimo si existe. |
| codigo | integer | Sí | — | Estado HTTP definitivo. |
| version_resultado | bigint | Sí | — | Versión confirmada. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |
| politicas | jsonb | Sí | — | Decisiones activas aplicadas al comando, con versión y motivo. Nulo si no corresponde o es histórico. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, persona_id, clave)

Comprobar permiso antes de recuperar un resultado. No almacenar cuerpos sensibles en un registro técnico. Alta inicial reservada con agencia destino asignada por el cliente de plataforma.

**Índices de consulta propuestos** (agencia_id, estado, creado_en)

### trabajo

Entrega diferida posterior a un cambio confirmado.

| Atributo | Tipo | Nulo | Destino | Significado |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | agencia | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | — | Identificador estable interno asignado por el servicio. |
| comando_id | uuid | No | comando | Operación que generó la tarea. |
| tipo | text | No | — | revisar_avisos, conciliar_portal, preparar_copia o preparar_carga. |
| recurso_id | uuid | No | — | Agregado al que se aplica. |
| estado | text | No | — | pendiente, procesando, completo o revision. |
| intentos | integer | No | — | Número de concesión creciente. Inicia en cero y aumenta en cada adquisición, incluso tras una expiración. |
| disponible_en | timestamptz | No | — | Fecha del próximo intento o vencimiento de la concesión si está procesando. |
| creado_en | timestamptz | No | — | Instante de alta asignado por el servidor. |

**PK** (agencia_id, id) · **Claves únicas** (agencia_id, comando_id, tipo, recurso_id)

Encolar al confirmar negocio en la misma transacción. Reclamar con vencimiento y consumir sin duplicar efectos. Releer versión vigente.

**Índices de consulta propuestos** (estado, disponible_en, agencia_id, id)

### Referencias salientes

| Origen | Destino | Acción de borrado |
| --- | --- | --- |
| comando.agencia_id | agencia.id | RESTRICT |
| comando.persona_id | persona.id | RESTRICT |
| trabajo.agencia_id | agencia.id | RESTRICT |
| trabajo.(agencia_id, comando_id) | comando.(agencia_id, id) | RESTRICT |

## Cambio desde 21a9866

| Origen | Destino | Criterio |
| --- | --- | --- |
| tenants y memberships | agencia, persona y membresia | Preservar tenant y slug. Conciliar identidad antigua con emisor y sujeto, revisar el rol real y evitar acceso hasta verificar asignaciones. |
| listings | inmueble, oferta, revision y autorizacion | Mantener referencia. Resolver duplicados físicos manualmente. Cargar precio de texto sólo si se conoce base y moneda. Iniciar oculto o borrador hasta aprobación. |
| listings.lat, lng, precision, outline y lots | ubicacion e inmueble | Invertir a longitud, latitud donde corresponda. Verificar anillos y coeficiente de área. No usar coordenadas de píxeles como geografía. |
| statuses y status_changes | oferta, reserva y cierre | Reconstruir secuencia por referencia y fecha. Si falta estado o hay contradicciones, ocultar y revisar. No crear reservas o cierres ficticios para completar filas. |
| Importe privado anterior | importe_cierre | Revisar individualmente importes dudosos con la agencia. Conservar el original como evidencia restringida. No multiplicar ni dividir masivamente. |
| leads y told | contacto, pedido y aviso | Respetar operación original y medir en m². Si se desconoce autorización o versión de un aviso, no crear una nueva oportunidad de envío. |
| content y listings.photos | archivo, foto_revision y pieza | Inventariar originales, permisos, metadatos y derivados. Sin autorización mantener privado. No trasladar el video opcional por defecto. |
| listing_changes | publicacion y actividad | Conservar la procedencia de hechos recuperables. Un registro histórico sin aprobador identificable no equivale a consentimiento. |

**Antes de exponer datos.** Repetir los ocho críticos y dos agencias con referencias iguales. Confirmar los once casos del inventario o mantenerlos ocultos. No habilitar rutas de muestra ni datos de ejemplo al faltar la base.

**Migración y ensayo.** Preparar copias autorizadas y aisladas. Conciliar recuentos por agencia, importes, geometrías, estados y permisos. Ensayar vuelta atrás. Un cambio definitivo de escritor requiere detener entradas conflictivas y reconciliar lo escrito después del corte.

**Recuperación.** Verificar reservas concurrentes, retirada durante envío y fallo después de confirmar una transacción. Mantener los trabajos pendientes hasta validar el resultado. La caída del mapa puede conservar la lista. La caída de la API impide preparar ofertas.

**Objetivos condicionados.** El anexo plantea recuperar la aplicación en menos de 60 segundos ante pérdida de un host y conmutar la base en hasta cinco minutos sin perder confirmaciones ante pérdida de un nodo. Para desastre propone RPO de 15 minutos y RTO de cuatro horas. Acordar aparte los archivos. Son metas por ensayar.

**Criterio de salida.** El piloto se detiene ante errores de precios, datos ajenos, geografía privada o ofertas retiradas como vigentes. Las pruebas de contrato sólo validan el diseño. Hacen falta ensayos funcionales, concurrencia y recuperación sobre una implementación autorizada.

## Referencias técnicas

[PostgreSQL. Claves compuestas y restricciones](https://www.postgresql.org/docs/current/ddl-constraints.html)

[PostgreSQL. Políticas de filas](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

[PostgreSQL. Índices parciales](https://www.postgresql.org/docs/current/indexes-partial.html)

[PostGIS. Validez de geometrías](https://postgis.net/docs/ST_IsValid.html)

[PostGIS. Superficies](https://postgis.net/docs/ST_Area.html)

[PostGIS. Intersección espacial](https://postgis.net/docs/ST_Intersects.html)
