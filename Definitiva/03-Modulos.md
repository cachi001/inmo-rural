# Módulos E01–E09 y transversales

Perfil R14-S6. Las once decisiones siguen pendientes: esto no autoriza el piloto.

## E01 · Agencias, usuarios y permisos · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**Acceso y aislamiento** · R03–R04 · repetir en R13 · 99 h propias · USD 2.950 de equipo.

Un integrante de Romero puede trabajar sólo con las agencias habilitadas. Una segunda agencia de ensayo permite detectar cruces de datos.

El esfuerzo corresponde a los trabajos cuyo titular es E01. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

P sólo reactiva tras conciliar avisos pendientes. R con vínculo activo puede gestionar una baja restrictiva durante la suspensión sin acceder a la cartera.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| S5-A01 | B57, B59, B61, B63, B64 | W20, W33, U02–11, U44–45, L01–14 |
| F02 | B16, B32, B33, B57 | AC4 y PR03 |
| F03 | B11, B22, B32, B94 | PR23, PR22, PR46 y K04–11 |
| F07 | B11, B29, B32 | AC6, AC9 y K12–25 |

Resolución · Participación · Aceptación

### Aplicación de los supuestos

Separar identidad de permiso. La persona invitada acepta y R activa el vínculo en una agencia. Mantener dos ámbitos de ensayo y comprobar PR01 y PR02.

O prepara y reserva. R confirma publicación, baja, liberación, cierre y consulta de importes. S sólo trabaja donde está asignado. La plataforma no hereda permisos de cartera.

**Caso de control S6** · Un operador con C-01 en ambas agencias pierde el acceso a A al ser revocado. En B conserva sólo los permisos de B. La invitación pendiente no permite consultar fotos privadas.

### Quién puede intervenir

P da de alta o suspende la agencia. U consulta su identidad y acepta su invitación. R gestiona vínculos. O trabaja en su cartera. S necesita asignación local. El visitante sólo recibe datos publicados.

### Recorrido del piloto

1. **Incorporar una agencia.** P verifica al primer responsable y crea el ámbito de trabajo. Mantener slug único y canal institucional de ensayo. Probar la misma referencia en dos agencias.
2. **Habilitar a una persona.** Clerk acredita la identidad. La invitación aceptada genera una membresía pendiente. R la activa con el perfil acordado. Una invitación caducada o cancelada no habilita acceso.
3. **Cambiar el acceso.** R suspende, reactiva o revoca. Proteger al último responsable ante dos cambios simultáneos. P puede suspender la agencia, lo que detiene panel, publicación y trabajo comercial.
4. **Fallo o reutilización de conexión.** La API contrasta sesión, agencia y membresía activa en cada acción. No conservar contexto de la solicitud anterior. Si no se acredita acceso, denegar. Repetir con cada recurso nuevo.

**Ejemplo de aceptación.** La referencia C-01 existe en A y B. Al revocar el vínculo de A, el mismo usuario conserva su acceso válido a B. Descargar la foto privada de A debe fallar.

### Qué se posterga

Se aplaza PgBouncer B98. El alta sigue siendo asistida. No se amplía el piloto a autoservicio, cobros ni permisos de cartera por ser administrador de plataforma.

**Para incorporarlo.** Antes de activar un agrupador de conexiones, obtener D13 y repetir PR34 con transacciones intercaladas. D03 debe confirmar roles, marca y acceso de soporte.

### Reglas que aplican

RN04, RN05, RN06, RN10, RN15, RN28, RN38, RN46, RN47. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### Operaciones de la API

E01_01, E01_02, E01_03, E01_04, E01_05, E01_06, E01_07, E01_08, E01_09, E01_10, E01_11, E01_12, E01_13. Contrato en [API](04-API.md).

### Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| invitacion | agencia_id | agencia | id |
| invitacion | aceptada_por | persona | id |
| invitacion | emitida_por | persona | id |
| membresia | agencia_id | agencia | id |
| membresia | persona_id | persona | id |
| membresia | agencia_id, invitacion_id | invitacion | agencia_id, id |
| membresia | cambio_por | persona | id |

### Estados y recorrido

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Invitada : emitir invitación
    Invitada --> Pendiente : aceptar
    Invitada --> Finalizada : cancelar o vencer
    Pendiente --> Activa : activar
    Pendiente --> Revocada : revocar
    Activa --> Activa : perfil
    Activa --> Suspendida : suspender
    Suspendida --> Activa : activar
    Activa --> Revocada : revocar
    Suspendida --> Revocada : revocar
```

| Desde | Hacia | Acción | Actor | Condición |
| --- | --- | --- | --- | --- |
| Inicio | Invitada | emitir invitación | R | Sin permisos. Comprobar destinatario y vigencia. |
| Invitada | Pendiente | aceptar | U | Vincular identidad verificada. La invitación queda aceptada. |
| Invitada | Finalizada | cancelar o vencer | R o reloj | Se invalida el comprobante. No se crea vínculo. |
| Pendiente | Activa | activar | R | Autorizar el perfil revisado. Sólo el alta inicial permite a P crear un responsable directamente activo. |
| Pendiente | Revocada | revocar | R | Denegar sin acceso. Una revocación exige nueva invitación. |
| Activa | Activa | perfil | R | Exigir perfil nuevo, motivo y versión. Mantener al último R. Aplicar en la solicitud siguiente. |
| Activa | Suspendida | suspender | R | Revocar acceso local en la solicitud siguiente. |
| Suspendida | Activa | activar | R | Reactivar tras verificar identidad y perfil. Acción de API activar. |
| Activa | Revocada | revocar | R | Bloquear acceso y conservar las decisiones previas. |
| Suspendida | Revocada | revocar | R | Un vínculo revocado requiere nueva invitación. |

### Estado de la agencia

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Activa : alta asistida
    Activa --> Suspendida : suspender
    Suspendida --> Activa : reactivar
```

| Desde | Hacia | Acción | Actor | Condición |
| --- | --- | --- | --- | --- |
| Inicio | Activa | alta asistida | P | Sólo con un responsable inicial verificado. |
| Activa | Suspendida | suspender | P | Cortar acceso comercial y público. Sólo R con vínculo vigente puede tramitar la baja interna restrictiva. |
| Suspendida | Activa | reactivar | P | P verifica versión, R activo, permisos, vigencia y avisos conciliados. No levantar barreras. |

### Historias de origen y límite de S6

| ID | Historia de origen | Tratamiento | Límite del piloto | Tareas |
| --- | --- | --- | --- | --- |
| HU03 | Como miembro invitado quiero abrir el panel de mi agencia para operar su inventario. | En piloto | La invitación aceptada deja un vínculo pendiente hasta su activación por R. | B13, B15 |
| HU04 | Como integrante de una agencia quiero que cada equipo trabaje con su propia cartera. | En piloto | Sesión y acción autorizada en la agencia elegida. Revocar A no elimina B. | B16 |
| HU05 | Como operador de InmoRural quiero incorporar una inmobiliaria para preparar su sitio. | En piloto | Dos agencias de ensayo con marca autorizada y canal institucional de prueba. | B13, B14, B60a, B60b |

### Trabajo propio y compartido

Tareas: B02, B09, B10, B12, B11, B13, B83, B84, B85, B14, B15, B16, B17, B18, B22, B75, B76, B26, B29, B30, B32, B33, B91, B82, B55, B92, B93, B94, B57, B59, B61, B63, B64. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR01, PR02, PR03, PR20, PR22, PR34, AC1, AC4, AC5, AC9. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D06, D04, D05, D07, D08, D10, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).

## E02 · Inventario y publicación · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**Alta manual y publicación** · R01–R02 · R04–R06 · R08 · R13 · 242 h propias · USD 7.280 de equipo.

Convertir los datos confirmados de cada inmueble en una oferta identificable, con revisión y autorización de publicación. Separar el activo del negocio permite reofertar sin reescribir la historia.

El esfuerzo corresponde a los trabajos cuyo titular es E02. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

El relevo devuelve un recibo histórico. La oferta actual se lee por separado. Aprobar una exacta bajo barrera y mostrar una oferta con exceso deben fallar.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| F01 | B76, B57, B59, B61 | U20–22, U32–38, L15–16 y L21 |
| F02 | B16, B32, B33, B57 | AC4 y PR03 |
| F03 | B11, B22, B32, B94 | PR23, PR22, PR46 y K04–11 |
| F04 | B12, B21, B29, B57 | AC6 y K01–03 |
| F05 | B29, B32, B33, B34 | PR22 y PR11 |
| F07 | B11, B29, B32 | AC6, AC9 y K12–25 |

Resolución · Participación · Aceptación

### Aplicación de los supuestos

Admitir borradores incompletos y revisar manualmente cada referencia. Una contradicción como la de 188 ha bloquea su difusión hasta cotejo. Precios con moneda y base o «a consultar» expreso.

Campo exige superficie ofrecida confirmada. Casa exige cubierta, con terreno opcional independiente. Lote individual exige fracción y superficie ofrecida confirmadas. Aceptar ficha textual autorizada. R aprueba sólo la versión revisada.

**Caso de control S6** · La casa con 450 m² de terreno y sin superficie cubierta se guarda en privado. RN08 señala cubierta, la solicitud de envío devuelve 422 sin transición y sigue vigente la versión anterior. Con 120 m² cubiertos puede revisarse aun sin fotos.

### Quién puede intervenir

R, O y S asignado pueden preparar el contenido y enviarlo a revisión. R confirma la difusión y es el único que aprueba, rechaza, oculta, muestra o retira.

### Recorrido del piloto

