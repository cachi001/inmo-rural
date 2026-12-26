# Reunión con Romero · Decisiones D04, D06 y D12

[Cuestionario rellenable e imprimible](Cuestionario-Romero-ZEN.pdf) · [Registro de respuestas](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Respuestas-Romero-ZEN.xlsx) · [Especificación base R2](../Revision-ZEN/Especificacion-funcional/LEEME.md)

**Objetivo.** Acordar qué debería pasar en situaciones concretas antes de configurar las reglas de publicación y seguimiento. Las alternativas son hipótesis. No hay respuestas de Romero precargadas ni una decisión de activación.

## Si sólo hay una hora

Propuesta de agenda para una primera pasada. Abrir con un ejemplo propio sin nombres ni teléfonos (5 min), revisar publicación (15), seguimiento (20) y cambios de reglas (15). Reservar 5 min para responsables y pendientes. Hacer otra sesión para completar el detalle y las pruebas.

- **D04 · Publicación de propiedades** (páginas 2 a 6). Priorizar D04-01, D04-02, D04-03, D04-07, D04-12, D04-13.
- **D06 · Pedidos y nuevos avisos** (páginas 7 a 13). Priorizar D06-01, D06-03, D06-05, D06-07, D06-12, D06-13, D06-16, D06-17.
- **D12 · Aprobación y reversión de políticas** (páginas 14 a 17). Priorizar D12-01, D12-04, D12-07, D12-11.

## Dinámica de la entrevista

1. Primero pidan que Romero cuente cómo resolvería el caso hoy. Registren la práctica actual y el resultado deseado por separado.
2. Lean las alternativas sólo después de escuchar la respuesta. Si ninguna encaja, usen Otra y describan qué condición cambia el resultado.
3. Cambien un solo dato. Anoten el límite, el caso contrario y qué debería ver el asesor. Si hay desacuerdo, registren responsable y fecha de revisión.
4. Al cerrar, lean en voz alta cada acuerdo. Distingan una respuesta comercial de la autorización para activar una versión.

**Otra respuesta.** Documentar la condición y el resultado literal. Coevo debe comprobar si basta con cambiar la tabla, si necesita un dato de la API o si corresponde al proceso del equipo. En la planilla, completar el detalle en I y el impacto revisado en Q. Si falta definición se registra como pendiente. Una respuesta que cambiaría el diseño R2 requiere revisión funcional y técnica.

**Quién decide.** RN08 consulta requisitos adicionales para publicar. RN31 clasifica la compatibilidad de una oferta con un pedido. RN33 propone u omite la revisión de una novedad. El backend mantiene los permisos, los cálculos, la vigencia y la unicidad. Un resultado de ZEN no publica, no acredita consentimiento ni envía mensajes. D12 regula cómo cambiar las políticas.

## Por qué «revisar» tiene dos efectos

```mermaid
flowchart TD
    A["API · oferta, pedido y permiso vigentes"] --> B{"RN31 · ¿coincide?"}
    B -->|EXCLUIR| X["Excluir de las opciones aptas"]
    B -->|REVISAR| R["Revisar el precio sin crear aviso"]
    B -->|COINCIDE| C{"API · ¿existe la clave comercial?"}
    C -->|Sí| D["No duplicar"]
    C -->|No| E{"RN33 · ¿hay novedad?"}
    E -->|OMITIR| D
    E -->|PROPONER o REVISAR| F["API · revalidar y guardar un pendiente"]
    F --> G["Asesor · marcar o descartar"]
```

RN31 puede devolver REVISAR por falta de un precio comparable. Ahí se detiene el cruce. RN33 puede devolver REVISAR únicamente para una oferta apta y una novedad acreditada. Esto habilita una tarea humana.

## D04 · Publicación de propiedades

**Validan** Romero y producto. Qué debe tener una ficha para aprobarla y qué puede ver el comprador.

**Sin acuerdo.** Conservar la revisión como borrador privado si faltan criterios para publicarla.

### Qué hace publicable a cada inmueble

Comparen tres fichas con autorización de difusión y precios válidos. Cambia un único dato por caso.

#### D04-01 · ¿Un campo sin superficie confirmada puede aparecer en el catálogo? (prioritaria)

El aviso dice «unas 80 ha». El dueño todavía no precisó la fracción. El precio es total.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Esperar la medida. | RN08 mantiene COMPLETAR por superficie_ha. El borrador sigue privado. |
| B. Permitir una ficha sin medida. | Cambiar la fila de campo en RN08. La API oculta la cifra dudosa y evita calcular precio por ha. |

**Precisar** · Qué fuente y qué persona acreditan las hectáreas ofrecidas.

Reglas RN08 RN39 · Trabajos relacionados B24 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-02 · ¿Una casa sin fotos puede publicarse sólo con texto? (prioritaria)

Casa en venta, descripción y superficie confirmadas. Las fotos llegarán el lunes.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Exigir al menos una foto apta. | RN08 devuelve COMPLETAR por foto mientras fotoApta sea falso. |
| B. Admitir texto sin imágenes. | Modificar RN08 para admitir esa casa. E04 usa la presentación textual. Nunca se usa una foto sin permiso. |

**Precisar** · En qué tipos y operaciones se permite la excepción textual.

Reglas RN08 RN14 RN19 · Trabajos relacionados B28 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-03 · ¿Se ofrece un lote sin conocer sus metros cuadrados? (prioritaria)

Hay una referencia individual y un plano del loteo, pero falta confirmar el área del lote 7.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Exigir m² individuales. | RN08 mantiene COMPLETAR por superficie_m2. E03 exige la fracción confirmada. |
| B. Permitir la ficha sin publicar el área. | Cambiar la fila de lote en RN08. La API sigue exigiendo identidad y disponibilidad propias. |

**Precisar** · Si se acepta una medida provisoria y cómo impedir que se confunda con una confirmada.

Reglas RN08 RN37 RN39 · Trabajos relacionados B25 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Superficies, operaciones y faltantes

