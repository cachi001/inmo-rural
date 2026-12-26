# Manual funcional · Piloto Romero

**Propuesta para validar.** Describe cómo debe comportarse el piloto Romero según R14-S6; no describe una aplicación construida ni autoriza el piloto. Si algo difiere de los demás documentos, valen ellos.

## 1. Qué es el piloto

El pedido más concreto de Romero es responder una consulta sin volver a reunir fotos y datos. El piloto prueba eso: desde el teléfono, encontrar una oferta vigente y tener un texto revisado y un enlace listos para copiar, sin arriesgar un precio viejo, una oferta dada de baja o una ubicación privada.

- **Alcance de la prueba:** entorno aislado, dos agencias de ensayo, once referencias a conciliar y datos sintéticos o anonimizados.
- **Cómo se evalúa:** doce pares anónimos (cuatro por tipo) en diez días hábiles, alternando el método actual y el nuevo. La meta propuesta es 30 % menos de tiempo sin aumentar fallos, con menos minutos combinados de ambos equipos. Requiere acuerdo (D10).
- **Tipos que se pueden difundir:** campo, casa y lote individual. Departamento y local se registran sólo en privado. El loteo agrupa lotes.
- **Lo que no prueba:** demanda de mercado, conversión, capacidad de producción ni continuidad distribuida.

## 2. Quién puede hacer qué

| Sigla | Perfil | Alcance |
| --- | --- | --- |
| R | Responsable de agencia | Gestiona vínculos, aprueba, rechaza, oculta, retira, libera, cierra, reoferta y ve importes privados |
| O | Operador | Carga, envía a revisión, reserva y prepara respuestas |
| S | Soporte asignado | Colabora sólo donde fue asignado. No prepara respuestas |
| V | Visitante del catálogo de ensayo | Ve únicamente datos publicados |
| U | Identidad autenticada | Consulta su identidad y acepta su invitación |
| P | Plataforma | Da de alta y suspende agencias. No accede a la cartera |

No hay permisos heredados entre perfiles. Una cuenta válida sin vínculo activo en la agencia no da acceso.

El detalle por operación está en la [matriz de permisos](anexos/permisos.csv) (80 filas).

## 3. Recorrido completo

```mermaid
flowchart TD
  A["P02 · Alta de agencia y personas"] --> B["P03 · Borrador manual"]
  B --> C["P04 y P12 · Ubicación y fotos autorizadas"]
  C --> D{"P05 · ¿Faltan datos o permisos?"}
  D -->|Sí| B
  D -->|No| E["P05 · R revisa y aprueba"]
  E --> F["P06 y P07 · Catálogo, ficha y QR"]
  F --> G["P08 · Preparar respuesta"]
  G --> H{"¿Sigue vigente al copiar?"}
  H -->|No| G
  H -->|Sí| I["Copiar texto y enlace"]
  F --> J["P09 · Reservar, liberar o cerrar"]
  J --> K["P15 · Bajas manuales por canal"]
```

## 4. Procesos P01–P15

«Tratamiento» indica cuánto entra en el piloto.

| Proceso | Nombre | Tratamiento |
| --- | --- | --- |
| P01 | El trabajo comercial de Romero | Parcial |
| P02 | Agencia, invitación y entrada al panel | En piloto |
| P03 | Alta manual de una oferta | Parcial |
| P04 | Ubicación, contorno y precisión pública | En piloto |
| P05 | Revisar, publicar, ocultar y retirar | En piloto |
| P06 | Encontrar inmuebles en el catálogo | Parcial |
| P07 | Leer, imprimir y abrir por QR | Parcial |
| P08 | Preparar y copiar una respuesta | Parcial |
| P09 | Reservar, cerrar y volver a ofrecer | En piloto |
| P10 | Registrar interesados | Postergado |
| P11 | Cruzar oferta y demanda | Postergado |
| P12 | Fotos, publicaciones y videos | Parcial |
| P13 | Loteos | Parcial |
| P14 | Resumen de actividad | Postergado |
| P15 | Portales y seguimiento fuera del sistema | Manual |

### P01 · El trabajo comercial de Romero