1. **Conciliar la cartera.** Revisar las once referencias, fuente, fecha, vigencia, derechos, operación e importe. Mantener oculta la referencia de 188 ha mientras siga la contradicción. Nunca publicar datos de muestra ante un error.
2. **Abrir y editar.** Crear inmueble, oferta y referencia única por agencia. Tipo y operación explícitos. Guardar borrador incluso con pendientes. Ingreso manual, precio informado, pendiente o a consultar. Separar importe por ha y total.
3. **Preparar para revisión.** Confirmar la precisión permitida y adjuntar sólo fotos autorizadas si las hay. Cambiar contenido, lugar o fotos invalida la conformidad previa. El usuario corrige faltantes. RN08 sólo identifica evidencia adicional.
4. **Resolver la versión.** Enviar congela la revisión. La aprobación confirma la revisión vigente, sin levantar una ocultación. Un rechazo exige motivo. Editar después genera otra revisión. Una escritura obsoleta da conflicto y requiere recarga.
5. **Ocultar y retirar.** Ocultar de inmediato ante riesgo. Resolver cualquier reserva activa antes de retirar. Retirar corta la difusión y conserva la historia. Una falla de ZEN no impide ocultar, rechazar o retirar.

**Ejemplo de aceptación.** Un campo de 50 ha se publica a USD 2.000 por ha. Una corrección en borrador no cambia la ficha visible. Si otro usuario retira la oferta, la respuesta anterior deja de ser válida.

### Qué se posterga

Se posterga B19, incluida la interpretación de un aviso pegado y las sugerencias. La aprobación no encola coincidencias ni alertas de interesados.

**Para incorporarlo.** Para recuperar B19, habilitar su entrada y almacenamiento privado por separado. Probar que una sugerencia ambigua nunca confirma operación, tipo, precio o servicio.

### Reglas que aplican

RN07, RN08, RN09, RN10, RN13, RN14, RN15, RN16, RN19, RN27, RN30, RN32, RN37, RN38, RN39, RN42, RN47, RN48. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### Operaciones de la API

E02_01, E02_02, E02_03, E02_04, E02_05, E02_06, E02_08, E02_09, E02_10, E02_11, E02_12, E02_13, E02_14. Contrato en [API](04-API.md).

### Operaciones excluidas

| ID | Tratamiento | Función |
| --- | --- | --- |
| E02_07 | Postergada | Extraer datos tentativos |

### Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| inmueble | agencia_id | agencia | id |
| inmueble | agencia_id, conjunto_id | inmueble | agencia_id, id |
| oferta | agencia_id | agencia | id |
| oferta | agencia_id, inmueble_id | inmueble | agencia_id, id |
| oferta | agencia_id, origen_id | oferta | agencia_id, id |
| revision | agencia_id | agencia | id |
| revision | agencia_id, oferta_id | oferta | agencia_id, id |
| revision | agencia_id, autor_id | membresia | agencia_id, id |
| autorizacion | agencia_id | agencia | id |
| autorizacion | agencia_id, revision_id | revision | agencia_id, id |
| autorizacion | agencia_id, responsable_id | membresia | agencia_id, id |
| publicacion | agencia_id | agencia | id |
| publicacion | agencia_id, oferta_id | oferta | agencia_id, id |
| publicacion | agencia_id, actor_id | membresia | agencia_id, id |
| oferta | agencia_id, id, revision_publica_id | revision | agencia_id, oferta_id, id |
| publicacion | agencia_id, oferta_id, revision_id | revision | agencia_id, oferta_id, id |

### Estados y recorrido

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Borrador : abrir negocio
    Borrador --> Publicada : aprobar
    Publicada --> Publicada : sustituir versión
    Publicada --> Oculta : ocultar
    Oculta --> Oculta : aprobar edición
    Oculta --> Publicada : mostrar
    Publicada --> Retirada : retirar
    Oculta --> Retirada : retirar
    Borrador --> Retirada : retirar
    Publicada --> Oculta : proteger ubicacion
    Oculta --> Oculta : proteger ubicacion
```

| Desde | Hacia | Acción | Actor | Condición |
| --- | --- | --- | --- | --- |
| Inicio | Borrador | abrir negocio | R O S | Crear referencia propia con disponibilidad inicial. Sin entrega pública. |
| Borrador | Publicada | aprobar | R | Elegir una revisión autorizada. La referencia se mantiene. |
| Publicada | Publicada | sustituir versión | R | Cambiar la versión pública de manera atómica. Invalidar respuestas pendientes. |
| Publicada | Oculta | ocultar | R | Cortar la entrega pública. El responsable revisa los canales externos de forma manual. |
| Oculta | Oculta | aprobar edición | R | Sustituir la versión sin levantar la ocultación. |
| Oculta | Publicada | mostrar | R | Sólo R con versión vigente, permiso y RN08. Después de proteger_ubicacion, exigir nueva revisión aprobada con zona aproximada y sin llegada. |
| Publicada | Retirada | retirar | R | Sin reserva activa. El enlace deja de ofrecer. La referencia queda ocupada. |
| Oculta | Retirada | retirar | R | Resolver reserva antes de retirar. Terminal, sin reutilización de referencia. |
| Borrador | Retirada | retirar | R | Descartar por R. Sin revisión sólo comando y actividad. Con borrador agregar evento retirar. En revisión pendiente de decisión denegar 422. |
| Publicada | Oculta | proteger ubicacion | R | Registrar barrera proteger_ubicacion y ocultar sin ZEN en una sola transacción. No mostrar la revisión afectada. Aun con sucesora en decisión y reserva. Conservar ambas. |
| Oculta | Oculta | proteger ubicacion | R | Registrar barrera proteger_ubicacion y ocultar sin ZEN en una sola transacción. No mostrar la revisión afectada. Aun con sucesora en decisión y reserva. Conservar ambas. |

### Estado de la revisión

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Borrador : crear o copiar
    Borrador --> Borrador : editar
    Borrador --> En_revision : enviar
    En_revision --> Rechazada : rechazar
    En_revision --> Aprobada : aprobar
    Aprobada --> Sustituida : aprobar sucesora
    Borrador --> Reemplazada : reemplazar_borrador
```

| Desde | Hacia | Acción | Actor | Condición |
| --- | --- | --- | --- | --- |
| Inicio | Borrador | crear o copiar | R O S | Al modificar la publicada, iniciar otra revisión. Conservar la anterior. |
| Borrador | Borrador | editar | R O S | Cambiar datos, fotos o lugar invalida la autorización previa. No mover una entrada respaldada dentro de esa revisión. |
| Borrador | En revision | enviar | R O S | Validar mínimos comunes y de RN08 por tipo. Ficha textual autorizada admisible sin fotos. Congelar el contenido. |
| En revision | Rechazada | rechazar | R | Exigir motivo. Para corregir crear otro número de revisión. |
| En revision | Aprobada | aprobar | R | Comprobar versión y vigencia en el mismo cambio que publica. Con barrera pendiente sólo aprobar sucesora aproximada sin llegada. Seguir Oculta. |
| Aprobada | Sustituida | aprobar sucesora | R | La revisión anterior queda inmutable en el historial. |
| Borrador | Reemplazada | reemplazar_borrador | R | Motivo y versión obligatorios. Cerrar anterior y crear un nuevo Borrador en la misma transacción. Sin cambiar la ficha publicada. |

### Historias de origen y límite de S6

| ID | Historia de origen | Tratamiento | Límite del piloto | Tareas |
| --- | --- | --- | --- | --- |
| HU06 | Como operador quiero pegar el aviso existente para aprovechar su información. | Postergada | No habilitar esta función en el piloto. | — |
| HU07 | Como operador quiero iniciar la carga aunque todavía no tenga una descripción preparada. | En piloto | Borrador editable incompleto sin difusión. Verificar mínimos por tipo al revisar. | B18 |
| HU08 | Como operador quiero distinguir lo confirmado de lo supuesto para evitar publicar datos falsos. | Parcial | Carga manual y precio confirmado con base o consulta explícita. Sin inferencia de texto. | B20, B28, B77 |
| HU12 | Como operador quiero retirar una ficha para que deje de verse en el catálogo. | Parcial | R ejecuta ocultación o retiro. O carece de permiso para hacerlo. Resolver reserva activa antes de retirar. | B06, B29, B32 |
| HU13 | Como operador quiero detectar una edición simultánea de la misma ficha. | En piloto | Rechazar versión obsoleta y exigir recarga. Sin sobrescribir la publicación vigente. | B21, B29 |
| HU14 | Como agencia quiero identificar quién autorizó publicar el inmueble. | En piloto | R aprueba cada versión. RN08 sólo describe faltantes. | B28, B29, B56, B77 |

### Trabajo propio y compartido

Tareas: B01, B03, B05, B06, B07, B09, B12, B11, B83, B84, B85, B16, B17, B18, B20, B21, B22, B23, B24, B25, B75, B76, B77, B78, B87, B86, B88, B26, B27, B28, B29, B30, B31, B32, B33, B34, B36, B89, B90, B91, B37, B38, B81, B82, B48, B54, B55, B92, B93, B94, B56, B57, B59, B61, B63, B64. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR01, PR03, PR04, PR05, PR08, PR09, PR10, PR11, PR20, PR21, PR22, PR23, PR29, PR30, PR32, PR34, PR36, PR37, PR39, PR40, PR43, PR45, PR46, AC3, AC4, AC6, AC7, AC8, AC9. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D06, D04, D05, D07, D08, D10, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).

## E03 · Ubicación y lotes · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**Ubicación y lotes** · R01 · R05 · R09–R10 · 104 h propias · USD 3.175 de equipo.

