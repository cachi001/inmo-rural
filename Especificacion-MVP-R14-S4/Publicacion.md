# Publicación y ZEN Engine · R14-S4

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


[Mermaid editable](diagramas/Publicacion-S4.mmd) · [Gráfico](diagramas/Publicacion-S4.svg)

```mermaid
flowchart TD
    A["Borrador manual en E02"] --> B["API verifica agencia, permiso y versión"]
    B --> C{"Acción dependiente de RN08"}
    C -->|No| D["Rechazar, ocultar, proteger o retirar con reglas propias"]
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

## Responsabilidad del backend en S4

Supuesto D04 pendiente. En casa admitir total informado o consulta expresa. Con base ha, aun con ofrecida_m2, conservar borrador y devolver previa con base_no_admitida sin ficha. Enviar, aprobar o mostrar falla con 422. Campo y lote pueden usar ha con ofrecida confirmada. El backend calcula, sin sustituir cubierta ni terreno. max_ha excluye casas y bases no comparables, max_total compara importes conocidos. Mapa y lista comparten resultado.

En PR22 usar cuatro ofertas independientes de tipo admitido, con versión vigente, sin reserva, con R habilitado y sin barrera previa. Una oculta para mostrar y tres publicadas para ocultar, retirar y proteger ubicación. Con lote ilegible sólo mostrar consulta RN08 y devuelve 503 sin cambio. Las otras tres devuelven 200 y quedan oculta, retirada y oculta con barrera.

Se mantiene el artefacto RN08-S2.1 y el manifiesto de referencia. Su nombre identifica el modelo y no la edición de los documentos. Validar además de Salida.json que los códigos pertenezcan al tipo y correspondan a los hechos, en orden fracción y medida. Cubierta y fracción juntas son imposibles. Una salida incoherente obliga a devolver 503 sin efecto. Ver [controles de dominio](api/Pruebas-dominio.csv). El acta D12 debe identificar los lotes que se verificaron en API y trabajador.

## Precisión, derechos y vigencia en S4

**H02 · La precisión exacta exige un permiso sin fuente definida.** R acredita en el primario permiso_precision para agencia, revisión y entrada antes del PUT. No confundir con confirmación, llegada o difusión. Mismo cuerpo y actor. 422 sin permiso vigente, 200 con respaldo válido. Al vencer o revocar, cortar y conciliar antes de reabrir.

**H04 · Un campo obligatorio puede contener sólo espacios.** Texto exige al menos un carácter distinto de blanco. Validar motivo o evidencia antes de efectos. Verificar el respaldo en dominio. Cuatro cuerpos con blancos y sus variantes de tabulación fallan en forma. Probar 400, ausencia de efectos y referencias válidas.

**H05 · La preparación no identifica qué versión compara.** version_oferta de preparación representa version_comercial. Distinguir la revisión pública y la versión de la propia preparación. Una edición privada conserva el material. Precio publicado, reserva, revocación o vencimiento invalidan. GET 200 sin contenido y copia 409.

El motor RN08 no recibe coordenadas, permisos, motivos, folios ni contadores. El backend los valida antes de toda proyección. Ver [reglas de acceso](api/Contratos.md) y [comprobaciones del dominio](api/Pruebas-dominio.csv).