Pregunten qué dato usaría el asesor aunque la oferta parezca completa.

#### D04-04 · ¿Qué medida se exige para publicar una casa?

La ficha acredita 480 m² de terreno. No hay medición de la superficie cubierta. Las fotos son aptas.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. No exigir metros cubiertos al publicar. | RN08 mantiene la regla de foto del ensayo. RN31 no puede usar los 480 m² como superficie cubierta. |
| B. Exigir también metros cubiertos. | La API debe definir medidaApta con cubierta_m2 para casa. RN08 combina la medida con la política de fotos. |

**Precisar** · Clases de superficie obligatorias y qué hacer si se exigen dos a la vez.

Reglas RN08 RN17 RN31 · Trabajos relacionados B20 B77 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-05 · ¿Los requisitos cambian entre venta y alquiler?

La misma clase de casa tiene fotos al venderse. Para alquilarla sólo se dispone de texto.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Usar el mismo mínimo por tipo. | RN08 conserva tipo, fotoApta y medidaApta. Probar venta y alquiler con el mismo resultado. |
| B. Distinguir venta y alquiler. | Ampliar la entrada de RN08 con operación, versionar las filas y probar ambas. Hoy la tabla no las distingue. |

**Precisar** · La diferencia exacta por operación y los tipos comprendidos.

Reglas RN07 RN08 · Trabajos relacionados B18 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-06 · ¿Se muestran todos los faltantes a la vez?

La política exige foto y medida. A una casa le faltan ambas. ¿Qué debería ver quien la carga?

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Mostrar primero el de mayor prioridad. | RN08 puede mantener un motivo por evaluación. Definir el orden y repetir la previa al corregir. |
| B. Mostrar la lista completa. | Ampliar la salida interna de RN08 y combinarla con faltantes de la API sin repetir campos. |

**Precisar** · Orden de corrección y texto que entendería el asesor.

Reglas RN08 RN15 · Trabajos relacionados B28 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Precio y moneda

Separar lo que se exhibe en la ficha de lo que se usa para comprobar el presupuesto.

#### D04-07 · ¿Cuándo aceptan publicar «a consultar»? (prioritaria)

El propietario autoriza la difusión pero pide reservar el precio. El operador marcó expresamente «a consultar».

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Aceptar si fue una decisión explícita. | La API valida la elección. RN08 no cambia. RN31 recibe incomparable si el importe no se puede contrastar. |
| B. Exigir importe en ciertos casos. | Acordar la restricción de negocio. Para resolverla en RN08 hay que agregar el modo de precio. La API mantiene el mínimo universal. |

**Precisar** · Tipos, operaciones y persona habilitada para elegir «a consultar».

Reglas RN08 RN19 RN32 · Trabajos relacionados B20 B28 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-08 · ¿Cómo mostrarían un precio rural por hectárea?

80 ha confirmadas a USD 2.500/ha. Una persona pregunta si USD 2.500 es el precio de todo el campo.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Mostrar valor por ha y total calculado. | La API muestra USD 200.000 como total derivado. RN08 no cambia. RN31 usa el mismo cálculo para los topes. |
| B. Mostrar sólo la base acordada. | E04 conserva USD 2.500/ha claramente rotulado. La API sigue comparando el total exacto. ZEN no hace la cuenta. |

**Precisar** · Base autorizada, reglas de redondeo para mostrar y qué hacer si falta el área.

Reglas RN19 RN22 RN32 · Trabajos relacionados B20 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-09 · ¿Qué monedas aceptan y cómo se identifican?

Un aviso dice «$ 90.000» sin aclarar ARS o USD. Otro está expresamente en pesos.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Aceptar ARS y USD identificados. | La API exige moneda explícita. RN31 recibe incomparable ante bases incompatibles. No se adivina el símbolo. |
| B. Restringir la moneda según la operación. | La API limita el catálogo de monedas por operación. Si se decide variar por agencia, evaluar ampliar RN08. RN31 no convierte. |

**Precisar** · Moneda por tipo y operación, y período si el precio es de alquiler.

Reglas RN08 RN27 RN32 · Trabajos relacionados B20 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Imágenes y ubicación pública

La evidencia permitida es distinta de la mera existencia de una imagen o coordenada.

#### D04-10 · ¿Cuántas fotos autorizadas hacen falta si se exigen imágenes?

Una casa tiene diez fotos, pero sólo dos tienen permiso vigente y pertenecen a esa revisión.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Una imagen válida alcanza. | La API fija fotoApta al acreditar al menos una. RN08 puede usar el indicador actual. |
| B. Exigir una cantidad distinta por tipo. | Fijar el número por tipo. Si ZEN decide el umbral, añadir cantidadApta y probar el límite inferior y la igualdad. |

**Precisar** · Cantidad por tipo y operación. Si se admite texto, indicar dónde no aplica.

Reglas RN08 RN14 RN49 · Trabajos relacionados B26 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-11 · ¿Qué comprobante de permiso de imagen acepta Romero?

Un propietario permite publicar la casa y hay fotografías de un tercero sin autorización acreditada para esas imágenes.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Registrar permiso por archivo. | E07 verifica evidencia individual y excluye esas fotos. RN08 recibe sólo el indicador de las aptas. |
| B. Registrar permiso de un conjunto identificado. | E07 debe vincular evidencia y alcance a cada archivo incluido. Las imágenes ajenas quedan fuera. RN08 no cambia. |

**Precisar** · Qué cubre el permiso, vigencia, quién lo conserva y cómo se revoca.

Reglas RN14 RN15 RN49 · Trabajos relacionados B27 B29. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-12 · ¿Qué precisión de ubicación verá una persona que abre el enlace? (prioritaria)