Permitir búsquedas por superficie y ubicación autorizada sin revelar la entrada de una propiedad ni confundir el dibujo con la superficie comercial.

El esfuerzo corresponde a los trabajos cuyo titular es E03. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

Separar OP_P_ALTA y OP_P_BAJA de ET_01. Mantener la protección en suspensión y al volver a operar. Comprobar precisión en el primario.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| F02 | B16, B32, B33, B57 | AC4 y PR03 |
| F03 | B11, B22, B32, B94 | PR23, PR22, PR46 y K04–11 |
| F04 | B12, B21, B29, B57 | AC6 y K01–03 |
| F05 | B29, B32, B33, B34 | PR22 y PR11 |
| F06 | B38, B94, B57 | AC7 y PR46 |

Resolución · Participación · Aceptación

### Condiciones de S6

**Cuando se retira el permiso de ubicación exacta**

#### Precedencia de E03_02

| Acceso | Caso | HTTP | Acción |
| --- | --- | --- | --- |
| Identidad o acceso general inválido | Cualquier cuerpo | 401 o 403 | No procesar datos de dominio |
| Actor con acceso | Exacta sin entrada o confirmar_entrada falso, o navegación sin exactitud | 400 | Corregir cuerpo |
| O o S | Cuerpo válido que confirma o habilita llegada | 403 | Sólo R confirma |
| R | Versión obsoleta o conflicto de intención | 409 | Recargar y conciliar |
| R | Cuerpo y versión válidos. No se puede verificar el respaldo | 503 | Sin escritura ni entrega por incertidumbre |
| R | Exacta sin permiso_precision vigente y coincidente, o zona derivada del punto privado | 422 | No guardar. Exigir respaldo verificable |
| R | Entrada confirmada y permiso de precisión, permitir_llegada falso | 200 | Guardar. Sin llegada ni navegación pública |
| R | Entrada confirmada, permiso preciso y navegación expresa | 200 | La llegada sólo se proyecta en ficha elegible |
| R, O o S habilitado | Cambiar la entrada de una revisión respaldada con cuerpo y versión válidos | 422 | Sin cambio. Solicitar otra revisión a R. |

### Aplicación de los supuestos

Conservar entrada, punto público y contorno por separado. Proponer zona aproximada y permitir navegación exacta sólo con entrada confirmada y autorización específica de R.

Usar la medida comercial provista y confirmada. No derivar stock ni fracciones de una imagen. Las ofertas de dos lotes comparten contexto sin compartir disponibilidad.

**Caso de control S6** · Cambiar la geometría del lote 7 no mueve su portón. Reservarlo no afecta al 8. Si sólo hay plano tentativo no corresponde exhibir la fracción como confirmada.

### Quién puede intervenir

R, O y S asignado consultan y proponen ubicación. R confirma la entrada, la precisión exacta y la fracción. V sólo obtiene la representación pública permitida por la revisión.

### Recorrido del piloto

1. **Ubicar un inmueble.** En el borrador, registrar por separado el punto privado y el punto público. Si falla la búsqueda geográfica, permitir corrección manual. La falta de geometría no autoriza deducirla.
2. **Delimitar y revisar.** Conservar fuente, contorno y estado de confirmación. Un dibujo en píxeles no es un polígono geográfico válido. Calcular área técnica sin sustituir la superficie comercial confirmada.
3. **Confirmar la entrada.** No derivarla del centroide. Corregir el candidato sólo si no hay respaldo. Con permiso registrado R obtiene otra revisión y la confirmación anterior no se hereda. Para habilitar navegación exigir confirmación de R, precisión exacta y autorización expresa.
4. **Probar el loteo.** Asignar referencia y operación a cada lote individual. Reservar uno no modifica otro. No calcular inventario agregado desde un plano. Verificar ventana y lista en E04.

**Ejemplo de aceptación.** Una fracción de 28,5 ha equivale a 285.000 m². Editar el contorno no mueve el acceso. En precisión aproximada, la ficha y la fotografía no revelan el punto de entrada.

### Qué se posterga

Se aplazan el inventario agregado del loteo y cualquier representación derivada de video. La parcela sugerida no se considera comprobación catastral.

**Para incorporarlo.** Para sumar disponibilidad agregada definir primero qué lotes pertenecen al conjunto y qué estados computan. D04 debe precisar superficie, derechos y precisión pública.

### Reglas que aplican

RN05, RN08, RN10, RN11, RN12, RN17, RN30, RN37, RN38, RN39, RN42, RN48. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### Operaciones de la API

E03_01, E03_02, E03_03. Contrato en [API](04-API.md).

### Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| ubicacion | agencia_id | agencia | id |
| ubicacion | agencia_id, revision_id | revision | agencia_id, id |
| ubicacion | agencia_id, entrada_confirmada_por | membresia | agencia_id, id |
| ubicacion | agencia_id, validado_por | membresia | agencia_id, id |
| permiso_precision | agencia_id | agencia | id |
| permiso_precision | agencia_id, revision_id | revision | agencia_id, id |
| permiso_precision | agencia_id, responsable_id | membresia | agencia_id, id |
| permiso_precision | agencia_id, revocada_por | membresia | agencia_id, id |

### Estados y recorrido

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Sin_punto : crear revisión
    Sin_punto --> Aproximada : situar zona
    Aproximada --> Propuesta : proponer entrada
    Propuesta --> Exacta : confirmar precisión
    Propuesta --> Propuesta : corregir candidato
    Exacta --> Aproximada : reducir precisión
```

| Desde | Hacia | Acción | Actor | Condición |
| --- | --- | --- | --- | --- |
| Inicio | Sin punto | crear revisión | R O S | La ubicación queda pendiente. |
| Sin punto | Aproximada | situar zona | R O S | La agencia elige una zona independiente de las coordenadas privadas. |
| Aproximada | Propuesta | proponer entrada | R O S | Guardar candidato sin habilitar indicaciones. |
| Propuesta | Exacta | confirmar precisión | R | R confirma entrada con permiso_precision vigente y coincidente. Navegación y difusión requieren permisos separados. |
| Propuesta | Propuesta | corregir candidato | R O S | Sólo si no existe permiso registrado. Si ya existe, R reemplaza el borrador. |
| Exacta | Aproximada | reducir precisión | R | En una ficha vigente, R primero activa proteger_ubicacion y corta acceso. Confirmar zona independiente en nueva revisión antes de volver a mostrar. |

### Historias de origen y límite de S6

| ID | Historia de origen | Tratamiento | Límite del piloto | Tareas |
| --- | --- | --- | --- | --- |
| HU09 | Como operador quiero indicar un paraje para mostrar la zona sin entregar el punto privado. | En piloto | Sólo zona autorizada. Nunca divulgar coordenadas privadas. | B22 |
| HU10 | Como visitante quiero reconocer si puedo usar la ubicación para llegar. | En piloto | Navegación exacta únicamente con entrada confirmada y permitida por R. | B23 |
| HU11 | Como operador quiero continuar la localización si falla la fuente externa. | En piloto | Admitir corrección manual sin deducir entrada o superficie de los dibujos. | B22 |
| HU36 | Como visitante quiero ver cuántos lotes figuran disponibles. | Postergada | No habilitar esta función en el piloto. | — |
| HU37 | Como operador quiero preparar material sin modificar por accidente las indicaciones de llegada. | Parcial | La entrada autorizada es independiente del contorno. | B08, B23 |
| HU38 | Como integrante de la agencia quiero confirmar el terreno antes de difundirlo. | Parcial | Confirmar cada fracción y su superficie. Sin generar piezas. | B08, B24, B25 |

### Trabajo propio y compartido

Tareas: B05, B08, B12, B11, B16, B17, B18, B20, B21, B22, B23, B24, B25, B76, B77, B78, B27, B28, B29, B32, B33, B34, B35, B89, B90, B38, B81, B82, B94, B57, B59. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR08, PR09, PR11, PR23, PR41, PR42, PR46, AC6, AC7. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D04, D05, D07, D08, D10, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).

## E04 · Catálogo y respuesta comercial · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**Catálogo y respuesta** · R01–R02 · R09–R11 · R14 · 265 h propias · USD 7.980 de equipo.

Encontrar una oferta y preparar desde el teléfono una respuesta correcta. La prueba acaba al poder copiar el texto revisado y el enlace sin contactar al comprador.

El esfuerzo corresponde a los trabajos cuyo titular es E04. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

Preparar, revisar y habilitar el mismo texto de hasta 2.000 caracteres. Probar caducidad tras la recuperación y medir hasta la primera habilitación correcta.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| N06 | B57, B61, B63, B64 | X55–57, W18–19, W34–38, U12–14, U40–43 |
| F05 | B29, B32, B33, B34 | PR22 y PR11 |
| F06 | B38, B94, B57 | AC7 y PR46 |
| F08 | B37, B38, B57 | PR10 y K26–35 |

Resolución · Participación · Aceptación

### Aplicación de los supuestos

Buscar por la misma clase de superficie, topes literales y bases compatibles. Comparar USD y ARS por separado. Preparar texto y enlace desde una versión elegible, sin pedido ni datos de compradores.

R u O revisan antes de copiar. Una reserva visible conserva el estado y bloquea la oferta. La acción de salida relee el primario. Cancelar no abre un canal. Medir hasta la primera habilitación correcta por E04_06.

**Caso de control S6** · Un campo de 50 ha a USD 2.000 por ha entra con USD 100.000 de tope y queda fuera de «más de 50 ha». Una reserva desde otro teléfono invalida el texto. La copia anterior que ya salió del sistema no es recuperable.

### Quién puede intervenir

V accede al catálogo del entorno aislado sin iniciar sesión en el panel. R y O pueden preparar una respuesta propia y revalidarla. S y P no adquieren capacidad de respuesta por su rol.

### Recorrido del piloto

1. **Buscar.** Filtrar por tipo, operación, superficie, zona y presupuesto. Aplicar extremos literales, moneda y bases compatibles. Usar cursor con el mismo orden y filtros. Por defecto 25 resultados, máximo 100. Descartar respuestas tardías.
2. **Abrir ficha o QR.** Resolver agencia y referencia por índice. Mostrar sólo revisión vigente. Reserva o cierre dejan antecedente mínimo. Oculta o borrador da 404 y retirada 410. No sustituir la propiedad ni revelar precio privado.
3. **Preparar.** R u O envían oferta_id y version_oferta, sin pedido. Registrar actor y revisión. Recomponer el texto, la referencia y el enlace. Permitir sólo saludo genérico sin datos personales.
4. **Copiar o cancelar.** Antes de copiar, volver al primario y verificar vigencia, versión, derechos y disponibilidad. Si hay cambios, descartar el texto y preparar de nuevo. Cancelar omite texto y enlace. Nunca abrir mensajería en el ensayo.
5. **Medir.** Registrar tiempo hasta la respuesta correcta y fallos por caso anónimo. Un mapa caído permite lista si la base está vigente. Sin comprobación fiable interrumpir la respuesta.

**Ejemplo de aceptación.** Un campo de 50 ha a USD 2.000 por ha queda fuera de USD 5.000 y entra con USD 100.000. Una reserva en otro teléfono durante la redacción bloquea la copia anterior.

### Qué se posterga

No hay envío real, destinatario, pedido guardado, similares, recomendador, seguimiento o registro de entrega. CDN y caché Redis quedan sujetos a decisiones posteriores.

**Para incorporarlo.** Antes de reactivar canales o pedidos exigir D06, control de baja B44 y pruebas de revocación. La reserva comercial y el límite de precio deben verificarse en los canales futuros.

### Reglas que aplican

RN01, RN02, RN10, RN12, RN14, RN15, RN16, RN17, RN18, RN19, RN20, RN21, RN22, RN23, RN24, RN30, RN32, RN34, RN38, RN48, RN49. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### Operaciones de la API

E04_01, E04_02, E04_03, E04_04, E04_05, E04_06. Contrato en [API](04-API.md).

### Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| preparacion | agencia_id | agencia | id |
| preparacion | agencia_id, oferta_id | oferta | agencia_id, id |
| preparacion | agencia_id, actor_id | membresia | agencia_id, id |
| preparacion | agencia_id, oferta_id, revision_id | revision | agencia_id, oferta_id, id |

### Estados y recorrido

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Preparada : revisar oferta
    Preparada --> Habilitada : copiar
    Preparada --> Cancelada : cancelar
    Preparada --> Caducada : cambio o vencimiento
    Habilitada --> Caducada : cambio o vencimiento
```

