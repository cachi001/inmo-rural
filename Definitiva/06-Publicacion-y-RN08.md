# Publicación y decisión RN08 en ZEN

Perfil R14-S6. Las once decisiones siguen pendientes: esto no autoriza el piloto. Modelo: [RN08.json](laboratorio-zen/vigente-S6/RN08.json).

[Índice](LEEME.md) · Resolución de auditoría · [Reglas](02-Reglas-de-negocio.md) · [Backlog](08-Plan-y-backlog.md) · [Plan](08-Plan-y-backlog.md) · [Supuestos](09-Decisiones-pendientes.md)

La versión propuesta RN08-S2.1 sustituye el ejemplo ilustrativo de R3 para esta especificación. El backend elige el lote por agencia y versión y comprueba el manifiesto. No enviar al motor identidades, fotografías, precios, permisos ni coordenadas. Validar Entrada.json antes de evaluar y Salida.json antes de utilizar el resultado.

tipo es campo, casa o lote. medidaApta se calcula sobre el dato positivo confirmado de la clase correspondiente y debe ser falsa si sigue pendiente. No sustituir por datos de terreno, área técnica o contorno. fraccionConfirmada procede de ubicación validada por R en el lote y es falsa fuera del lote. ZEN devuelve CONFORME con lista vacía o COMPLETAR con uno o dos códigos en orden estable, primero fracción y después superficie.

El backend combina faltantes, resuelve permiso de difusión, título, referencia, operación, zona, estado, vigencia, precio con moneda y base o consulta expresa, condición textual y fotos aptas. Sólo R decide. En falla técnica, asignación ausente o salida incoherente, interrumpir la acción dependiente con 503. El último lote sano sólo se reinstala mediante reversión verificada. Revalidar antes de actuar, sin reutilizar decisiones antiguas. Una comparación en sombra nunca escribe actividad comercial.

[RN08.json](laboratorio-zen/vigente-S6/RN08.json) · [Entrada.json](laboratorio-zen/vigente-S6/Entrada.json) · [Salida.json](laboratorio-zen/vigente-S6/Salida.json) · [Manifiesto.json](laboratorio-zen/vigente-S6/Manifiesto.json) · [Casos-18.json](laboratorio-zen/vigente-S6/Casos-18.json) · Ensayo-local

## Recorrido

Mermaid editable · Gráfico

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

En PR22 usar cuatro ofertas independientes de tipo admitido, con versión vigente, sin reserva, con R habilitado y sin barrera previa. Una oculta para mostrar y tres publicadas para ocultar, retirar y proteger ubicación. Con lote ilegible sólo mostrar consulta RN08 y devuelve 503 sin cambio. Las otras tres devuelven 200 y quedan oculta, retirada y oculta con barrera.

Se mantiene el artefacto RN08-S2.1 y el manifiesto de referencia. Su nombre identifica el modelo y no la edición de los documentos. Validar además de Salida.json que los códigos pertenezcan al tipo y correspondan a los hechos, en orden fracción y medida. Cubierta y fracción juntas son imposibles. Una salida incoherente obliga a devolver 503 sin efecto. Ver controles de dominio. El acta D12 debe identificar los lotes que se verificaron en API y trabajador.

## Precisión, derechos y vigencia en S6

**H02 · La precisión exacta exige un permiso sin fuente definida.** R acredita en el primario permiso_precision para agencia, revisión y entrada antes del PUT. No confundir con confirmación, llegada o difusión. Mismo cuerpo y actor. 422 sin permiso vigente, 200 con respaldo válido. Al vencer o revocar, cortar y conciliar antes de reabrir.

**H04 · Un campo obligatorio puede contener sólo espacios.** Texto exige al menos un carácter distinto de blanco. Validar motivo o evidencia antes de efectos. Verificar el respaldo en dominio. Cuatro cuerpos con blancos y sus variantes de tabulación fallan en forma. Probar 400, ausencia de efectos y referencias válidas.

**H05 · La preparación no identifica qué versión compara.** version_oferta de preparación representa version_comercial. Distinguir la revisión pública y la versión de la propia preparación. Una edición privada conserva el material. Precio publicado, reserva, revocación o vencimiento invalidan. GET 200 sin contenido y copia 409.

El motor RN08 no recibe coordenadas, permisos, motivos, folios ni contadores. El backend los valida antes de toda proyección. Ver [reglas de acceso](04-API.md) y comprobaciones del dominio.

## Límites de la política

Reemplazar borradores y proteger la ubicación no requieren RN08. E02_12 sólo llama a ZEN al enviar o aprobar. El backend confirma el máximo monetario, las barreras y la vigencia. El motor conserva sus tres entradas.

## Verificación decimal de PR11

Los seis cálculos de frontera se comprobaron en decimal, con punto como separador de intercambio. El total exacto de 150,015 queda fuera de 150,01 y entra en 150,02. El cálculo local verifica la política propuesta. Falta probarla en la API, los filtros y el almacenamiento.

## Condiciones de aceptación de S6

La aritmética y el estado de la oferta los controla el backend. ZEN conserva las tres entradas y la regla RN08.