Un campo posee acceso privado confirmado. El dueño sólo autorizó mencionar el partido.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Mostrar la zona permitida sin indicaciones. | E03 construye la vista aproximada. La API bloquea la ruta exacta. RN08 no recibe coordenadas. |
| B. Solicitar permiso de mayor precisión antes de ampliar. | Se conserva el partido hasta que exista permiso específico y acceso confirmado. La API revalida. RN08 no cambia. |

**Precisar** · Precisiones por tipo, quién confirma el acceso y qué pasa al revocar.

Reglas RN10 RN12 RN38 · Trabajos relacionados B22 B23. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Responsables y casos fuera de lo habitual

Distinguir quién publica una ficha de quién puede cambiar la política de publicación.

#### D04-13 · ¿Quien preparó la ficha también puede aprobarla? (prioritaria)

Una responsable con permiso de aprobación redactó personalmente la oferta y quiere publicarla.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Sí, si tiene el rol habilitado. | La API permite que la responsable apruebe su propia revisión tras RN08. El motor no otorga permisos. |
| B. Exigir otra persona autorizada. | La API agrega separación entre autor y aprobador. Si falta suplente se conserva el borrador. RN08 queda igual. |

**Precisar** · Rol titular y suplente por agencia. Confirmar el circuito para ausencias.

Reglas RN05 RN15 · Trabajos relacionados B28 B29. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-14 · ¿Qué hacen con una propiedad sin política definida?

Llega un departamento. El ensayo de RN08 sólo conoce campo, casa y lote.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Conservarlo como borrador. | La API evita la publicación sin política. No reinterpretar el inmueble como casa para que pase RN08. |
| B. Incluir el tipo en el piloto. | Definir mínimos y ampliar el catálogo de entrada, filas y casos de RN08 antes de activarlo. |

**Precisar** · Tipos habilitados en el piloto y requisitos de cada alta adicional.

Reglas RN07 RN08 · Trabajos relacionados B18 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D04-15 · ¿Qué debe ocurrir si se revoca una foto ya publicada?

Se retira el permiso de la única foto. La política aplicable exige al menos una imagen.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Ocultar la oferta hasta corregir. | E07 corta el acceso y E02 oculta la oferta. RN08 se reevalúa al mostrarla nuevamente. |
| B. Mantener sólo texto si existe una excepción aprobada. | Retirar la imagen de inmediato. Para mantener difusión se requiere autorización y una política textual válida. Sin ella, ocultar. |

**Precisar** · Quién interviene, en qué plazo y cómo coordinar la baja en portales.

Reglas RN08 RN14 RN15 RN43 · Trabajos relacionados B27 B29 B32. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

## D06 · Pedidos y nuevos avisos

**Validan** Romero y Coevo. Cuándo corresponde mostrar, revisar o descartar una opción y volver a contactar.

**Sin acuerdo.** No cargar contactos reales ni activar avisos hasta acordar permisos, muestra y tratamiento de datos.

### Permiso para contactar

Pidan pruebas sin nombres ni números reales. Una consulta aislada no equivale a aceptar futuros avisos.

#### D06-01 · ¿Qué permite volver a contactar a alguien que consultó por WhatsApp? (prioritaria)

Una persona pidió el precio de una casa. En la planilla no figura si desea recibir otras ofertas.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Pedir autorización explícita para futuros avisos. | E06 conserva permiso pendiente y búsqueda pausada hasta registrar autorización. RN31 y RN33 no se ejecutan para contactar. |
| B. Admitir una autorización previa documentada. | Verificar canal, alcance, fuente y vigencia. Si cubre el caso, la API habilita la búsqueda. La consulta sola no alcanza. |

**Precisar** · Texto o referencia de evidencia aceptada, fecha, canal y quién la verifica.

Reglas RN28 RN30 RN31 · Trabajos relacionados B41 B44. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-02 · ¿La autorización vale para todos los pedidos y canales?

Alguien acepta recibir campos por WhatsApp, pero no casas ni mensajes por otros medios.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Trabajar sólo con un alcance uniforme y explícito. | El permiso único del contacto sirve sólo dentro del alcance acreditado. Ante alcance parcial, pausar lo que no se pueda distinguir. |
| B. Registrar preferencias por pedido y canal. | Ampliar el modelo de permisos y verificar el alcance antes de RN31 y al marcar. ZEN no recibe teléfonos. |

**Precisar** · Qué canales y tipos incluye cada permiso, y cómo se prueba una restricción.

Reglas RN30 RN31 · Trabajos relacionados B41 B42 B44. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-03 · ¿Qué hacemos cuando alguien dice «no me avisen más» y después vuelve a consultar? (prioritaria)

Hay dos búsquedas activas y un aviso abierto. Semanas después consulta por otra propiedad.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Con nueva autorización, abrir un pedido nuevo. | La baja anula pendientes y pausa búsquedas. La API crea sólo el nuevo pedido autorizado. Sin permiso no hay RN31. |
| B. Con nueva autorización, reabrir a mano un pedido confirmado. | Verificar de nuevo alcance y vigencia. Sólo el pedido elegido vuelve a RN31. No se reactivan avisos por sí solos. |

**Precisar** · Quién registra la baja, cómo atiende un aviso abierto y quién puede reabrir.

Reglas RN30 RN31 RN33 · Trabajos relacionados B42 B44. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Datos históricos y calidad de la muestra

Resolver la carga inicial y los plazos antes de usar la planilla de Romero.

#### D06-04 · ¿Con qué muestra se validarán las coincidencias?

Para el taller hacen falta pedidos que coincidan, otros que queden fuera y casos dudosos.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Inventar ejemplos de trabajo. | Usar datos sintéticos como pruebas de RN31 y RN33. No se necesita importar contactos. |
| B. Usar una muestra anonimizada aprobada. | E09 prepara una copia sin datos identificables y sin envíos. Contrastar la clasificación esperada con ZEN en sombra. |

**Precisar** · Tamaño y tipos de caso, quién prepara la muestra y quién verifica su anonimización.

Reglas RN45 RN47 · Trabajos relacionados B40 B53 B82. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-05 · ¿Qué se conserva de un pedido inactivo y hasta cuándo? (prioritaria)