| Desde | Hacia | Acción | Actor | Condición |
| --- | --- | --- | --- | --- |
| Inicio | Preparada | revisar oferta | R O | Oferta elegible y versión coincidente. Texto generado desde la ficha. |
| Preparada | Habilitada | copiar | R O | Releer en primario. Texto significativo idéntico de hasta 2.000 caracteres y enlace igual a la URL revisada. |
| Preparada | Cancelada | cancelar | R O | Omitir texto y enlace. Sin aviso ni salida. |
| Preparada | Caducada | cambio o vencimiento | Sistema | Denegar el texto anterior y solicitar otra preparación. |
| Habilitada | Caducada | cambio o vencimiento | Sistema | Pérdida de vigencia tras habilitar. E04_05 proyecta caducada sin contenido. La copia previa no se reproduce. |

### Historias de origen y límite de S6

| ID | Historia de origen | Tratamiento | Límite del piloto | Tareas |
| --- | --- | --- | --- | --- |
| HU01 | Como integrante de Romero quiero reutilizar la ficha para responder sin volver a reunir fotos y datos. | Parcial | R u O preparan texto y enlace verificados para copiar o cancelar. No abrir canales. | B33, B37, B39, B61, B63 |
| HU02 | Como integrante de la inmobiliaria quiero ubicar y clasificar mi inventario para poder mostrarlo en conjunto. | En piloto | Clasificar once referencias y conservar la ocultación ante cualquier duda. | B18, B25, B34, B35, B39, B56, B61, B63 |
| HU15 | Como comprador quiero encontrar propiedades de un grupo en el mapa. | En piloto | Sólo fracciones elegibles, sin stock calculado a partir del conjunto. | B34, B35 |
| HU16 | Como visitante quiero consultar alternativas desde el detalle. | Postergada | No habilitar esta función en el piloto. | — |
| HU17 | Como comprador quiero saber qué significa superar una superficie. | En piloto | Aplicar el comparador literal y la clase de superficie correcta en mapa y lista. | B34 |
| HU18 | Como visitante quiero iniciar una consulta sin tener que describir el inmueble. | Parcial | Referencia y contacto institucional de prueba. Sin alta ni envío. | B33 |
| HU19 | Como comprador quiero llevar una copia de la propiedad. | Parcial | Impresión pública sólo de una oferta elegible y QR estable sin redirección. | B36 |
| HU20 | Como interesado quiero saber cuándo debo preguntar el valor. | En piloto | Consulta explícita. No tratar un importe pendiente como «a consultar». | B05, B20, B33 |
| HU21 | Como vendedor quiero responder con los datos y el enlace ya reunidos. | Parcial | Copia local con revisión manual. Sin destinatario ni canal. | B07, B37 |
| HU22 | Como vendedor quiero evitar mandar como oferta una propiedad ya cerrada. | Parcial | Releer en el primario antes de copiar. Una reserva o cambio invalida el texto previo. | B06, B07, B38 |
| HU23 | Como operador quiero revisar el destinatario antes del envío. | Postergada | No se recibe ni revisa destinatario en esta prueba. | — |

### Trabajo propio y compartido

Tareas: B01, B02, B05, B08, B06, B07, B12, B13, B14, B16, B17, B20, B21, B22, B23, B77, B78, B86, B88, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B89, B90, B37, B38, B39, B81, B54, B55, B93, B94, B56, B57, B61, B63, B64. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR03, PR04, PR08, PR10, PR11, PR14, PR24, PR39, PR40, PR41, PR42, PR43, PR45, PR46, AC2, AC7. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D06, D04, D05, D07, D08, D10, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).

### Procedimientos conservados y actualizados

#### Precisión N06 · Cronometraje y jornadas

Registrar las referencias originales sin alterarlas. El libro compara una clave calculada en mayúsculas. Convierte tabulación, salto de línea, retorno, U+0085, U+00A0 y U+202F en espacios normales. Elimina U+200B, U+200C, U+200D, U+2060 y U+FEFF. Recorta los extremos y reduce espacios interiores consecutivos. No se alteran las fechas, los números de ronda ni los registros de origen.

Casos S conserva la referencia y T calcula la clave. P exige una sola ocurrencia entre T7:T18. Si dos claves coinciden se excluyen las dos filas hasta corregir la evidencia, sin decidir automáticamente cuál era la válida. En Jornadas, F es el folio, J la clave y H comprueba su unicidad en J7:J36. Una jornada duplicada o inválida impide evaluar. En Intentos, K requiere contenido y desde la segunda ronda S exige motivo en las dos filas. Una justificación puede repetirse. Se conserva la comparación de cada inicio contra todos los fines previos del mismo código.

Se exige clave no vacía. Para folios, si la normalización cambia la longitud, se pide revisar la entrada original. Un espacio interior no separable puede conservar la longitud y por eso la comparación se realiza sobre la clave, incluso en ese caso. Los controles no prueban equivalencia semántica de dos nombres de expediente. Una duda se concilia con la bitácora. Conservar la versión anterior y repetir ambos métodos cuando cambie la consigna. Un incidente crítico prevalece y detiene el ensayo.

## E05 · Disponibilidad y operaciones · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**Disponibilidad y cierres** · R01 · R08 · R10–R13 · 94 h propias · USD 2.875 de equipo.

Conservar un único estado comercial por negocio y hacer que una reserva, un cierre o una baja interrumpan inmediatamente una respuesta obsoleta.

El esfuerzo corresponde a los trabajos cuyo titular es E05. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

La reserva no se libera al proteger ni ante un rechazo de la sucesora. Conciliar E05_02 con ID de reserva y versión resultante de la oferta.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| F03 | B11, B22, B32, B94 | PR23, PR22, PR46 y K04–11 |
| F05 | B29, B32, B33, B34 | PR22 y PR11 |

Resolución · Participación · Aceptación

### Aplicación de los supuestos

R u O reservan al confirmar de forma explícita. La reserva no expira sola. R libera con motivo y puede ocultar de inmediato. Antes de retirar, resolver la reserva.

Para el ensayo interno se contempla cierre directo documentado por R, sin inventar reserva. Si la hay se consume en la misma transacción. La referencia al respaldo queda en el acta externa de prueba. D05 debe ratificar el procedimiento.

**Caso de control S6** · Probar venta directa por USD 12.500,00. R ve el monto normalizado y O sólo el historial autorizado. Al reofertar en alquiler, la referencia original conserva el cierre y el nuevo negocio parte de un borrador.

### Quién puede intervenir

R y O consultan el historial comercial básico y pueden reservar. Sólo R libera, cierra, consulta o corrige importes privados y reoferta. El visitante no recibe precios de cierre.

### Recorrido del piloto

