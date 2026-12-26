# Publicación y ZEN Engine · R14-S6

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

La versión propuesta RN08-S2.1 sustituye el ejemplo ilustrativo de R3 para esta especificación. El backend elige el lote por agencia y versión y comprueba el manifiesto. No enviar al motor identidades, fotografías, precios, permisos ni coordenadas. Validar Entrada.json antes de evaluar y Salida.json antes de utilizar el resultado.

tipo es campo, casa o lote. medidaApta se calcula sobre el dato positivo confirmado de la clase correspondiente y debe ser falsa si sigue pendiente. No sustituir por datos de terreno, área técnica o contorno. fraccionConfirmada procede de ubicación validada por R en el lote y es falsa fuera del lote. ZEN devuelve CONFORME con lista vacía o COMPLETAR con uno o dos códigos en orden estable, primero fracción y después superficie.

El backend combina faltantes, resuelve permiso de difusión, título, referencia, operación, zona, estado, vigencia, precio con moneda y base o consulta expresa, condición textual y fotos aptas. Sólo R decide. En falla técnica, asignación ausente o salida incoherente, interrumpir la acción dependiente con 503. El último lote sano sólo se reinstala mediante reversión verificada. Revalidar antes de actuar, sin reutilizar decisiones antiguas. Una comparación en sombra nunca escribe actividad comercial.

[RN08](zen/RN08.json) · [Entrada](zen/Entrada.json) · [Salida](zen/Salida.json) · [Manifiesto](zen/Manifiesto.json) · [Casos-18](zen/Casos-18.json) · [Ensayo-local](zen/Ensayo-local.json)

Guardar no requiere el mínimo de publicación. Un dato inválido da 400. En la previa, listar todos los faltantes y omitir ficha si hay alguno. Al enviar o aprobar, un 422 conserva el estado inicial y la publicación anterior. Rechazada corresponde sólo a un rechazo motivado de R. Para mostrar se exige RN08 vigente. Una política necesaria indisponible da 503. Ocultar, retirar, proteger ubicación y rechazar continúan disponibles. Los derechos y la elegibilidad se controlan fuera de ZEN.

| Tipo | Alta | Oferta | Mínimo de RN08 | Difusión |
| --- | --- | --- | --- | --- |
| Campo | Sí | Sí | Ofrecida confirmada | Sí |
| Casa | Sí | Sí | Cubierta confirmada | Sí |
| Lote individual | Sí | Sí | Fracción y ofrecida confirmadas | Sí |
| Loteo | Sí, agrupador | No | No aplica | No |
| Departamento | Sí | Privado | No evaluar | No |
| Local | Sí | Privado | No evaluar | No |

Un loteo es un agrupador, sin primera oferta ni recorrido de publicación. En local y departamento la previa devuelve tipo_fuera_piloto sin ficha. Impedir envío, aprobación y exhibición con 422 sin evaluar el motor. Registrar la decisión si hay un conflicto de estado. Ver [barrera sobre el acceso](modulos/E03.md).

## Recorrido


[Mermaid editable](diagramas/Publicacion-S6.mmd) · [Gráfico](diagramas/Publicacion-S6.svg)

```mermaid
flowchart TD
    A["Borrador manual en E02"] --> B["API verifica agencia, permiso y versión"]
    B --> C{"Acción dependiente de RN08"}
    C -->|No| D["Reemplazar borrador, rechazar, ocultar, proteger o retirar con reglas propias"]
    C -->|Sí| E["Evaluar lote local asignado a agencia y versión"]
    E -->|Falla| F["503 · No habilitar el efecto"]
    E -->|Responde| G["Combinar faltantes del tipo con requisitos generales de la API"]
    G --> H{"Faltan requisitos"}
    H -->|Sí| I["Previa sin ficha · Escritura bloqueada con 422"]
    H -->|No| J["Previa o paso a revisión según la acción"]
    J --> K["R decide aprobación o nueva exhibición y la API revalida"]
    K --> L{"Publicada, autorizada y disponible"}
    L -->|Sí| M["E04 · Ficha elegible con fotos aptas o texto autorizado"]
    L -->|No| N["No ofrecer · Aplicar estado y visibilidad"]
    M --> O["Releer antes de copiar · Sin envío ni contacto"]
```