Un pedido lleva un año sin actividad. No se conoce el plazo acordado para conservar los datos.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Fijar un plazo desde un hecho definido. | Documentar duración y hecho inicial. La API aplica el ciclo de datos acordado. Los pedidos inactivos no pasan a RN31. |
| B. Revisar en fechas programadas por categoría. | Definir fechas, criterios y responsable. La revisión no prolonga permisos por sí sola. ZEN no gestiona retención. |

**Precisar** · Plazo exacto, fundamento a validar, destino de datos, evidencia mínima de baja y responsable. Sin acuerdo, no cargar datos reales.

Reglas RN30 RN45 · Trabajos relacionados B44 B53. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-06 · ¿Cómo distinguen dos personas de un mismo teléfono compartido?

Dos familiares usan el mismo número para buscar una casa y un campo. La planilla tiene dos filas.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Mantener dos contactos confirmados. | E06 advierte coincidencia sin fusionar. Cada permiso y pedido se evalúan por separado antes de RN31. |
| B. Confirmar si corresponde un solo contacto con dos pedidos. | Consolidar sólo con verificación humana y trazabilidad. Mantener pedidos separados. RN33 conserva la clave por pedido. |

**Precisar** · Qué datos permiten distinguir titulares y quién autoriza una corrección.

Reglas RN28 RN29 RN45 · Trabajos relacionados B41 B42 B53. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Zona, tipo y operación

Usen un pedido real anonimizado o una ficha ficticia. Cambien sólo un criterio por vez.

#### D06-07 · ¿Una localidad vecina cuenta como parte de la zona buscada? (prioritaria)

El comprador pidió localidad A. La oferta está en B, a 8 km y dentro del mismo partido.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Sólo la localidad solicitada. | La API calcula zonaOk falso. RN31 devuelve EXCLUIR por zona aunque el precio sea adecuado. |
| B. Incluir localidades autorizadas por el interesado. | Guardar la zona aceptada o ampliar el pedido a varias zonas. La API calcula zonaOk con esa selección. RN31 mantiene el filtro. |

**Precisar** · Localidades admitidas, criterio geográfico y cómo se registra la conformidad.

Reglas RN10 RN29 RN31 · Trabajos relacionados B42 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-08 · ¿Qué significa dejar la zona en blanco?

El asesor cargó tipo y operación, pero no sabe si el comprador acepta cualquier ubicación.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Preguntar y dejar en pausa hasta confirmar. | La API distingue dato pendiente y evita evaluar RN31 con una preferencia desconocida. |
| B. Permitir «cualquier zona» si la persona lo declara. | Registrar esa elección explícita. Sólo entonces calcular zonaOk verdadero sin restricción. Diferenciarla de un dato olvidado. |

**Precisar** · Cómo se registra «sin preferencia» y qué hacer con filas antiguas vacías.

Reglas RN29 RN31 · Trabajos relacionados B42 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-09 · ¿Cómo registrarían que una persona acepta comprar o alquilar?

Alguien pidió comprar una casa. Después aclara que también consideraría alquilar.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Abrir dos pedidos separados. | La API conserva operación explícita en ambos. RN31 compara cada uno. Una oferta de alquiler no coincide con el pedido de compra. |
| B. Pedir una búsqueda con varias operaciones. | Ampliar el contrato y los datos del pedido. Separar presupuestos y calcular operacionOk por operación antes de RN31. |

**Precisar** · Si también admite varios tipos, anotar un ejemplo y un presupuesto por alternativa.

Reglas RN07 RN29 RN31 · Trabajos relacionados B42 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Superficies y límites de precio

Hagan el cálculo en voz alta. La definición comercial se registra antes de trasladarla a las pruebas.

#### D06-10 · ¿Cómo anotan «más de 100 ha» frente a «desde 100 ha»?

La ficha acredita exactamente 100 ha. El pedido de prueba usa un mínimo que incluye la igualdad.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Usar un mínimo inclusivo sólo si el comprador confirma «desde». | La API guarda 1.000.000 m² como mínimo. RN31 puede incluir la igualdad. Si se exige «más de», pausar hasta poder expresarlo. |
| B. Registrar también límites estrictos. | Ampliar el pedido con el operador. La API excluye el valor exacto para «más de» y RN31 recibe superficieOk falso. |

**Precisar** · Probar igualdad, valor menor y mayor sin redondear ni cambiar lo solicitado.

Reglas RN17 RN30 RN31 · Trabajos relacionados B42 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-11 · ¿Qué medida se compara al buscar una casa?

El pedido exige 120 m² cubiertos. Una casa ofrece 500 m² de terreno y 95 m² cubiertos.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Mantener el requisito de superficie cubierta. | La API compara 95 con 120. RN31 devuelve EXCLUIR por superficie. El terreno no compensa la diferencia. |
| B. Crear otro pedido si también acepta un mínimo de terreno. | La API registra un criterio nuevo y explícito. RN31 evalúa cada pedido con su clase de medida. El original sigue excluido. |

**Precisar** · Qué medida se usa para cada tipo y cómo tratan una medida ausente.

Reglas RN17 RN29 RN31 · Trabajos relacionados B42 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-12 · ¿Qué hacen si el precio por hectárea cumple pero el total se pasa? (prioritaria)

100 ha a USD 2.000/ha. El comprador puso USD 2.100/ha y USD 190.000 totales. La oferta suma USD 200.000.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Ambos topes son obligatorios. | La API informa excede por el total. RN31 devuelve EXCLUIR y no evalúa RN33. |
| B. El comprador debe aclarar si un límite era orientativo. | Hasta corregir el pedido, excluir. Si retira expresamente el tope total, recalcular y reevaluar RN31. No relajar topes en ZEN. |

**Precisar** · Cuál es el límite vinculante y cómo se documenta un cambio del comprador.