1. **Reservar.** Exigir oferta publicada y disponible, confirmación explícita, clave de idempotencia y versión. Dos reservas paralelas no pueden prosperar. La reserva activa no vence automáticamente.
2. **Liberar.** R aporta motivo y confirma la reserva pertinente. Recuperar disponibilidad sin cambiar la visibilidad. Resolver la reserva antes de una retirada definitiva.
3. **Cerrar.** Validar fecha y operación. Consumir la reserva si existe. Ensayar cierre directo sólo en publicada disponible y respaldado, pendiente de ratificar en D05. Registrar por separado el importe privado opcional sólo en ventas.
4. **Corregir o volver a ofrecer.** Una corrección agrega versión con motivo. El nuevo negocio recibe referencia nueva, precio pendiente y estado de borrador. Mantener la venta previa y el enlace anterior.
5. **Conciliar.** Si se pierde la respuesta, consultar ET_01 antes de repetir. Un reintento con idéntica clave y contenido recupera el resultado. Reutilizar la clave con otro contenido causa conflicto.

**Ejemplo de aceptación.** Una venta por USD 12.500,00 se confirma como 12500.00. Al reofertar en alquiler se conserva la venta. El operador puede comprobar que hay cierre sin acceder al importe privado.

### Qué se posterga

Se difieren informes comerciales y cruces con interesados, sin eliminar el hecho histórico. El piloto no cobra señas ni gestiona vencimiento automático.

**Para incorporarlo.** Confirmar en D05 los cierres directos y el texto que puede exhibirse al reservar. Para rehabilitar el panel, probar períodos y autorización sin duplicar ventas.

### Reglas que aplican

RN13, RN15, RN16, RN23, RN25, RN26, RN27, RN40, RN42, RN48. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### Operaciones de la API

E05_01, E05_02, E05_03, E05_04, E05_05, E05_06, E05_07, E05_08. Contrato en [API](04-API.md).

### Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| reserva | agencia_id | agencia | id |
| reserva | agencia_id, oferta_id | oferta | agencia_id, id |
| reserva | agencia_id, responsable_id | membresia | agencia_id, id |
| reserva | agencia_id, final_por | membresia | agencia_id, id |
| cierre | agencia_id | agencia | id |
| cierre | agencia_id, oferta_id | oferta | agencia_id, id |
| cierre | agencia_id, actor_id | membresia | agencia_id, id |
| importe_cierre | agencia_id | agencia | id |
| importe_cierre | agencia_id, cierre_id | cierre | agencia_id, id |
| importe_cierre | agencia_id, actor_id | membresia | agencia_id, id |
| cierre | agencia_id, oferta_id, reserva_id | reserva | agencia_id, oferta_id, id |

### Estados y recorrido

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Disponible : crear oferta
    Disponible --> Reservada : reservar
    Reservada --> Disponible : liberar
    Disponible --> Vendida : cierre directo
    Disponible --> Alquilada : cierre directo
    Reservada --> Vendida : vender
    Reservada --> Alquilada : alquilar
```

| Desde | Hacia | Acción | Actor | Condición |
| --- | --- | --- | --- | --- |
| Inicio | Disponible | crear oferta | R O S | Empieza en borrador. Por sí sola la disponibilidad no permite ofrecer. |
| Disponible | Reservada | reservar | R O | Publicación vigente, confirmación expresa y una reserva activa como máximo. Sin vencimiento automático. |
| Reservada | Disponible | liberar | R | Cerrar reserva con motivo. Una oferta oculta sigue oculta. |
| Disponible | Vendida | cierre directo | R | Sólo desde Publicada con respaldo externo, tipo compatible y fecha no futura. En borrador, oculta o retirada, denegar cierre directo. |
| Disponible | Alquilada | cierre directo | R | Sólo desde Publicada con respaldo externo, tipo compatible y fecha no futura. En borrador, oculta o retirada, denegar cierre directo. |
| Reservada | Vendida | vender | R | En Publicada u Oculta con tipo compatible, consumir reserva y cerrar en una transacción. No desocultar. |
| Reservada | Alquilada | alquilar | R | En Publicada u Oculta con tipo compatible, consumir reserva y cerrar en una transacción. No desocultar. |

### Estado de la reserva

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Activa : reservar
    Activa --> Liberada : cancelar
    Activa --> Consumida : cerrar
```

| Desde | Hacia | Acción | Actor | Condición |
| --- | --- | --- | --- | --- |
| Inicio | Activa | reservar | R O | La misma transacción cambia disponible a reservada. |
| Activa | Liberada | cancelar | R | Motivo y fecha. La oferta vuelve a disponible. |
| Activa | Consumida | cerrar | R | El cierre histórico referencia esta reserva. |

### Historias de origen y límite de S6

| ID | Historia de origen | Tratamiento | Límite del piloto | Tareas |
| --- | --- | --- | --- | --- |
| HU24 | Como vendedor quiero registrar una reserva para informar al equipo. | En piloto | R u O confirman. Sólo R libera con motivo. Sin vencimiento automático. | B04, B30 |
| HU25 | Como integrante de la agencia quiero registrar correctamente la venta para consultar el total. | Parcial | Sólo R cierra y consulta el importe privado de venta, sin tablero ni total mensual. Cierre directo documentado en ensayo. | B03, B31 |
| HU26 | Como operador quiero conocer el efecto de volver a ofrecer una propiedad. | En piloto | R reoferta con referencia nueva y mantiene el cierre anterior. O consulta el historial permitido sin monto privado. | B04, B31 |

### Trabajo propio y compartido

Tareas: B01, B03, B04, B06, B07, B12, B11, B84, B16, B17, B18, B20, B21, B22, B78, B87, B88, B28, B29, B30, B31, B32, B33, B34, B36, B89, B37, B38, B39, B81, B82, B48, B54, B55, B92, B93, B94, B56, B57, B59. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR05, PR06, PR07, PR10, PR22, PR40, PR43, AC9. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D06, D04, D05, D07, D08, D10, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).

## E06 · Interesados y seguimiento · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**CRM deshabilitado** · R03–R04 · R10–R13 · controles · 0 h propias · USD 0 de equipo.

Excluir personas, preferencias persistentes y avisos de la prueba. Conservar las conversiones de superficie y precio que el catálogo necesita para responder.

El esfuerzo corresponde a los trabajos cuyo titular es E06. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

Verificar ambos límites monetarios sobre los valores exactos y excluir el exceso de lista, mapa, QR y ficha. Preservar la muestra por tipo.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| N06 | B57, B61, B63, B64 | X55–57, W18–19, W34–38, U12–14, U40–43 |
| F05 | B29, B32, B33, B34 | PR22 y PR11 |

Resolución · Participación · Aceptación

### Condiciones de S6

El piloto excluye pedido, destinatario, teléfono, saludo y apertura de canales en E04_06. Deben fallar los cuerpos adicionales incluso al cancelar. Verificar que no queden datos personales en trazas, almacenamiento o actividad. La búsqueda usa las reglas numéricas de [E04](03-Modulos.md) sin perfilado. RN31 y RN33 permanecen inactivas.

### Aplicación de los supuestos

El CRM sigue deshabilitado. La muestra usa consultas reconstruidas sin identidad ni mensajes originales. Definir custodia, acceso, fecha de retiro y constancia por conjunto antes de usar material autorizado.

Mantener las conversiones y el cálculo rural en E02 y E04. D06 limitada no autoriza captar ni recontactar. RN31 y RN33 no se cargan para ejecutar coincidencias o avisos.

**Caso de control S6** · Una búsqueda de campo por 28,5 ha utiliza el equivalente de 285.000 m². Rechazar la preparación con pedido o teléfono, sin alta de persona, seguimiento ni alerta.

### Quién puede intervenir

Ningún perfil crea o consulta interesados en este entorno. Producto y Romero acuerdan una muestra anonimizada. El asesor trabaja con filtros temporales y referencias de propiedades.

### Recorrido del piloto

1. **Preparar la muestra.** Usar códigos de caso sin nombres, teléfonos, conversaciones, claves de contacto ni identificadores reversibles. D06 cubre aquí sólo permiso de uso, custodia y anonimización.
2. **Buscar sin crear pedidos.** Aplicar límites con decimales, superficie homóloga, base y moneda. La selección temporal no se convierte en pedido ni se asocia a un comprador.
3. **Comprobar el bloqueo.** Verificar que la API, la interfaz y el trabajador no permiten altas, recontacto, cruces o marcas. Rechazar pedido_id aunque se lo suministre por fuera de la interfaz.
4. **Recuperar más adelante.** Preparar B40–B43 en aislamiento. Completar D06 y B44 antes de usar datos de interesados. Validar RN31 y RN33 en sombra y repetir concurrencia, idempotencia y anulación por baja.

**Ejemplo de aceptación.** Un intento de preparar una ficha con pedido_id se rechaza por formato. La misma búsqueda sin pedido funciona y no crea filas de seguimiento.

### Qué se posterga

B40–B47, B79 y B80. Quedan pendientes el CRM, las búsquedas guardadas, responsable y próxima acción, recontactos, coincidencias y rebajas. B48, B81 y B82 sólo se prueban en recorridos habilitados.

**Para incorporarlo.** B44 sigue siendo P0 si se usan contactos. Si Romero necesita datos reales, detener ese uso, completar consentimiento, retención, baja y cancelación de pendientes y reestimar el piloto.

### Reglas que aplican

RN02, RN23, RN24, RN28, RN29, RN30, RN31, RN32, RN33, RN44, RN45. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### API y permisos

Sin API en este perfil. Comprobar exclusión en AC1.

### Operaciones excluidas