## Escenarios para cada agencia

| Caso | Tipo | Variante | Entrada ilustrativa | Resultado esperado de RN08 | Comprobación externa al motor |
| --- | --- | --- | --- | --- | --- |
| Z01 | Campo | Completo | 28,5 ha ofrecidas confirmadas. USD 2.000/ha. | Sin faltante de medida. | 285.000 m² y USD 57.000. El cálculo queda en backend. |
| Z02 | Campo | Incompleto | Precio por ha sin superficie ofrecida confirmada. | Indicar superficie ofrecida pendiente. | Sin total comparable. Mantener borrador y rechazar revisión con 422. |
| Z03 | Campo | Límite | 50 ha ofrecidas y USD 2.000/ha. | Sin faltante de medida. | Hasta USD 100.000 incluye. Más de 50 ha excluye. Lo resuelve el filtro. |
| Z04 | Casa | Completo | Cubierta de 120 m², terreno de 450 m². | Sin faltante de cubierta. | Conservar los dos valores. No supera el filtro de más de 150 m² cubiertos. |
| Z05 | Casa | Incompleto | Terreno de 450 m², cubierta desconocida. | Indicar superficie cubierta pendiente. | No sustituir por terreno. Guardar borrador sin publicar. |
| Z06 | Casa | Límite | Cubierta confirmada, sin terreno ni fotos. Autorización textual vigente y consulta expresa de precio. | No exigir terreno ni portada en esta modalidad. | Admitir revisión textual con imágenes vacías. Únicamente R decide la aprobación. |
| Z07 | Lote individual | Completo | Lote 7 con fracción y superficie ofrecida de 600 m² confirmadas. | Sin faltante de medida o fracción. | Crear oferta independiente del lote 8, con su propia referencia. |
| Z08 | Lote individual | Incompleto | Sólo plano tentativo. Faltan confirmación de fracción y superficie ofrecida. | Señalar ambos faltantes. | No inferir superficie, acceso o stock. Rechazar el intento de publicación. |
| Z09 | Lote individual | Límite | Fracción confirmada y área técnica calculada. Falta la medida ofrecida confirmada. | Pedir superficie ofrecida. | No completar automáticamente desde el polígono. Al confirmarla repetir la evaluación. |


## Qué se comprobó

Dos instancias locales del motor con el mismo modelo cumplieron 18 expectativas sintéticas y cinco controles adicionales. También se probó lote con superficie pero sin fracción. Se rechazaron en el esquema un tipo excluido, una foto como hecho adicional, medida nula y una fracción marcada en casa. B75, B77, B78, B82, B94 y B59 deben demostrar instalación, paridad del lote por agencia en API y trabajador, reversión y recuperación. Sólo una evidencia real permite acordar D12.

## Responsabilidad del backend en S6

Supuesto D04 pendiente. En casa admitir total informado o consulta expresa. Con base ha, aun con ofrecida_m2, conservar borrador y devolver previa con base_no_admitida sin ficha. Enviar, aprobar o mostrar falla con 422. Campo y lote pueden usar ha con ofrecida confirmada. El backend calcula, sin sustituir cubierta ni terreno. max_ha excluye casas y bases no comparables, max_total compara importes conocidos. Mapa y lista comparten resultado.

En PR22 usar cuatro ofertas independientes de tipo admitido, con versión vigente, sin reserva, con R habilitado y sin barrera previa. Una oculta para mostrar y tres publicadas para ocultar, retirar y proteger ubicación. Con lote ilegible sólo mostrar consulta RN08 y devuelve 503 sin cambio. Las otras tres devuelven 200 y quedan oculta, retirada y oculta con barrera.

