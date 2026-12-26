# Publicación y ZEN Engine · R14 S1

**R14 · S1 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](Supuestos.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Casos de RN08](Publicacion.md)

## Contrato funcional de RN08

El borrador puede guardarse incompleto. D04 propone los mínimos. D12 exige comprobar el paquete y permitir su reversión antes de aceptarlo. Para el ensayo de Romero sólo se modelan tres tipos. El resto de los tipos del catálogo de referencia no recibe reglas nuevas por analogía.

| Inmueble | Evidencia mínima para RN08 | Se permite | Si falta |
| --- | --- | --- | --- |
| Campo | Superficie ofrecida positiva, comercial y confirmada, en ofrecida_m2. | Precio total, por ha cuando aplica, o consulta explícita. | Indicar que falta la superficie ofrecida confirmada. No deducirla de un contorno. |
| Casa | Superficie cubierta positiva en cubierta_m2. | Terreno separado opcional. La modalidad textual autorizada admite cero fotos. | Indicar cubierta pendiente aunque exista superficie de terreno. |
| Lote individual | Fracción confirmada y medida comercial positiva en ofrecida_m2. | Un lote por referencia y oferta. | Enumerar cada faltante. El área técnica por sí sola no es la superficie confirmada. |

La API identifica agencia, versión, referencia, tipo, título, operación, zona pública, estado, moneda y base cuando el precio es informado. Valida elección expresa de consulta, permisos de difusión, derechos sobre material, confirmación de las medidas y vigencia. El motor recibe hechos de la revisión, nunca facultades de aprobación. Los mensajes descritos son ejemplos funcionales y se deben acordar con Romero.

- **E02_11** devuelve faltantes sin construir una ficha apta si hay bloqueos. Un borrador incompleto no reemplaza lo publicado.
- **E02_12** reevalúa al enviar y al aprobar. Una escritura dependiente con faltantes devuelve 422. La aprobación de una revisión oculta no la hace visible.
- **E02_13** requiere RN08 sólo para volver a mostrar. Si el motor indispensable falla, devolver 503. Rechazar, ocultar y retirar siguen sujetos a autorización y a las reglas propias. Resolver la reserva antes de retirar.
- **E04 y E07** usan elegibilidad, revisión y derechos vigentes. La salida textual sin fotos no habilita imágenes provisionales. La API vuelve a leer antes de copiar. No volver a ejecutar ZEN para buscar, reservar ni copiar.

[Diagrama vectorial](diagramas/Publicacion-S1.svg) · [Mermaid editable](diagramas/Publicacion-S1.mmd)

```mermaid
flowchart TD
    A["Borrador manual en E02"] --> B["API verifica agencia, permiso y versión"]
    B --> C{"Acción dependiente de RN08"}
    C -->|No| D["Rechazar, ocultar o retirar con reglas propias"]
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

## Nueve variantes por agencia

Mantener el resto de los datos válidos en cada ejemplo. Probar en dos agencias A y B, con el lote asignado a cada una. Los 18 resultados alimentan PR21, PR30 y la evidencia de D12. No son 18 pruebas de integración adicionales ni los doce pares comerciales de B63.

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

En B77 comprobar las entradas y salidas. En B82 registrar para cada agencia y versión el resultado esperado, el observado y el tratamiento de una diferencia. Una evaluación en sombra no publica, no emite avisos ni agrega actividad comercial. En B78 y PR32 comprobar reversión. Antes de B59 verificar el mismo lote aplicable en API y trabajador, y evidencia de D12. RN31 y RN33 permanecen deshabilitadas.

**Estado actual** · Matriz documental pendiente de ejecución. Las entradas son ejemplos sintéticos. Una diferencia abierta impide dar por aceptado el lote y debe investigarse antes de B59.