| ID | Tratamiento | Función |
| --- | --- | --- |
| E06_01 | Postergada | Buscar contactos |
| E06_02 | Postergada | Registrar interesado |
| E06_03 | Postergada | Leer el contacto |
| E06_04 | Postergada | Registrar autorización o baja |
| E06_05 | Postergada | Abrir una búsqueda |
| E06_06 | Postergada | Filtrar solicitudes |
| E06_07 | Postergada | Consultar solicitud |
| E06_08 | Postergada | Corregir, pausar o cerrar |
| E06_09 | Postergada | Explicar coincidencias |
| E06_10 | Postergada | Revisar avisos |
| E06_11 | Postergada | Leer aviso |
| E06_12 | Postergada | Confirmar o descartar aviso |

### Estados y recorrido

```mermaid
flowchart TD
  A["Consulta de ensayo"] --> B{"Contiene pedido o destinatario"}
  B -->|Sí| X["Rechazar el formato sin efecto comercial"]
  B -->|No| C["Filtrar en E04 con RN17, RN30 y RN32"]
  C --> D["Revalidar antes de copiar"]
  D --> E["Sin alta de contacto ni aviso"]
```

### Historias de origen y límite de S6

| ID | Historia de origen | Tratamiento | Límite del piloto | Tareas |
| --- | --- | --- | --- | --- |
| HU27 | Como operador quiero anotar una llamada para encontrar opciones más tarde. | Postergada | No habilitar esta función en el piloto. | — |
| HU28 | Como operador quiero registrar qué tipo de operación pide el interesado. | Postergada | No habilitar esta función en el piloto. | — |
| HU29 | Como miembro del equipo quiero retirar un interesado que pide dejar de figurar. | Postergada | No habilitar esta función en el piloto. | — |
| HU30 | Como asesor quiero ver los avisos pendientes para organizar mi trabajo. | Postergada | No habilitar esta función en el piloto. | — |
| HU31 | Como asesor quiero interpretar bien el presupuesto al ofrecer campos. | Parcial | Conversión exacta y filtros comparables sin guardar búsquedas de compradores. | B05, B20, B34 |
| HU32 | Como vendedor quiero marcar a quién ya avisé para quitar un pendiente. | Postergada | No habilitar esta función en el piloto. | — |

### Trabajo propio y compartido

Tareas: B01, B02, B05, B06, B13, B17, B20, B29, B32, B33, B34, B89, B90, B37, B38, B39, B81, B60a, B56, B60b, B57, B59, B61, B63, B64. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR11, PR24, PR38, AC1, AC2. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D06, D04, D05, D07, D08, D10, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).

### Aplicación operativa de la revisión

Los casos de reloj y filtros no habilitan contacto, pedido ni aviso. Mantener el retiro de muestras bajo RN28 y verificar exclusiones mediante AC1.

## E07 · Contenido y archivos · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**Fotos y derechos** · R07–R09 · R11–R13 · 106 h propias · USD 3.255 de equipo.

Preparar fotos de una oferta sin exponer el original ni conservar una copia pública tras una revocación.

El esfuerzo corresponde a los trabajos cuyo titular es E07. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

Probar corte de descargas tras baja y reactivación. Verificar el origen de la foto y conservar los derechos comprobados tras restaurar.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| F01 | B76, B57, B59, B61 | U20–22, U32–38, L15–16 y L21 |
| F02 | B16, B32, B33, B57 | AC4 y PR03 |
| F06 | B38, B94, B57 | AC7 y PR46 |

Resolución · Participación · Aceptación

### Aplicación de los supuestos

Preparar originales privados y derivados sin ubicación incrustada. La revisión puede presentarse sin imágenes si la difusión textual está autorizada. Los derechos sobre cada foto siguen siendo independientes.

R decide sobre el permiso de copia. Si se revoca la única imagen, cortar todas las descargas controladas y reevaluar la elegibilidad del texto. Nunca sustituir la copia por el original.

**Caso de control S6** · Una revocación durante el procesamiento invalida el intento anterior. Una ficha elegible con autorización textual conserva sus datos sin mostrar esa foto. Si se revocó la difusión de la oferta, ocultar la ficha.

### Quién puede intervenir

R, O y S asignado cargan y revisan imágenes privadas. Sólo R autoriza o revoca. V solicita una copia depurada desde el contexto de una ficha elegible.

### Recorrido del piloto

1. **Recibir una foto.** Validar revisión de origen, formato y tamaño, registrar el objeto privado y encolar una sola tarea por clave. Un 201 acredita recepción. La imagen sigue pendiente hasta completar el procesamiento.
2. **Procesar.** Reclamar mediante intento creciente y vencimiento. Derivar una copia que no exponga metadatos de ubicación. Verificar agencia, origen, intento y ausencia de baja antes de confirmar la copia técnica.
3. **Autorizar y ordenar.** R confirma el derecho de difusión. Verificar portada, orden, unicidad y máximo de 30 fotos por revisión. Una copia pendiente o revocada no cuenta como imagen apta para difusión.
4. **Revocar.** Cortar futuras descargas por direcciones controladas, incluso las antiguas. Si se pierde la última imagen, servir únicamente texto cuando esté autorizado y permanezca elegible. Una copia ya descargada no puede recuperarse a distancia.

**Ejemplo de aceptación.** Un trabajador recibe una tarea y luego pierde la concesión. Si se revocó el permiso antes de terminar, ni el primer intento ni el segundo pueden habilitar la foto.

### Qué se posterga

B58, B62 y B65 quedan como opción separada. No se crea, guarda ni exporta una plantilla de video. B99 no incluye archivos revocables y sigue fuera del piloto.

**Para incorporarlo.** Antes del video, confirmar D09, revisar derechos y vigencia de la pieza y ejecutar PR15. La aprobación de una foto no autoriza otro formato automáticamente.

### Reglas que aplican

RN08, RN14, RN15, RN23, RN34, RN35, RN36, RN38, RN49. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### Operaciones de la API

E07_01, E07_02, E07_03, E07_04, E07_05. Contrato en [API](04-API.md).

### Operaciones excluidas

| ID | Tratamiento | Función |
| --- | --- | --- |
| E07_06 | Opcional | Probar plantilla vertical |
| E07_07 | Opcional | Revisar plantilla |
| E07_08 | Opcional | Exportar video revisado |

### Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| archivo | agencia_id | agencia | id |
| archivo | agencia_id, actor_id | membresia | agencia_id, id |
| foto_revision | agencia_id | agencia | id |
| foto_revision | agencia_id, revision_id | revision | agencia_id, id |
| foto_revision | agencia_id, archivo_id | archivo | agencia_id, id |
| archivo | agencia_id, revision_origen_id | revision | agencia_id, id |

### Estados y recorrido

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Pendiente : cargar
    Pendiente --> Listo : procesar
    Pendiente --> Fallido : fallar
    Listo --> Autorizado : autorizar
    Autorizado --> Revocado : revocar
    Listo --> Revocado : revocar
    Pendiente --> Revocado : revocar