**Parcial.** El piloto se concentra en una tarea: encontrar una oferta vigente y preparar una respuesta correcta desde el teléfono. Termina cuando el texto revisado y el enlace se pueden copiar. No se contacta al comprador ni se registra un envío.

1. Clasificar las once referencias y mantener oculta toda la que tenga dudas.
2. Preparar texto y enlace verificados (ver P08).
3. Medir en el registro externo, sobre doce pares anónimos en diez días hábiles (D10).

Diagrama BPMN de P01: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU01 | Parcial | R u O preparan texto y enlace verificados para copiar o cancelar. No abrir canales. |
| HU02 | En piloto | Clasificar once referencias y conservar la ocultación ante cualquier duda. |

Reglas: RN01, RN02, RN45 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P02 · Agencia, invitación y entrada al panel

**En piloto.** El alta es asistida. Clerk acredita la identidad; la autorización la decide la API en cada acción, según agencia, vínculo y perfil. Se usan dos agencias de ensayo para detectar cruces de datos.

1. P da de alta la agencia y verifica a su primer responsable.
2. R emite la invitación. Al aceptarla queda un vínculo pendiente.
3. R activa el vínculo con su perfil. Revocar es definitivo: para volver hace falta otra invitación.
4. R no puede quitar al último responsable. P puede suspender la agencia, lo que corta panel, publicación y trabajo comercial.

Diagrama BPMN de P02: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU03 | En piloto | La invitación aceptada deja un vínculo pendiente hasta su activación por R. |
| HU04 | En piloto | Sesión y acción autorizada en la agencia elegida. Revocar A no elimina B. |
| HU05 | En piloto | Dos agencias de ensayo con marca autorizada y canal institucional de prueba. |

Reglas: RN04, RN05, RN06 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P03 · Alta manual de una oferta

**Parcial.** La carga es manual. La interpretación de avisos pegados y las sugerencias automáticas quedan fuera (B19).

1. Elegir tipo y operación de forma explícita.
2. Crear inmueble, oferta y referencia única por agencia.
3. Guardar el borrador aunque esté incompleto. Guardar no publica.
4. Informar precio con moneda y base, marcarlo «a consultar» o dejarlo pendiente. Un pendiente impide publicar.
5. Confirmar el importe leído en formato argentino antes de guardarlo.

Diagrama BPMN de P03: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU06 | Postergada | No habilitar esta función en el piloto. |
| HU07 | En piloto | Borrador editable incompleto sin difusión. Verificar mínimos por tipo al revisar. |
| HU08 | Parcial | Carga manual y precio confirmado con base o consulta explícita. Sin inferencia de texto. |

Reglas: RN07, RN09, RN19, RN27 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P04 · Ubicación, contorno y precisión pública

**En piloto.** El punto privado, la zona pública, la entrada y el contorno son datos independientes. La precisión es aproximada salvo autorización expresa.

1. Registrar por separado el punto privado y el punto público.
2. Conservar fuente y estado del contorno. El dibujo no determina la superficie comercial.
3. Para precisión exacta, R acredita antes el permiso vigente (permiso_precision).
4. Indicar cómo llegar sólo con entrada confirmada, precisión exacta y permiso de llegada de R.
5. Ante riesgo o retiro del permiso, R protege la ubicación. La oferta queda oculta hasta aprobar una versión aproximada.

Diagrama BPMN de P04: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU09 | En piloto | Sólo zona autorizada. Nunca divulgar coordenadas privadas. |
| HU10 | En piloto | Navegación exacta únicamente con entrada confirmada y permitida por R. |
| HU11 | En piloto | Admitir corrección manual sin deducir entrada o superficie de los dibujos. |

Reglas: RN10, RN11, RN12, RN38, RN39 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P05 · Revisar, publicar, ocultar y retirar

**En piloto.** Sólo R aprueba. Editar no cambia lo publicado. ZEN informa qué datos faltan (RN08), pero no aprueba ni autoriza.