Reglas RN31 RN32 · Trabajos relacionados B20 B42 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Moneda, precio desconocido y primer aviso

Distinguir una revisión interna de precio de una oportunidad de contacto.

#### D06-13 · ¿Qué se hace con una moneda que no se puede comparar? (prioritaria)

El pedido tiene un tope en USD y la oferta sólo trae un importe en ARS. No hay una equivalencia acordada.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Ver la opción aparte para revisión. | La API envía incomparable. RN31 devuelve REVISAR por precio y detiene RN33. No hay conversión automática. |
| B. Ocultarla de las opciones comerciales. | Si sólo cambia la vista, filtrar en E06. Si se descarta en origen, cambiar RN31 a EXCLUIR. Acordar cuál de las dos se pretende. |

**Precisar** · Quién puede confirmar un valor comparable y dónde se muestra el caso.

Reglas RN31 RN32 · Trabajos relacionados B42 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-14 · ¿Una ficha «a consultar» interesa si el pedido no tiene tope?

No hay importe interpretable ni presupuesto máximo. Todos los demás criterios se cumplen.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Pedir que se confirme el precio. | La API devuelve incomparable y RN31 devuelve REVISAR. Sin precio interpretable no usar sin_tope. |
| B. Excluir esos casos del cruce. | Para distinguir «a consultar» de otras causas de precio incomparable, ampliar los hechos de RN31 o filtrar antes en la API. |

**Precisar** · Separar este caso de una ficha con precio conocido y pedido sin límite.

Reglas RN19 RN31 RN32 · Trabajos relacionados B20 B79. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-15 · ¿Cuándo debería ver un asesor la primera coincidencia?

Oferta elegible y pedido activo. El contacto autorizó avisos y aún no hay marca para esa combinación.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Crear una propuesta pendiente. | Tras COINCIDE, RN33 devuelve PROPONER para primera. El trabajador guarda un pendiente, sin enviar nada. |
| B. Dejarla en la búsqueda hasta que el asesor la elija. | Cambiar primera a OMITIR para la generación automática. Diseñar la selección manual si se necesita crear un pendiente después. |

**Precisar** · Responsable y siguiente acción. Aclarar que abrir el canal no registra una entrega.

Reglas RN24 RN31 RN33 · Trabajos relacionados B45 B46 B80. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Rebajas y reingresos

Distinguir una variación real del negocio de una simple edición del texto.

#### D06-16 · ¿Qué rebaja merece que se revise un nuevo aviso? (prioritaria)

Una venta baja de USD 100.000 a USD 99.000. En otro caso baja a USD 95.000. El pedido sigue coincidiendo.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Cualquier rebaja comparable confirmada. | La API acredita el cambio. RN33 conserva REVISAR para rebaja y sólo se crea una opción por versión comercial. |
| B. Exigir un mínimo de rebaja. | Acordar porcentaje o importe, base e igualdad. La API calcula la variación. Si ZEN decide el umbral, ampliar RN33 y probar ambos lados. |

**Precisar** · Valor, precio de referencia, rebajas acumuladas, redondeo y caso exactamente igual al umbral.

Reglas RN32 RN33 · Trabajos relacionados B47 B80. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-17 · ¿Cuándo consideran que una oferta volvió a estar disponible? (prioritaria)

Se libera una reserva y la misma oferta recupera disponibilidad. El comprador ya la había visto.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Revisar el regreso de esa oferta. | La API acredita el reingreso y una versión comercial nueva. RN33 devuelve REVISAR si RN31 sigue dando COINCIDE. |
| B. No generar una novedad por esa liberación. | Mapear ese caso a OMITIR. Si otros reingresos sí interesan, distinguir su origen antes de RN33. Una venta cerrada requiere otra oferta. |

**Precisar** · Diferenciar liberación, volver a mostrar y una nueva oferta tras cierre.

Reglas RN25 RN31 RN33 · Trabajos relacionados B30 B47 B80. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-18 · ¿Qué prevalece si hay rebaja y reingreso en el mismo cambio?

Una oferta reservada vuelve al mercado con una reducción de USD 10.000. Se confirmó una única versión comercial.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Dar prioridad a la rebaja. | La API pasa evento rebaja. RN33 aplica ese criterio y queda un solo motivo principal. |
| B. Dar prioridad al reingreso. | La API pasa evento reingreso. RN33 aplica esa fila. Dos motivos simultáneos exigirían ampliar el contrato sin duplicar el aviso. |

**Precisar** · Qué debe ocurrir si uno de los dos eventos por separado se omitiría.

Reglas RN31 RN33 · Trabajos relacionados B47 B80. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Ediciones y prevención de duplicados

Acordar qué es una nueva versión comercial y qué prueba una marca manual.

#### D06-19 · ¿Corregir un texto o una medida genera una nueva oportunidad?

Primero corrigen una tilde. Luego se acredita que el campo tiene 110 ha en lugar de 90 ha.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. La ortografía se ignora y se vuelve a cruzar la medida. | RN33 omite la edición. RN31 reevalúa las 110 ha. Si antes no coincidía, verificar si corresponde primera. |
| B. Revisar además cambios materiales en ofertas ya avisadas. | Definir qué cambio crea versión comercial. Ampliar RN33 si se distingue un evento nuevo. La tilde sigue sin efecto. |

**Precisar** · Lista de cambios materiales, responsable y ejemplo que nunca debe disparar otro aviso.

Reglas RN15 RN31 RN33 · Trabajos relacionados B47 B80. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-20 · ¿Cómo evitar dos contactos si dos asesores trabajan el mismo pedido?

Dos asesores abren el mismo aviso. Uno ya lo marcó y el otro aún ve su pantalla anterior.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Permitir la marca al primero autorizado. | La API conserva una marca por agencia, pedido, oferta y versión. Releer o rechazar el segundo intento. RN33 no autoriza duplicados. |
| B. Asignar un único asesor antes de marcar. | Añadir control del responsable en backend junto a la misma unicidad. RN33 queda igual. Definir suplencia y traspaso. |