```

| Desde | Hacia | Acción | Actor | Condición |
| --- | --- | --- | --- | --- |
| Inicio | Pendiente | cargar | R O S | Guardar original privado en espera de verificación. |
| Pendiente | Listo | procesar | Sistema | Validar formato, saneamiento, revisión de origen, intento y ausencia de baja. El derivado sigue privado. |
| Pendiente | Fallido | fallar | Sistema | Indicar archivo afectado. El reintento de transferencia conserva su clave. |
| Listo | Autorizado | autorizar | R | Registrar derecho sobre la copia. Requiere además ficha elegible para entregar. |
| Autorizado | Revocado | revocar | R | Denegar cualquier nueva descarga en todas las revisiones vinculadas. Un nuevo permiso exige otro archivo. |
| Listo | Revocado | revocar | R | Descartar la copia con acción revocar, sin haberla difundido. |
| Pendiente | Revocado | revocar | R | Cancelar en curso con evidencia. Incrementar versión y anular confirmación, reintento y descarga. |

### Historias de origen y límite de S6

| ID | Historia de origen | Tratamiento | Límite del piloto | Tareas |
| --- | --- | --- | --- | --- |
| HU33 | Como operador quiero reutilizar la propiedad para armar un post. | Opcional | Video fuera del alcance. | — |
| HU34 | Como responsable de la agencia quiero evitar anuncios comerciales incorrectos. | Parcial | Fotos autorizadas o ficha textual autorizada. No producir video. | B26 |
| HU35 | Como editor quiero saber si mis cambios quedaron guardados. | Opcional | Video fuera del alcance. | — |

### Trabajo propio y compartido

Tareas: B01, B08, B06, B12, B16, B17, B18, B21, B22, B23, B76, B77, B78, B86, B88, B26, B27, B28, B29, B32, B33, B89, B37, B38, B81, B82, B54, B93, B94, B56, B57, B59, B61. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR01, PR10, PR14, PR21, PR29, PR36, PR37, PR38, PR39, PR45, PR46, AC1, AC8. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D04, D05, D07, D08, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).

## E08 · Panel de control · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**Historial sin tablero** · R08 · R11–R14 · controles · 0 h propias · USD 0 de equipo.

Conservar los hechos de negocio necesarios para comprobar una reserva, una publicación o un cierre. Registrar la evaluación comercial fuera del sistema.

El esfuerzo corresponde a los trabajos cuyo titular es E08. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

Conciliar el comando, la actividad y la revisión previa del relevo. Mantener la evidencia de tiempos e intentos sin datos de compradores.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| N06 | B57, B61, B63, B64 | X55–57, W18–19, W34–38, U12–14, U40–43 |
| F03 | B11, B22, B32, B94 | PR23, PR22, PR46 y K04–11 |
| F04 | B12, B21, B29, B57 | AC6 y K01–03 |
| F07 | B11, B29, B32 | AC6, AC9 y K12–25 |

Resolución · Participación · Aceptación

### Condiciones de S6

El historial conserva una corrección de venta como una versión adicional con motivo. No replicar importes en actividad. Las 43 pruebas y los intentos de D10 pertenecen al control de ensayo externo. Registrar cada intento, incluso fallido, con el mismo código, orden y versión. Las comparaciones en sombra no generan hechos comerciales.

### Aplicación de los supuestos

Conservar la actividad y el historial sin habilitar el panel comercial. Registrar intentos, fallos, medianas y minutos de ambos equipos en el control externo. El diagnóstico de RN08 en sombra no es actividad comercial.

Proponer 30 % de reducción con doce pares, sin aumento de errores y con ahorro combinado. Un incidente crítico detiene la prueba. B64 exige decisión humana sobre valor y pago.

**Caso de control S6** · Con medianas de 100 y 60 segundos mejora el tiempo un 40 %. Si hay 24 errores extra y una hora más de asistencia, corresponde revisar. Son números de ejemplo y no resultados del piloto.

### Quién puede intervenir

El backend registra los hechos. R consulta cierres e importes mediante E05 según permiso. Producto y Romero registran los casos anónimos. Ningún perfil dispone del panel comercial.

### Recorrido del piloto

1. **Registrar un cambio.** Guardar el hecho junto al comando y al recurso en una única transacción. No generar actividad comercial por una medición de prueba, cálculo en sombra o intento abortado.
2. **Verificar el historial.** Un nuevo negocio no reescribe el anterior. Comprobar reservas y cierres desde E05. Preservar actor, referencia, fecha y secuencia sin duplicar información privada.
3. **Separar monitoreo de negocio.** B92 mantiene indicadores y alertas operativas de saturación, fallas y reintentos. La caída del exportador de trazas no cambia el resultado comercial.
4. **Medir externamente.** Producto registra segundos, errores y minutos por equipo en la hoja de medición. Sin evidencia conservar el resultado pendiente. No extrapolar los doce casos al mercado.

**Ejemplo de aceptación.** Se corrige el importe de una venta y después se reoferta. El evento histórico sigue ligado al cierre. Un fallo de trazas no registra una segunda venta ni un abono.

### Qué se posterga

B49 y B50 quedan pendientes. No hay indicadores comerciales, listas de pendientes, feed de actividad ni desgloses mensuales. No se implementan comparaciones generales de demanda.

**Para incorporarlo.** Antes del panel comercial, definir períodos y zona horaria, proteger importes, acordar qué significa pendiente y repetir PR16, PR17 y las pruebas adaptadas sobre el panel.

### Reglas que aplican

RN02, RN03, RN26, RN40, RN41, RN42, RN47. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### API y permisos

Sin API en este perfil. Comprobar exclusión en AC1.

### Operaciones excluidas

| ID | Tratamiento | Función |
| --- | --- | --- |
| E08_01 | Postergada | Consultar indicadores |
| E08_02 | Postergada | Abrir pendientes |
| E08_03 | Postergada | Consultar hechos recientes |
| E08_04 | Postergada | Desglosar cierres históricos |

### Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| actividad | agencia_id | agencia | id |
| actividad | agencia_id, comando_id | comando | agencia_id, id |
| actividad | agencia_id, actor_id | membresia | agencia_id, id |

### Estados y recorrido

```mermaid
flowchart TD
  A["Mutación autorizada"] --> B["Transacción del dominio y comando"]
  B -->|Confirmada| C["Hecho interno en actividad"]
  B -->|Abortada| D["Sin hecho comercial parcial"]
  E["Comparación con la planilla"] --> F["Registro externo de casos"]
  F --> G["Decisión humana B64"]
```

### Historias de origen y límite de S6

| ID | Historia de origen | Tratamiento | Límite del piloto | Tareas |
| --- | --- | --- | --- | --- |
| HU39 | Como integrante de la inmobiliaria quiero saber qué ventas carecen de importe. | Postergada | No habilitar esta función en el piloto. | — |
| HU40 | Como responsable quiero interpretar la demanda por tipo. | Postergada | No habilitar esta función en el piloto. | — |
| HU41 | Como integrante del equipo quiero revisar lo último que se cambió. | Postergada | No habilitar esta función en el piloto. | — |

### Trabajo propio y compartido

Tareas: B03, B04, B09, B12, B11, B83, B85, B16, B17, B18, B21, B22, B23, B75, B76, B87, B29, B30, B31, B32, B91, B39, B82, B60a, B55, B92, B94, B60b, B57, B59, B61, B63, B64. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR05, PR07, PR30, PR35, PR37, PR44, AC1. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D06, D04, D05, D07, D08, D10, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).

## E09 · Operación asistida y portales · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**Operación manual** · R11 · R13 · R14 · 40 h propias · USD 1.180 de equipo.

Conciliar el inventario y controlar por fuera del producto las comunicaciones con cada portal. El ensayo debe poder volver a la fuente anterior sin reactivar bajas.

El esfuerzo corresponde a los trabajos cuyo titular es E09. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

Comparar las cinco actas y los dos lotes. Verificar la recuperación y el retorno manual por separado. Conservar la evidencia de referencia.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| N06 | B57, B61, B63, B64 | X55–57, W18–19, W34–38, U12–14, U40–43 |
| S5-A01 | B57, B59, B61, B63, B64 | W20, W33, U02–11, U44–45, L01–14 |
| F01 | B76, B57, B59, B61 | U20–22, U32–38, L15–16 y L21 |
| F06 | B38, B94, B57 | AC7 y PR46 |
| F09 | B57 | Inventario y procedencia |

Resolución · Participación · Aceptación

### Condiciones de S6

Operaciones registra cada baja por canal, hora, plazo, responsable, suplente y evidencia. B60a prepara la guía. B56 concilia la cartera. B60b demuestra retorno y antecede a AC3 en B57. B63 observa diez días completos. B64 revisa tiempos, errores, esfuerzo acumulado, acta de alta, abono y soporte tras el corte. Sin datos suficientes no emitir conclusión comercial.

### Aplicación de los supuestos

Dos canales simulados con titular, suplente, horario, plazo y evidencia individual. La guía incluye congelar, volver a la planilla conciliada y comprobar bajas antes de reanudar.

B56 coteja las once referencias. B60b comprueba el retorno antes de B57. B64 separa alta, abono y soporte con monto, moneda, periodicidad, condición y decisor todavía sin respuesta.

**Caso de control S6** · Si el canal 1 demuestra una baja y el 2 carece de comprobante, sólo el primero queda verificado. No se reactiva la ficha. Un canal sin titular permanece bloqueado.

### Quién puede intervenir

InmoRural prepara la guía y define los responsables junto con Romero. El operador demuestra alta, modificación y baja. Sólo el responsable acordado acredita un canal externo. Producto documenta la decisión comercial.

### Recorrido del piloto

1. **Preparar la guía.** B60a identifica fuente, referencia, canal, responsable, plazo y evidencia. Sin responsable, dejar fuera el canal. La prueba usa un registro de ensayo, sin publicar ni cambiar portales reales.
2. **Conciliar el inventario.** B56 compara once referencias, estados, permisos, importes, imágenes y fuentes. Los datos dudosos permanecen ocultos. No incorporar clientes o búsquedas.
3. **Ensayar el retorno.** B60b ejecuta la guía sobre el inventario conciliado y deja evidencia AC3 para B57. Verificar que ninguna retirada reaparezca al volver a la planilla.
4. **Decidir.** B64 revisa minutos de Romero y InmoRural, fallos, tiempos y condiciones de pago por alta, abono y asistencia. Registrar avanzar, ajustar o detener y la razón.

**Ejemplo de aceptación.** Un anuncio de ensayo aparece en dos canales. El cierre interno no acredita las bajas. Si sólo se documenta una, la otra sigue pendiente en la hoja manual.

### Qué se posterga

B51–B53, alta de anuncios, consultas por canal, comprobación automática, importación de personas, aplicación y reversión de lotes. No existe sincronización en el piloto.

**Para incorporarlo.** Antes de incorporar portales exigir D07 completa y PR18. Para importar pedidos exigir D06 completa, B44 y pruebas de duplicación y consentimiento. Repetir PR19, PR31 y PR45.

### Reglas que aplican

RN02, RN03, RN08, RN15, RN23, RN24, RN30, RN43, RN44, RN45, RN48, RN50. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### API y permisos

Sin API en este perfil. Comprobar exclusión en AC1.

### Operaciones excluidas

| ID | Tratamiento | Función |
| --- | --- | --- |
| E09_01 | Postergada | Asociar un aviso externo |
| E09_02 | Postergada | Revisar canales |
| E09_03 | Postergada | Ver anuncio |
| E09_04 | Postergada | Actualizar responsable y vínculo |
| E09_05 | Postergada | Acreditar el estado externo |
| E09_06 | Postergada | Ver comprobaciones |
| E09_07 | Postergada | Recibir planilla normalizada |
| E09_08 | Postergada | Revisar conciliación |
| E09_09 | Postergada | Resolver diferencia |
| E09_10 | Postergada | Aplicar una carga revisada |
| E09_11 | Postergada | Revertir altas sin cambios |

### Estados y recorrido

```mermaid
flowchart TD
  A["Guía B60a"] --> B["Conciliar once referencias en B56"]
  B --> C["Ensayar cada baja y el retorno en B60b"]
  C --> D{"Hay evidencia por canal"}
  D -->|No| E["Pendiente de verificación manual"]
  D -->|Sí| F["Registrar responsable y fecha"]
  E --> G["Documentar situación en AC3"]
  F --> G