1. Enviar a revisión. La revisión queda congelada.
2. R aprueba o rechaza con motivo, con fecha, vigencia y autorización.
3. Mostrar la oferta. Aprobar no levanta una ocultación.
4. Ante riesgo, ocultar de inmediato. Ocultar, rechazar, proteger y retirar siguen disponibles aunque ZEN falle.
5. Antes de retirar, resolver la reserva activa. Retirar es definitivo y conserva la historia.
6. Para descartar un borrador equivocado sin perder la oferta, R usa «reemplazar borrador».

Diagrama BPMN de P05: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU12 | Parcial | R ejecuta ocultación o retiro. O carece de permiso para hacerlo. Resolver reserva activa antes de retirar. |
| HU13 | En piloto | Rechazar versión obsoleta y exigir recarga. Sin sobrescribir la publicación vigente. |
| HU14 | En piloto | R aprueba cada versión. RN08 sólo describe faltantes. |

Reglas: RN08, RN13, RN14, RN15, RN16 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P06 · Encontrar inmuebles en el catálogo

**Parcial.** Búsqueda por tipo, operación, superficie, zona y presupuesto, sin guardar búsquedas ni perfiles. No hay similares ni recomendador.

1. «Más de» excluye el valor igual; «desde» y «hasta» lo incluyen.
2. Comparar superficies de la misma clase. No convertir monedas.
3. Mapa y lista devuelven el mismo resultado. Por defecto 25 ofertas, máximo 100.
4. Si falla el mapa, usar la lista. Sin base vigente, no responder.

Diagrama BPMN de P06: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU15 | En piloto | Sólo fracciones elegibles, sin stock calculado a partir del conjunto. |
| HU16 | Postergada | No habilitar esta función en el piloto. |
| HU17 | En piloto | Aplicar el comparador literal y la clase de superficie correcta en mapa y lista. |

Reglas: RN17, RN18, RN30, RN32 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P07 · Leer, imprimir y abrir por QR

**Parcial.** La ficha muestra referencia y canal institucional de ensayo. No guarda consultas ni acredita entregas.

1. Mostrar sólo la revisión aprobada, publicada y disponible.
2. Oferta oculta o en borrador responde 404; retirada responde 410.
3. Con reserva o cierre se muestra un antecedente mínimo, sin acción de oferta.
4. Imprimir desde el navegador sólo datos públicos. Las copias ya entregadas no se recuperan.

Diagrama BPMN de P07: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU18 | Parcial | Referencia y contacto institucional de prueba. Sin alta ni envío. |
| HU19 | Parcial | Impresión pública sólo de una oferta elegible y QR estable sin redirección. |
| HU20 | En piloto | Consulta explícita. No tratar un importe pendiente como «a consultar». |

Reglas: RN20, RN21, RN23, RN49 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P08 · Preparar y copiar una respuesta

**Parcial.** En el piloto no se abre WhatsApp ni ningún canal, y no se pide destinatario.

1. R u O eligen la oferta y piden la vista previa.
2. Revisar texto, enlace, precio, estado, zona y referencia. El saludo genérico se compone localmente.
3. Copiar o cancelar. Antes de copiar, el sistema vuelve a comprobar vigencia, permisos y disponibilidad.
4. Si algo cambió, descartar el texto y preparar de nuevo.

Diagrama BPMN de P08: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU21 | Parcial | Copia local con revisión manual. Sin destinatario ni canal. |
| HU22 | Parcial | Releer en el primario antes de copiar. Una reserva o cambio invalida el texto previo. |
| HU23 | Postergada | No se recibe ni revisa destinatario en esta prueba. |

Reglas: RN22, RN23, RN24 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P09 · Reservar, cerrar y volver a ofrecer

**En piloto.** Hay un único estado comercial por negocio. No hay señas, cobros ni vencimiento automático de reservas.

1. R u O reservan una oferta publicada y disponible.
2. Sólo R libera (con motivo) o cierra (venta o alquiler, con fecha no futura).
3. El importe de venta es privado y opcional. Sólo R lo consulta o corrige.
4. Reofertar crea una referencia nueva con precio pendiente. El cierre anterior se conserva.
5. Si se pierde la respuesta, consultar el resultado antes de repetir.