**Precisar** · Qué significa «marcado», cuándo se toca el botón y cómo registrar respuesta o entrega por separado.

Reglas RN24 RN33 · Trabajos relacionados B46 B48 B81. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D06-21 · ¿Qué pasa si el mismo contacto tiene dos pedidos que coinciden con una oferta?

La misma casa encaja en dos búsquedas activas de una persona. Hay dos claves de pedido diferentes.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Conservar ambos pendientes y coordinarlos. | RN33 opera por pedido. La API presenta el antecedente para que el asesor evite repetir el contacto. |
| B. Agrupar la revisión por persona y oferta. | Añadir coordinación en E06 sin perder la trazabilidad por pedido. RN33 no ve la identidad y no puede agrupar por sí solo. |

**Precisar** · Ventana de agrupación, responsable y qué ocurre al cerrar uno de los pedidos.

Reglas RN28 RN33 · Trabajos relacionados B46 B80 B81. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

## D12 · Aprobación y reversión de políticas

**Validan** Romero, producto y equipo técnico. Quién aprueba cada cambio, cómo comprobarlo y cuándo volver a la versión anterior.

**Sin acuerdo.** Evaluar sin efectos en un entorno de ensayo. Mantener sin activar la versión candidata y el piloto.

### Quién propone, revisa y aprueba

Identifiquen a las personas por rol. Aprobar la política comercial, validar el paquete técnico y activar la versión son actos separados.

#### D12-01 · ¿Quién tiene la última palabra sobre las reglas de Romero? (prioritaria)

Un asesor propone que las casas sin fotos dejen de estar bloqueadas. Otro responsable pide mantener el requisito.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Designar un titular comercial y un suplente. | Registrar quién acepta la nueva fila de RN08 y sus casos. Sin esa evidencia la versión no se activa. |
| B. Exigir conformidad de dos referentes comerciales. | Añadir la segunda conformidad al proceso de cambio. Si discrepan, conservar la política aprobada anterior. ZEN no decide quién firma. |

**Precisar** · Roles, alcance, suplencia y cómo resolver desacuerdos. Técnica verifica siempre el paquete.

Reglas RN08 RN47 · Trabajos relacionados B59 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D12-02 · ¿Pueden aprobar un cambio sin esperar a que se resuelvan los demás?

Se prepara una corrección de RN08 y un cambio en reingresos de RN33. Sólo se acordó el primero.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Aprobar el paquete completo. | Ambas modificaciones esperan. Conservar la combinación de versiones vigente hasta contar con todas las conformidades. |
| B. Aprobar un paquete más pequeño. | Crear otro lote con la RN08 acordada y la anterior RN33. Repetir pruebas de compatibilidad. Nunca mezclar archivos en producción. |

**Precisar** · Qué cambios pueden separarse y qué evidencia identifica el lote exacto.

Reglas RN08 RN33 RN47 · Trabajos relacionados B59 B76. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D12-03 · ¿Qué constancia acredita la aprobación comercial?

Se revisó una demostración. Al día siguiente cambia una fila respecto de la versión mostrada.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Acta vinculada al identificador de versión. | Adjuntar casos, decisión, fecha y responsable. Un archivo distinto requiere una revisión nueva antes de cargarlo. |
| B. Registro de aprobación en una tarea controlada. | Vincular la referencia a la misma versión, evidencia, actor y fecha. ZEN no interpreta mensajes sueltos como aprobación. |

**Precisar** · Lugar de registro, quién lo conserva y cómo se identifica la versión exacta.

Reglas RN47 RN48 · Trabajos relacionados B59 B76. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Pruebas antes de usar una política

Romero define el resultado esperado de cada caso. Coevo prueba límites, aislamiento, datos y comportamiento ante fallas.

#### D12-04 · ¿Qué casos debe ver Romero para confiar en el cambio? (prioritaria)

RN08 cumple para casa con foto, falla sin ella y una foto pierde autorización después de la previa.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Revisar el conjunto acordado por cada regla afectada. | Guardar casos positivos, negativos y de frontera con versión y resultado. Coevo prueba también las otras tablas y sus integraciones. |
| B. Revisar además una muestra propia anonimizada. | Añadir la muestra validada en D06 al ensayo sin efectos. Comparar los resultados antes de aprobar. Sin muestra, esperar la revisión acordada. |

**Precisar** · Cantidad por tipo y evento, responsable de preparar datos y resultado esperado firmado.

Reglas RN08 RN31 RN33 RN47 · Trabajos relacionados B57 B59 B82. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D12-05 · ¿Qué diferencias impiden activar la versión?

En un ensayo aparece como apta una oferta reservada. En otro cambia sólo la redacción de un motivo.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Exigir resolver toda diferencia no explicada. | Bloquear la promoción y repetir las pruebas tras clasificar los desvíos. ZEN no cambia automáticamente sus tablas. |
| B. Permitir sólo diferencias menores documentadas y aceptadas. | Definir clases permitidas y quién acepta cada una. Ningún defecto crítico de permisos, disponibilidad, importe o duplicación admite excepción. |

**Precisar** · Ejemplos de diferencia menor, lista de bloqueantes y obligación de repetir el caso corregido.

Reglas RN16 RN47 · Trabajos relacionados B57 B59 B82. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D12-06 · ¿Cuántos casos o días de prueba necesitan antes de dar el visto bueno?

El equipo compara la propuesta con las respuestas esperadas por Romero. No publica ni crea avisos.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Cerrar al completar un conjunto definido. | Definir cantidad y cobertura. Coevo registra resultados y errores por versión. El último caso por sí solo no autoriza activar. |
| B. Añadir un período mínimo de observación. | Acordar duración y volumen mínimo además de la cobertura. Mantener la versión activa anterior durante el ensayo. |

**Precisar** · Cantidad, duración si aplica, casos obligatorios y tratamiento de casos ausentes.