```

### Historias de origen y límite de S6

| ID | Historia de origen | Tratamiento | Límite del piloto | Tareas |
| --- | --- | --- | --- | --- |
| HU42 | Como operador de InmoRural quiero mantener alineados los avisos de portales con las fichas de la inmobiliaria. | Parcial | Control manual de dos canales de ensayo con titular, suplente y evidencia independiente. | B60a, B60b, B64 |
| HU43 | Como visitante quiero dejar mis preferencias para que me contacten si aparece algo adecuado. | Postergada | No habilitar esta función en el piloto. | — |
| HU44 | Como inmobiliaria quiero conservar las búsquedas de mi planilla al cambiar de herramienta. | Postergada | Conciliar once referencias. No migrar personas, contactos ni pedidos. | — |

### Trabajo propio y compartido

Tareas: B01, B02, B05, B06, B12, B13, B84, B16, B17, B20, B21, B76, B78, B87, B88, B28, B29, B32, B33, B34, B89, B37, B38, B81, B48, B54, B60a, B55, B92, B93, B94, B56, B60b, B57, B59, B61, B63, B64. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR40, PR45, PR46, AC1, AC3. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D06, D04, D05, D07, D08, D10, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).

### Procedimientos conservados y actualizados

#### Precisión S5-A01 · Una firma puede quedar sin folio legible

Transcribir los cinco folios de Actas F7:F11 desde los documentos externos, sin fórmulas que copien la declaración de Candidata. Actas I calcula las claves. G compara cada una con la referencia correspondiente de Candidata D9, D10, D13, D15 o D16 y exige unicidad entre las cinco. La versión y las asignaciones de lote deben concordar. D17 exige dos referencias independientes y significativas, de Romero y del titular del servicio. Conservar las verificaciones de D12, B59, B60b y D10. La misma sección del mismo documento no vale como dos firmas.

Ejemplo de ensayo. Si el segundo folio es Acta15 seguido de U+200B y el primero es Acta15, o si el segundo sólo contiene U+200B, C15 queda en Pendiente y C24 en Falta evidencia sobre el resto de la base válida. No iniciar B63. Antes de aceptar B61, cotejar identidad, facultad, fecha, versión, alcance, vigencia y lotes de cada acta. C15 sólo invita a revisar. B64 sigue siendo una decisión humana.

### Controles específicos de R14-S6

#### Precisión F09 · La tabla de procedencia dirige a la versión anterior

Para implementar usar exclusivamente las vistas R14-S6 de esta carpeta. Las rutas y huellas de las entregas anteriores se conservan como antecedentes sin vigencia operativa. En caso de desacuerdo dentro de S6 detener el caso y corregir todas las vistas antes de aceptarlo. El inventario incluye cada archivo salvo el propio índice. Verificar la integridad del ZIP por archivo.

## ET · Servicios transversales · S6

[Índice](LEEME.md) · Revisión de consistencia · [Contrato del piloto](04-API.md) · [Modelo de datos](05-Datos.md) · [Plan](08-Plan-y-backlog.md)

**Plataforma y verificación** · R02–R13 · transversal · 564 h propias · USD 17.170 de equipo.

Conservar la arquitectura R3 necesaria para el piloto y probar que un fallo parcial no autoriza una respuesta incorrecta ni duplica efectos.

El esfuerzo corresponde a los trabajos cuyo titular es ET. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.

### Cambios y criterios de S6

La vigencia de S6, la conciliación interna, la recuperación y la verificación literal de RN08 son condiciones de salida. Ninguna fórmula sustituye la firma.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| N06 | B57, B61, B63, B64 | X55–57, W18–19, W34–38, U12–14, U40–43 |
| S5-A01 | B57, B59, B61, B63, B64 | W20, W33, U02–11, U44–45, L01–14 |
| F01 | B76, B57, B59, B61 | U20–22, U32–38, L15–16 y L21 |
| F02 | B16, B32, B33, B57 | AC4 y PR03 |
| F03 | B11, B22, B32, B94 | PR23, PR22, PR46 y K04–11 |
| F04 | B12, B21, B29, B57 | AC6 y K01–03 |
| F05 | B29, B32, B33, B34 | PR22 y PR11 |
| F06 | B38, B94, B57 | AC7 y PR46 |
| F07 | B11, B29, B32 | AC6, AC9 y K12–25 |
| F08 | B37, B38, B57 | PR10 y K26–35 |
| F09 | B57 | Inventario y procedencia |

Resolución · Participación · Aceptación

### Condiciones de S6

Conservar NGINX, web, API, trabajador y datos privados de R3. D02 identifica la ficha de carga antes de B93, con alertas probadas en B92. D08 exige metas y mediciones de pérdida, paso a manual y recuperación. B94 concilia cortes posteriores al respaldo y lote en API y trabajador antes de B57. D17 requiere dos conformidades válidas para la misma candidata. Ver [arquitectura y operación](07-Arquitectura.md).

### Aplicación de los supuestos

Preparar datos sintéticos y comprobar los ocho críticos antes de B10. Mantener la arquitectura R3 y RN08 embebida. Verificar la misma política en API y trabajador para cada agencia.

D08 exige objetivos y pruebas de pérdida, retorno manual y recuperación. D12 acepta sólo el lote verificado. D17 exige dos firmas expresas posteriores a B59 y B60b. Un supuesto nunca las reemplaza.

**Caso de control S6** · Si se probó la versión V7 y el entorno cambió a V8, reabrir regresión y aceptación. Sin evidencia coincidente mantener B61 y B63 bloqueados, aunque las horas planificadas estén consumidas.

### Quién puede intervenir

Operaciones delimita el entorno D02 y registra las evidencias. R, O, S asignado y P consultan sólo el comando que originaron y que siguen autorizados a conocer. El titular y Romero deciden D17.

### Recorrido del piloto

1. **Cerrar los ocho críticos.** B09 verifica B01–B08 antes de B10. En R02 levantar servicios propios con Docker y habilitar PostgreSQL con PostGIS. En R03 separar NGINX, frontend y API e instrumentar entrega, conexiones y trazas.
2. **Versionar reglas.** En R06 empaquetar la misma versión de RN08 en API y trabajador. Mantener manifiesto por agencia y poder volver al lote anterior. El motor no toma decisiones sobre permisos o escrituras.
3. **Recuperar tareas.** Persistir comando, hecho y tarea aplicable en la misma transacción. Reclamar una copia con intento creciente y vencimiento. Una confirmación antigua no modifica el nuevo intento. Conciliar el resultado incierto antes de insistir.
4. **Probar continuidad.** En R11–R12 ensayar restauración de datos, objetos y lote JDM, comprobar alertas y capacidad de retiro bajo carga. No asumir conmutación ni objetivos numéricos sin evidencia aprobada en D08.
5. **Autorizar el alcance.** El registro del piloto exige completar controles, validar la candidata y documentar D17. D17 no habilita producción. Las pruebas distribuidas y D18 quedan pendientes.

**Ejemplo de aceptación.** Se pierde la respuesta tras confirmar una reserva. ET_01 consulta su resultado. Si hay confirmación, no repetir. Ante duda conservar el estado pendiente y conciliar sin usar una clave nueva.

### Qué se posterga

Fuera del costo inicial quedan distribución B66–B74 y B95–B97. PgBouncer, CDN y Redis B98–B101 son opciones sujetas a evidencia. Los datos de disponibilidad se verifican en el primario.

**Para incorporarlo.** La salida distribuida requiere B64 favorable, D11, pruebas de pérdida de nodo y reversión, y D18 antes del tráfico. Un resultado sintético no demuestra un nivel de servicio.

### Reglas que aplican

RN02, RN05, RN06, RN08, RN13, RN16, RN23, RN28, RN31, RN33, RN42, RN46, RN47, RN48, RN49, RN50. Texto en [Reglas de negocio](02-Reglas-de-negocio.md).

### Operaciones de la API

ET_01. Contrato en [API](04-API.md).

### Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| comando | agencia_id | agencia | id |
| comando | persona_id | persona | id |
| trabajo | agencia_id | agencia | id |
| trabajo | agencia_id, comando_id | comando | agencia_id, id |

### Estados y recorrido

```mermaid
flowchart TD
  A["Carga validada"] --> B["Archivo y tarea en una transacción"]
  B --> C["Reclamar con intento creciente"]
  C --> D{"Intento vigente y copia válida"}
  D -->|Sí| E["Confirmar una copia privada"]
  D -->|No| F["Rechazar confirmación antigua y conciliar"]
  F --> G{"Admite reintento"}
  G -->|Sí| C
  G -->|No| H["Revisión humana"]
```

### Trabajo propio y compartido

Tareas: B01, B02, B06, B07, B09, B10, B12, B11, B13, B83, B84, B85, B14, B15, B16, B17, B18, B21, B22, B23, B75, B76, B77, B78, B87, B86, B88, B26, B27, B28, B29, B30, B32, B33, B34, B36, B89, B91, B37, B38, B39, B81, B82, B48, B54, B55, B92, B93, B94, B60b, B57, B59, B61, B63, B64. Detalle en [Plan y backlog](08-Plan-y-backlog.md).

### Pruebas de aceptación

Casos: PR06, PR10, PR20, PR22, PR30, PR32, PR33, PR34, PR35, PR36, PR37, PR38, PR39, PR43, PR44, PR45, PR46, AC1, AC2, AC3, AC4, AC6, AC9. Texto en [Pruebas](10-Pruebas-y-control.md).

### Decisiones pendientes

D01, D02, D03, D06, D04, D05, D07, D08, D10, D12, D17. Ver [Decisiones pendientes](09-Decisiones-pendientes.md).