Diagrama BPMN de P09: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU24 | En piloto | R u O confirman. Sólo R libera con motivo. Sin vencimiento automático. |
| HU25 | Parcial | Sólo R cierra y consulta el importe privado de venta, sin tablero ni total mensual. Cierre directo documentado en ensayo. |
| HU26 | En piloto | R reoferta con referencia nueva y mantiene el cierre anterior. O consulta el historial permitido sin monto privado. |

Reglas: RN25, RN26, RN40, RN48 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P10 · Registrar interesados

**Postergado.** **Deshabilitado en el piloto.** No se crean contactos, pedidos ni avisos. Las muestras usan códigos de caso sin nombres, teléfonos ni conversaciones. Si Romero necesitara datos reales, hay que detener ese uso y resolver antes consentimiento, retención y baja (D06, B44).

Sin diagrama: el proceso está deshabilitado en el piloto.

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU27 | Postergada | No habilitar esta función en el piloto. |
| HU28 | Postergada | No habilitar esta función en el piloto. |
| HU29 | Postergada | No habilitar esta función en el piloto. |

Reglas: RN28, RN29, RN44 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P11 · Cruzar oferta y demanda

**Postergado.** **Sin coincidencias ni alertas en el piloto.** Sólo se conservan las conversiones de superficie y precio que usa el catálogo. RN31 y RN33 permanecen inactivas.

Sin diagrama: el proceso está deshabilitado en el piloto.

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU30 | Postergada | No habilitar esta función en el piloto. |
| HU31 | Parcial | Conversión exacta y filtros comparables sin guardar búsquedas de compradores. |
| HU32 | Postergada | No habilitar esta función en el piloto. |

Reglas: RN31, RN32, RN33 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P12 · Fotos, publicaciones y videos

**Parcial.** Entran las fotos autorizadas. La plantilla y la exportación de video quedan fuera.

1. Cargar la foto contra un borrador. El original es privado.
2. El sistema genera una copia sin metadatos de ubicación.
3. R autoriza con evidencia. Máximo 30 fotos y 12 destacados por revisión.
4. Una revocación corta toda descarga nueva. Para volver a autorizar se carga otro archivo.
5. Una ficha sólo de texto es válida si la difusión está autorizada.

Diagrama BPMN de P12: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU33 | Opcional | Video fuera del alcance. |
| HU34 | Parcial | Fotos autorizadas o ficha textual autorizada. No producir video. |
| HU35 | Opcional | Video fuera del alcance. |

Reglas: RN14, RN34, RN35, RN36, RN49 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P13 · Loteos

**Parcial.** Cada lote es una oferta independiente. El loteo sólo agrupa: no tiene stock ni se publica.

1. Confirmar la fracción y su superficie ofrecida antes de publicar cada lote.
2. Reservar un lote no modifica los demás.
3. No inferir disponibilidad ni medidas a partir del plano.

Diagrama BPMN de P13: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU36 | Postergada | No habilitar esta función en el piloto. |
| HU37 | Parcial | La entrada autorizada es independiente del contorno. |
| HU38 | Parcial | Confirmar cada fracción y su superficie. Sin generar piezas. |

Reglas: RN09, RN37, RN39 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P14 · Resumen de actividad

**Postergado.** **No hay tablero comercial.** El sistema registra los hechos (publicación, reserva, cierre) y la evaluación del piloto se anota fuera. Las métricas técnicas y alertas no son indicadores de negocio.

Sin diagrama: el proceso está deshabilitado en el piloto.

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU39 | Postergada | No habilitar esta función en el piloto. |
| HU40 | Postergada | No habilitar esta función en el piloto. |
| HU41 | Postergada | No habilitar esta función en el piloto. |

Reglas: RN41, RN42 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

### P15 · Portales y seguimiento fuera del sistema

**Manual.** No hay sincronización con portales. La baja en cada canal se controla a mano: el cierre interno no la acredita.

1. Registrar por referencia y canal: titular, suplente, plazo, momento y constancia.
2. Sin responsable, el canal queda bloqueado. Sin comprobante, la baja sigue pendiente.
3. Conciliar las once referencias y ensayar el retorno a la planilla sin reactivar retiradas.

