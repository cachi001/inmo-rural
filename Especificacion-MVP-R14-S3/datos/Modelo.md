# Modelo de datos · PostgreSQL y PostGIS · S3

**R14 · S3 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](../Supuestos.md) · [Reglas](../Reglas.md) · [Backlog](../Backlog.md) · [Casos de RN08](../Publicacion.md)

[Índice](../LEEME.md) · [DBML declarativo](Modelo-Coevo.dbml) · [Diccionario del piloto](Diccionario.csv) · [Claves foráneas](Relaciones.csv) · [Impacto por atributo](Impacto-301-campos.csv) · [Impacto por relación](Impacto-81-relaciones.csv)



## Extensión del perfil R3

Una columna y una clave externa adicionales respecto de S1. El inventario de impacto conserva sólo el universo R3 de origen. Diccionario, Relaciones y DBML son la proyección S3. Las acciones proteger_ubicacion y revocar reutilizan estructuras de control existentes.

## Alcance lógico propuesto

El perfil usa 19 de las 28 tablas de R3, 197 de 301 atributos más uno nuevo y 54 de 81 relaciones más una nueva. En total, 198 atributos y 55 relaciones. Los elementos no utilizados siguen en la referencia. Si la base existente ya contiene los objetos diferidos se conservan, sin habilitar lectura, escritura ni tareas. En una base nueva y aislada el DBML representa el núcleo mínimo. No ejecutar eliminaciones ni usar este diseño como migración.

| Ámbito | Tablas necesarias | Tablas futuras | Atributos activos | Relaciones de salida |
| --- | --- | --- | --- | --- |
| E01 | agencia, persona, invitacion, membresia | — | 38 | 7 |
| E02 | inmueble, oferta, revision, autorizacion, publicacion | — | 58 | 16 |
| E03 | ubicacion | — | 16 | 4 |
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

Sólo el cierre con reserva consume una reserva previa. Para el directo, cierre.reserva_id queda nulo. En S3 no se crea una columna de comprobante. Custodia de casos, firmas, plazos, ofertas de pago y evidencias por canal se llevan fuera de la base del piloto.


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

## Aplicación de S3 sin migración adicional

Se conservan las 19 tablas, los 198 atributos y las 55 relaciones de la edición anterior. Se modifican condiciones de dominio y descripciones. No se alteran nulabilidad ni claves. El libro de campaña no agrega tablas de compradores o de medición al sistema.

Descartar significa E02_13 con accion retirar y motivo desde Borrador disponible. Sólo R, con versión y clave. Puede no existir revisión. Cambiar a Retirada y conservar referencia, comando y actividad de oferta descartada en una transacción. Sin revisión no insertar publicacion ni simular una FK. Si hay borrador, conservarlo inmutable y registrar retirar con su ID. Con revisión enviada, resolverla antes o devolver 422. Repetir la misma intención no duplica el hecho. La referencia retirada responde 410 neutro.

PR36 usa en R07 datos sintéticos precargados en B12 con una revisión histórica aprobada y un solo borrador de la misma oferta. La foto histórica ya autorizada se asocia al borrador, sin alterar la histórica. Probar la carga nueva en el borrador por separado. En R08 completar el ciclo real de aprobación y copia por E02_12 y E02_08. En R09 comprobar PR39. El origen de archivo es inmutable y foto_revision identifica cada destino.

Una preparación habilitada caduca ante vencimiento o pérdida de vigencia por versión, disponibilidad, precisión o derechos. E04_05 autorizado devuelve 200 con estado caducada sin texto ni url. El GET proyecta ese estado sin escribir. La mutación invalidante registra la caducidad y aumenta versión cuando corresponde. E04_06 no reproduce una copia vencida ni al reintentar la misma clave. Requiere nueva preparación. Una copia local anterior no puede retirarse.

Supuesto D04 pendiente. En casa admitir total informado o consulta expresa. Con base ha, aun con ofrecida_m2, conservar borrador y devolver previa con base_no_admitida sin ficha. Enviar, aprobar o mostrar falla con 422. Campo y lote pueden usar ha con ofrecida confirmada. El backend calcula, sin sustituir cubierta ni terreno. max_ha excluye casas y bases no comparables, max_total compara importes conocidos. Mapa y lista comparten resultado.

En el descarte usar actividad.tipo oferta_descartada, recurso oferta, recurso_id de la oferta y comando_id único para la intención. El motivo es obligatorio en el comando. No copiar el texto libre a actividad ni a telemetría. En un descarte sin revisión el motivo queda respaldado en el registro operativo externo, identificado por comando. El historial E02_14 sólo muestra eventos editoriales existentes.