Reglas RN47 RN48 · Trabajos relacionados B59 B82. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Alcance y cambio de versión

La misma agencia debe usar una combinación coherente de modelos en la API y el trabajador.

#### D12-07 · ¿A qué cartera se aplica la primera versión y cuándo? (prioritaria)

El equipo quiere empezar el lunes. Hay fichas a medio aprobar y otra agencia en el entorno de prueba.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Habilitar sólo la agencia Romero en una ventana acordada. | Vincular la versión al identificador verificado de Romero. Coordinar API y trabajador y volver a comprobar acciones abiertas. |
| B. Solicitar una prueba limitada a cierto tipo o sucursal. | Si la unidad es menor que una agencia, diseñar y probar ese criterio antes de habilitar. La asignación R2 sólo distingue agencias. |

**Precisar** · Agencia, ventana, zona horaria, persona disponible y alcance que queda fuera.

Reglas RN05 RN46 RN47 · Trabajos relacionados B59 B76. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D12-08 · ¿Qué hacen con las fichas que ya estaban publicadas?

Una política nueva requiere fotos de casa. Quedan anuncios aprobados anteriores sin foto.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Revisar al editar o volver a mostrar. | RN08 rige las próximas acciones. No hay despublicación retroactiva por cambiar una tabla. Los permisos actuales siempre se revalidan. |
| B. Hacer una revisión preventiva del inventario. | Ejecutar RN08 en sombra y generar un listado. Las correcciones y ocultaciones requieren el circuito autorizado. Una exposición indebida se contiene de inmediato. |

**Precisar** · Quién revisará el listado, plazo y qué casos obligan a ocultar de inmediato.

Reglas RN08 RN15 RN47 · Trabajos relacionados B56 B59 B77. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D12-09 · ¿Qué hacer con los avisos abiertos al cambiar RN33?

Un reingreso pendiente se generó con una política que ahora propone omitirlo.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Revisar pendientes al abrir y marcar. | Conservar evidencia original. La API revalida RN31 y RN33 antes de marcar y bloquea una opción ya inválida. |
| B. Revisar todos los abiertos antes de reanudar. | Pausar la cola y conciliar cada pendiente con el lote aprobado. Conservar marcas históricas. Una versión nueva no crea otro aviso. |

**Precisar** · Quién revisa, qué se anula y cómo se comunica al asesor un aviso que ya no corresponde.

Reglas RN31 RN33 RN48 · Trabajos relacionados B59 B81. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

### Fallas, reversión y reanudación

Prueben una caída de ZEN y una versión que responde, pero toma decisiones comerciales equivocadas.

#### D12-10 · ¿Qué debe hacer el equipo cuando no se puede evaluar una ficha?

El asesor necesita publicar una casa. ZEN falla y también hay que ocultar urgentemente otra oferta.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Conservar el borrador y reintentar con supervisión. | La aprobación afectada devuelve 503. Ocultar y dar de baja siguen disponibles conforme al dominio. No se concede una aprobación por defecto. |
| B. Registrar una tarea interna de revisión posterior. | Agregar una tarea sin publicar. Antes de reintentar, conciliar el comando y verificar la versión. La tarea no sustituye la aprobación. |

**Precisar** · A quién se avisa, tiempo de escalamiento y canal de respaldo. Técnica define el mecanismo.

Reglas RN08 RN47 RN48 · Trabajos relacionados B55 B59 B78. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D12-11 · ¿Quién puede frenar una versión que ofrece una propiedad retirada? (prioritaria)

Una oferta retirada vuelve a aparecer entre las coincidencias después de un cambio.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Permitir contención inmediata y reversión técnica preautorizada. | Detener el efecto, ocultar si corresponde y restaurar el lote aprobado anterior de forma coordinada. Revisar también la API y los datos. |
| B. Contener de inmediato y solicitar autorización para revertir. | Pausar la ruta afectada sin esperar una firma. Volver al lote anterior con la autorización acordada. Si no existe lote sano, seguir en pausa. |

**Precisar** · Titular y suplente, disparadores, plazo máximo, canal de aviso y evidencia del incidente.

Reglas RN16 RN47 RN48 · Trabajos relacionados B55 B59 B78. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

#### D12-12 · ¿Qué hay que comprobar antes de retomar el trabajo?

El lote sano volvió. Hay comandos de resultado incierto y tareas que podrían haberse procesado antes del corte.

| Alternativa a discutir | Consecuencia propuesta |
| --- | --- |
| A. Reapertura conjunta de Romero y Coevo. | Conciliar comandos y cola, comprobar versiones, bajas y pruebas críticas. Registrar ambas conformidades antes de reanudar. |
| B. Reapertura por un protocolo previamente autorizado. | Acordar responsable y criterios verificables. Sin esa delegación o ante una prueba fallida, seguir en pausa. No repetir avisos confirmados. |

**Precisar** · Pruebas obligatorias, quién firma, cómo se informa y quién revisa las operaciones afectadas.

Reglas RN33 RN47 RN48 · Trabajos relacionados B59 B81. Son vínculos de análisis. Un cambio de alcance puede requerir más trabajo.

- Práctica actual y respuesta acordada __________________
- Evidencia, responsable y fecha __________________

## Contraste con doce casos

Pedir primero el resultado deseado y después comparar con el diseño. Los ejemplos son ficticios. Los estados de la planilla y del PDF se completan por separado. Una referencia como RN31-05 identifica el caso del laboratorio R2, no una prueba integrada de la aplicación.

### C01 · D04-01

Campo con precio total, foto apta y 80 ha sin acreditar. El resto de los controles se cumple.

**Referencia R2.** RN08-01 · COMPLETAR por superficie_ha.

**Variación.** Confirmar las 80 ha y repetir. ¿Qué documento cambia el resultado?

Resultado esperado por Romero y diferencia __________________

### C02 · D04-02 D04-10

Casa sin foto autorizada y con medida confirmada. Después se autoriza una imagen de esa revisión.