Diagrama BPMN de P15: en el [PDF](anexos/Manual-funcional.pdf).

| Historia | Tratamiento | Límite en el piloto |
| --- | --- | --- |
| HU42 | Parcial | Control manual de dos canales de ensayo con titular, suplente y evidencia independiente. |
| HU43 | Postergada | No habilitar esta función en el piloto. |
| HU44 | Postergada | Conciliar once referencias. No migrar personas, contactos ni pedidos. |

Reglas: RN43, RN45 (texto en la [Reglas de negocio](02-Reglas-de-negocio.md)).

## 5. Estados y transiciones

Las 59 transiciones vigentes. Cualquier combinación que no figure se deniega.


### Transiciones de E01

| Origen | Destino | Acción | Responsable | Condición y efecto |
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

### Transiciones de E01A

| Origen | Destino | Acción | Responsable | Condición y efecto |
| --- | --- | --- | --- | --- |
| Inicio | Activa | alta asistida | P | Sólo con un responsable inicial verificado. |
| Activa | Suspendida | suspender | P | Cortar acceso comercial y público. Sólo R con vínculo vigente puede tramitar la baja interna restrictiva. |
| Suspendida | Activa | reactivar | P | P verifica versión, R activo, permisos, vigencia y avisos conciliados. No levantar barreras. |

### Transiciones de E02

| Origen | Destino | Acción | Responsable | Condición y efecto |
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

### Transiciones de E02R

| Origen | Destino | Acción | Responsable | Condición y efecto |
| --- | --- | --- | --- | --- |
| Inicio | Borrador | crear o copiar | R O S | Al modificar la publicada, iniciar otra revisión. Conservar la anterior. |
| Borrador | Borrador | editar | R O S | Cambiar datos, fotos o lugar invalida la autorización previa. No mover una entrada respaldada dentro de esa revisión. |
| Borrador | En revision | enviar | R O S | Validar mínimos comunes y de RN08 por tipo. Ficha textual autorizada admisible sin fotos. Congelar el contenido. |
| En revision | Rechazada | rechazar | R | Exigir motivo. Para corregir crear otro número de revisión. |
| En revision | Aprobada | aprobar | R | Comprobar versión y vigencia en el mismo cambio que publica. Con barrera pendiente sólo aprobar sucesora aproximada sin llegada. Seguir Oculta. |
| Aprobada | Sustituida | aprobar sucesora | R | La revisión anterior queda inmutable en el historial. |
| Borrador | Reemplazada | reemplazar_borrador | R | Motivo y versión obligatorios. Cerrar anterior y crear un nuevo Borrador en la misma transacción. Sin cambiar la ficha publicada. |

### Transiciones de E03

| Origen | Destino | Acción | Responsable | Condición y efecto |
| --- | --- | --- | --- | --- |
| Inicio | Sin punto | crear revisión | R O S | La ubicación queda pendiente. |
| Sin punto | Aproximada | situar zona | R O S | La agencia elige una zona independiente de las coordenadas privadas. |
| Aproximada | Propuesta | proponer entrada | R O S | Guardar candidato sin habilitar indicaciones. |
| Propuesta | Exacta | confirmar precisión | R | R confirma entrada con permiso_precision vigente y coincidente. Navegación y difusión requieren permisos separados. |
| Propuesta | Propuesta | corregir candidato | R O S | Sólo si no existe permiso registrado. Si ya existe, R reemplaza el borrador. |
| Exacta | Aproximada | reducir precisión | R | En una ficha vigente, R primero activa proteger_ubicacion y corta acceso. Confirmar zona independiente en nueva revisión antes de volver a mostrar. |

### Transiciones de E04

| Origen | Destino | Acción | Responsable | Condición y efecto |
| --- | --- | --- | --- | --- |
| Inicio | Preparada | revisar oferta | R O | Oferta elegible y versión coincidente. Texto generado desde la ficha. |
| Preparada | Habilitada | copiar | R O | Releer en primario. Texto significativo idéntico de hasta 2.000 caracteres y enlace igual a la URL revisada. |
| Preparada | Cancelada | cancelar | R O | Omitir texto y enlace. Sin aviso ni salida. |
| Preparada | Caducada | cambio o vencimiento | Sistema | Denegar el texto anterior y solicitar otra preparación. |
| Habilitada | Caducada | cambio o vencimiento | Sistema | Pérdida de vigencia tras habilitar. E04_05 proyecta caducada sin contenido. La copia previa no se reproduce. |