Se mantiene el artefacto RN08-S2.1 y el manifiesto de referencia. Su nombre identifica el modelo y no la edición de los documentos. Validar además de Salida.json que los códigos pertenezcan al tipo y correspondan a los hechos, en orden fracción y medida. Cubierta y fracción juntas son imposibles. Una salida incoherente obliga a devolver 503 sin efecto. Ver [controles de dominio](api/Pruebas-dominio.csv). El acta D12 debe identificar los lotes que se verificaron en API y trabajador.

## Precisión, derechos y vigencia en S6

**H02 · La precisión exacta exige un permiso sin fuente definida.** R acredita en el primario permiso_precision para agencia, revisión y entrada antes del PUT. No confundir con confirmación, llegada o difusión. Mismo cuerpo y actor. 422 sin permiso vigente, 200 con respaldo válido. Al vencer o revocar, cortar y conciliar antes de reabrir.

**H04 · Un campo obligatorio puede contener sólo espacios.** Texto exige al menos un carácter distinto de blanco. Validar motivo o evidencia antes de efectos. Verificar el respaldo en dominio. Cuatro cuerpos con blancos y sus variantes de tabulación fallan en forma. Probar 400, ausencia de efectos y referencias válidas.

**H05 · La preparación no identifica qué versión compara.** version_oferta de preparación representa version_comercial. Distinguir la revisión pública y la versión de la propia preparación. Una edición privada conserva el material. Precio publicado, reserva, revocación o vencimiento invalidan. GET 200 sin contenido y copia 409.

El motor RN08 no recibe coordenadas, permisos, motivos, folios ni contadores. El backend los valida antes de toda proyección. Ver [reglas de acceso](api/Contratos.md) y [comprobaciones del dominio](api/Pruebas-dominio.csv).

## Límites de la política

Reemplazar borradores y proteger la ubicación no requieren RN08. E02_12 sólo llama a ZEN al enviar o aprobar. El backend confirma el máximo monetario, las barreras y la vigencia. El motor conserva sus tres entradas.

### S5-A02 · Falta una salida para un borrador con permiso

El reemplazo resuelve un error en la revisión de trabajo de una oferta que debe conservarse. Puede existir o no una publicación anterior. E02_12 admite la acción reemplazar_borrador con revision_id y motivo significativo de tipo Texto. Sólo R habilitado. Exigir Idempotency-Key y X-Version-Esperada de la oferta. El identificador debe apuntar al borrador actual de esa misma oferta y agencia. No aplicar a una oferta retirada o cerrada. Una revisión enviada debe resolverse por su circuito de decisión.

En una transacción del primario bloquear la oferta, comprobar versión, cerrar primero v2 como reemplazada y registrar el motivo sólo en esa revisión. Abrir v3 con nuevo ID, número consecutivo y autor actual. Copiar el contenido editorial de v2 y recalcular pendientes. No copiar asociaciones de fotos, ubicación, entrada, contorno, permisos de precisión, autorización de difusión ni aprobaciones. Conservar los antecedentes de v2 inmutables e inelegibles. El nuevo estado de ubicación es Sin punto. Asociar de nuevo sólo fotos con derechos verificados. Nunca modificar el origen del archivo.

La misma transacción registra comando y una actividad revision_reemplazada que apunta a v2, incrementa Oferta.version una vez y devuelve 200 ReciboRelevo con revision_trabajo_id de v3. Mantener referencia, revision_publica_id, visibilidad, disponibilidad, preparación elegible y version_comercial. Sin evento de publicación, OP-D ni RN08. En fallo revertir ambas transiciones. Una repetición autorizada recupera el mismo resultado. Dos intenciones distintas con igual versión producen un éxito y un 409. Motivo ausente o blanco da 400, rol insuficiente con cuerpo válido 403, origen inválido 422 e incertidumbre esencial 503.

Ejemplo de AC6. v1 publicada permanece igual. En v2 falta superficie y el permiso corresponde a A. No se obliga a completar o enviar v2 para poder sustituirla. R la reemplaza, propone B en v3 y obtiene otro respaldo si requiere precisión exacta. Si el riesgo se refiere a la ubicación publicada, protegerla primero.

### S5-A03 · La protección urgente y el 422 se superponen