**Referencia R2.** RN08-05 · COMPLETAR por foto. Con foto apta, la fila de ensayo admite la casa.

**Variación.** Si se exige una cantidad N, probar N menos una, N y N más una.

Resultado esperado por Romero y diferencia __________________

### C03 · D04-03 D04-06

El lote tiene foto pero no superficie individual. Luego se confirman los m² del lote.

**Referencia R2.** RN08-03 · COMPLETAR por superficie_m2. Repetir con la medida confirmada.

**Variación.** Si faltan foto y medida, ¿qué ve primero quien prepara la ficha?

Resultado esperado por Romero y diferencia __________________

### C04 · D04-12 D04-13

La ficha cumple RN08. Quien intenta aprobar tiene perfil de operador. Sólo se autorizó mostrar el partido.

**Referencia R2.** La API impide aprobar. El permiso de ubicación tampoco se amplía por obtener CONFORME.

**Variación.** Repetir con responsable autorizado. Verificar que el acceso siga privado.

Resultado esperado por Romero y diferencia __________________

### C05 · D06-10 D06-11

Pedido de más de 100 ha. Probar con 99,99 ha, 100 ha y 100,01 ha confirmadas.

**Referencia R2.** Sólo la tercera supera el límite. Con «desde», las dos últimas cumplen. Falta representar la desigualdad estricta en el pedido.

**Variación.** ¿Qué se registra si la frase de la persona resulta ambigua?

Resultado esperado por Romero y diferencia __________________

### C06 · D06-12

100 ha a USD 2.000/ha, tope de USD 2.100/ha y USD 190.000 totales. Los demás filtros se cumplen.

**Referencia R2.** El total es USD 200.000. RN31-05 · EXCLUIR por tope. No se ejecuta RN33.

**Variación.** Subir el tope total a USD 200.000. ¿Aceptan la igualdad exacta?

Resultado esperado por Romero y diferencia __________________

### C07 · D06-13 D06-14

Pedido en USD y oferta en ARS sin equivalencia. Los otros hechos coinciden.

**Referencia R2.** RN31-06 · REVISAR por precio. No se crea un aviso. La revisión es económica.

**Variación.** Repetir con precio interpretable y sin tope. Comparar con «a consultar».

Resultado esperado por Romero y diferencia __________________

### C08 · D06-16 D06-17 D06-18

Una misma versión vuelve al mercado y baja de USD 100.000 a USD 95.000. El pedido coincide.

**Referencia R2.** RN33-02 y RN33-03 prueban cada evento por separado. Ambos dan REVISAR. La precedencia simultánea está pendiente.

**Variación.** ¿Qué motivo gana si sólo uno de los dos justificaría revisar?

Resultado esperado por Romero y diferencia __________________

### C09 · D06-03 D06-20

Dos asesores abren el mismo aviso. Antes de marcarlo, llega una baja de contacto.

**Referencia R2.** La API anula el pendiente y pausa los pedidos. Ningún resultado anterior de ZEN habilita marcar.

**Variación.** Repetir sin baja. Debe quedar una sola marca, sin afirmar entrega.

Resultado esperado por Romero y diferencia __________________

### C10 · D12-02 D12-03 D12-04

La versión revisada por Romero no coincide con la que está lista para activarse.

**Referencia R2.** Detener la promoción, identificar el cambio y pedir evidencia de la versión exacta. No reutilizar la conformidad anterior.

**Variación.** ¿Quién lo comprueba y dónde se guarda la evidencia?

Resultado esperado por Romero y diferencia __________________

### C11 · D12-07 D12-10

La tabla no responde. Se intenta aprobar una ficha y ocultar otra oferta vigente.

**Referencia R2.** La aprobación dependiente se detiene con 503. Ocultar sigue habilitado si se cumplen los permisos y el estado.

**Variación.** ¿Quién recibe el aviso y cómo se confirma el resultado antes de repetir?

Resultado esperado por Romero y diferencia __________________

### C12 · D12-09 D12-11 D12-12

Una versión muestra un retirado como apto. Queda una marca de resultado incierto.

**Referencia R2.** Contener, comprobar la fuente de disponibilidad y volver al último lote autorizado si procede. Conciliar sin duplicar.

**Variación.** ¿Quién da la orden, quién confirma la corrección y con qué prueba se reabre?

Resultado esperado por Romero y diferencia __________________

## Acta de cierre

Fecha y participantes __________________ · Versión de la propuesta __________________

| Decisión | Estado | Acuerdo o punto abierto | Evidencia | Valida | Fecha de revisión |
| --- | --- | --- | --- | --- | --- |
| D04 | Pendiente | | | | |
| D06 | Pendiente | | | | |
| D12 | Pendiente | | | | |

Para cada regla indicar un caso aceptado, uno excluido y el límite que los separa. Revisar coherencia entre D04-02, D04-10 y D04-15 sobre fotos. Contrastar D06-16 a D06-18 para que un mismo cambio no duplique los avisos. D12-01 define quién acepta una regla y D04-13 quién aprueba una ficha concreta.

Una respuesta queda registrada cuando incluye opción, detalle, responsable y referencia o fecha. Para Otra también se debe completar el impacto revisado en Q. El cierre comercial y la validación técnica siguen siendo decisiones explícitas. El acta no autoriza publicar, contactar ni desplegar cambios.

## Material de referencia

- [Políticas de ZEN y tratamiento de fallas](../Revision-ZEN/ZEN/Politicas.md)
- [Entradas admitidas en el laboratorio](../Revision-ZEN/ZEN/laboratorio/contratos.json)
- [Ejemplos sintéticos del laboratorio](../Revision-ZEN/ZEN/laboratorio/casos.json)
- [Reglas y controles originales de R2](../Revision-ZEN/ZEN/Matriz-reglas.md)
- [Backlog R2 y decisiones](../Revision-ZEN/Backlog-MVP/Backlog-MVP-Coevo.md)