### Transiciones de E05

| Origen | Destino | Acción | Responsable | Condición y efecto |
| --- | --- | --- | --- | --- |
| Inicio | Disponible | crear oferta | R O S | Empieza en borrador. Por sí sola la disponibilidad no permite ofrecer. |
| Disponible | Reservada | reservar | R O | Publicación vigente, confirmación expresa y una reserva activa como máximo. Sin vencimiento automático. |
| Reservada | Disponible | liberar | R | Cerrar reserva con motivo. Una oferta oculta sigue oculta. |
| Disponible | Vendida | cierre directo | R | Sólo desde Publicada con respaldo externo, tipo compatible y fecha no futura. En borrador, oculta o retirada, denegar cierre directo. |
| Disponible | Alquilada | cierre directo | R | Sólo desde Publicada con respaldo externo, tipo compatible y fecha no futura. En borrador, oculta o retirada, denegar cierre directo. |
| Reservada | Vendida | vender | R | En Publicada u Oculta con tipo compatible, consumir reserva y cerrar en una transacción. No desocultar. |
| Reservada | Alquilada | alquilar | R | En Publicada u Oculta con tipo compatible, consumir reserva y cerrar en una transacción. No desocultar. |

### Transiciones de E05R

| Origen | Destino | Acción | Responsable | Condición y efecto |
| --- | --- | --- | --- | --- |
| Inicio | Activa | reservar | R O | La misma transacción cambia disponible a reservada. |
| Activa | Liberada | cancelar | R | Motivo y fecha. La oferta vuelve a disponible. |
| Activa | Consumida | cerrar | R | El cierre histórico referencia esta reserva. |

### Transiciones de E07

| Origen | Destino | Acción | Responsable | Condición y efecto |
| --- | --- | --- | --- | --- |
| Inicio | Pendiente | cargar | R O S | Guardar original privado en espera de verificación. |
| Pendiente | Listo | procesar | Sistema | Validar formato, saneamiento, revisión de origen, intento y ausencia de baja. El derivado sigue privado. |
| Pendiente | Fallido | fallar | Sistema | Indicar archivo afectado. El reintento de transferencia conserva su clave. |
| Listo | Autorizado | autorizar | R | Registrar derecho sobre la copia. Requiere además ficha elegible para entregar. |
| Autorizado | Revocado | revocar | R | Denegar cualquier nueva descarga en todas las revisiones vinculadas. Un nuevo permiso exige otro archivo. |
| Listo | Revocado | revocar | R | Descartar la copia con acción revocar, sin haberla difundido. |
| Pendiente | Revocado | revocar | R | Cancelar en curso con evidencia. Incrementar versión y anular confirmación, reintento y descarga. |

## 6. Qué hacer ante errores y fallas

| Situación | Respuesta del sistema | Qué hace la persona |
| --- | --- | --- |
| Dato inválido | 400, no escribe | Corregir el dato |
| Sin identidad o sin permiso | 401 o 403 | Revisar el vínculo y el perfil con R |
| Otra persona cambió el registro | 409 | Recargar y repetir con la versión actual |
| Faltan datos o respaldo para publicar | 422, conserva el estado anterior | Completar o acreditar lo que falta |
| Dependencia imprescindible caída | 503, sin efecto | Esperar o pasar al procedimiento manual |
| Se perdió la respuesta de una acción | Resultado incierto | Consultar el resultado antes de repetir; no usar otra clave |
| Falla ZEN | Bloquea enviar, aprobar y mostrar | Ocultar, rechazar, proteger y retirar siguen disponibles |
| Cruce de agencias, dato privado, precio incorrecto u oferta retirada difundida | Incidente crítico | Detener el piloto y conservar el incidente (RN47) |