Separar los estados de la oferta y de la revisión. Tras verificar identidad, agencia, rol, cuerpo, clave y versión, E02_13 con proteger_ubicacion sobre Publicada u Oculta tiene prioridad sobre la condición de revisión enviada. R puede proteger aunque la sucesora esté en decisión o la oferta reservada. La baja OP-P sobre la precisión vigente aplica la misma barrera en el commit. No requiere ZEN, Redis ni expediente OP-D. La barrera urgente también puede preceder a la baja formal. Conciliar una misma intención sin duplicar efectos.

Mantener la sucesora en decisión y la reserva intactas. Ocultar, marcar la revisión pública afectada, incrementar los contadores aplicables una vez e invalidar preparaciones en la misma transacción. La barrera exige una sucesora aprobada aproximada, sin llegada, y una orden posterior de mostrar. Si la enviada era exacta, bloquear su aprobación con 422 mientras rija la barrera. R puede rechazarla y crear una aproximada. No levantar el corte por aprobar, liberar la reserva, reiniciar ZEN ni restaurar una copia.

La restricción de 422 por revisión en decisión se aplica al descarte de oferta en Borrador mediante retirar. Las demás restricciones de retiro, incluido resolver antes la reserva, permanecen vigentes. Ante 409 recargar y conciliar. Ante incertidumbre esencial cortar entrega y responder 503. Si se comunica una baja durante la suspensión, mantener la entrega bloqueada y tramitar OP_P_BAJA según F02. Antes de reactivar, cotejar permisos y constancias. Si falta certeza, conservar la suspensión y escalar a operación. No habilitar OP-P a un vínculo inactivo. P no recibe ni modifica la cartera.

### S5-A10 · El total rural puede superar el formato de salida

Se propone conservar Importe con dos decimales y hasta 16 enteros. Con precio por ha calcular el total exacto en decimal de precisión suficiente antes de filtrar. Para la salida, si el total positivo exacto es inferior a 0,01 omitir total. En los demás casos redondear mitad hacia arriba y verificar el máximo 9.999.999.999.999.999,99. Para consulta expresa no hay total. Nunca truncar un exceso, convertirlo en consulta ni publicar una ficha monetaria incompleta para eludir la validación.

Si precio y superficie individuales son válidos, permitir el borrador. E02_11 devuelve 200 con total_fuera_rango en faltantes y sin ficha. E02_12 al enviar o aprobar y E02_13 al mostrar devuelven 422, sin transición. Para un dato previo fuera de rango, cortar proyección, excluirlo de lista y mapa y exigir corrección. La forma inválida de un importe individual sigue dando 400. ZEN RN08 no recibe importes.

PR11 compara un campo de 1 ha por 9.999.999.999.999.999,99 con otro de 2 ha por 5.000.000.000.000.000,00 por ha. El segundo excede el máximo en un centavo. Con 1,5 ha por 100,01 el total de 150,015 se compara sin redondear y se muestra como 150,02. Estos importes de frontera son sintéticos.


## Verificación decimal de PR11

Los [seis cálculos de frontera](control/Calculo-PR11.csv) se comprobaron en decimal, con punto como separador de intercambio. El total exacto de 150,015 queda fuera de 150,01 y entra en 150,02. El cálculo local verifica la política propuesta. Falta probarla en la API, los filtros y el almacenamiento.


## Condiciones de aceptación de S6

La aritmética y el estado de la oferta los controla el backend. ZEN conserva las tres entradas y la regla RN08.

### F01 · El control de RN08 admite códigos que ZEN rechaza

En B76 validar primero el objeto completo contra zen/Salida.json. Para decision CONFORME con lista vacía, transcribir CONFORME. Para COMPLETAR, transcribir los nombres de faltantes en el orden del caso aprobado, separados por una coma sin espacios. Mantener el JSON original como evidencia de API y trabajador por réplica, agencia, versión y lote. No reinterpretar una salida inválida ni corregirla automáticamente.

En la hoja RN08, M exige coincidencia literal de J con el resultado esperado de O y del caso, de I con la asignación y de N con la versión. Los identificadores de versión y lote distinguen mayúsculas y minúsculas en todas las comprobaciones del libro. Los folios siguen la política propia de N06. Una transcripción discordante mantiene pendiente el cotejo. Comparar contra el JSON original y documentar la rectificación. Si el resultado real difiere o no valida, marcar Diferencia en L y detener. El libro no ejecuta el esquema ni autentica el lote. B57 exige las 18 pruebas por candidata y la evidencia original.

### F04 · El reintento tardío del relevo queda ambiguo

Cambio contractual de ensayo. E02_12 devuelve 200 ResultadoRevision. Enviar, aprobar y rechazar devuelven Oferta. Sólo reemplazar_borrador devuelve ReciboRelevo. La operación de relevo no devuelve una instantánea de la oferta. El recibo registra accion, oferta_id, revision_reemplazada_id de v2, revision_trabajo_id de la sucesora v3 al confirmar y version_resultado de oferta en ese momento.

En la misma transacción conservar comando.recurso_id de la oferta, codigo 200 y version_resultado. La actividad revision_reemplazada de ese comando identifica v2. La sucesora corresponde a la misma agencia y oferta con número de v2 más uno. Exigir una única coincidencia y dos ID distintos. Validar estos invariantes en dominio y tras restauración. Si no se pueden reconstruir, bloquear con 503 y conciliar sin recrear el relevo. No añadir una tabla ni copiar motivos en el recibo.

Al perder la respuesta, consultar ET_01. Con acceso vigente, repetir exactamente la intención, incluida la versión inicial, antes de comparar con la versión actual. El resultado repetido identifica v3 aun si v4 ya existe. E02_06 determina la revisión editable y versión vigentes. Para otra intención con versión perdida responder 409. Comprobar en el cliente la rama correspondiente a la acción.

### F05 · Dos rechazos 422 quedan sin prueba dirigida

PR22 se ejecuta en B32. Usar una oferta con v1 exacta, reserva y v2 enviada exacta con permiso propio vigente. Activar la barrera, recuperar ZEN, releer versión y aislar la barrera como única causa de rechazo. E02_12 aprobar debe dar 422 sin tocar la versión, reserva ni decisión pendiente. Tras rechazar v2, aprobar otra aproximada sin llegada mantiene Oculta. Sólo una orden de mostrar con los demás controles válidos permite volver a exhibir.

PR11 en R09 utiliza una oferta anterior, oculta, disponible y válida en todo salvo un total por encima de 9.999.999.999.999.999,99 tras redondeo. Con permisos y ZEN vigentes E02_13 mostrar da 422 sin mutación. E04_01 la excluye de lista y mapa. E04_02 da 404 para ficha y QR. Conservar las comprobaciones de envío y aprobación de RN32. No confundir estos dos rechazos con el descarte de AC9.

### F08 · El texto revisado y el habilitado tienen límites distintos

Usar TextoComercial en Preparacion, su alta y Habilitacion. De 1 a 2.000 caracteres, con la misma comprobación de contenido significativo que los motivos. Revisar también operación, estado, precio o consulta, moneda y base cuando corresponda, zona y referencia. El saludo local no integra el material. La URL revisada debe ser exactamente el enlace habilitado. No truncar, agregar texto ni transformar separadores al copiar.

Fijar una única composición determinista por versión de candidata, revisión y canal. Antes de cambiar plantilla o canal, invalidar las preparaciones afectadas. Releer en primario y contrastar con la proyección revisada. Ante cambio de material caducar y devolver 409 sin contenido. Ante datos esenciales inciertos o una proyección interna inválida devolver 503 sin material. El cliente rechaza una salida que no coincida con su revisión. Incluir las correcciones en el reloj hasta habilitar una respuesta correcta.

Tras invalidar, la misma clave del alta no restaura contenido. La clave nueva de copia tampoco revive la anterior. Una clave nueva de alta con versión comercial vigente y oferta elegible puede crear otra preparación con ID distinto. Cancelar sigue sin entregar material.
