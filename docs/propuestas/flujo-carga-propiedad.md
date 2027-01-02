# InmoRural · Carga de una propiedad

**Actualización del 02/01/2027.** La propuesta de pedido interno, el filtrado por oferta y la distinción entre quitar y revocar se implementaron en la candidata del PR 69. Los diagramas siguientes describen el punto de partida. Para el procedimiento actualizado, consultá [el recorrido de la candidata](../actualizacion/carga.md) y [la comparación de versiones](../actualizacion/versiones.md).

[Probar el recorrido con datos ficticios](https://cortezalberto.github.io/inmorural-maquetas/#carga). Para comprobar los permisos hace falta una instancia de ensayo de la aplicación.

Anexo editable de la auditoría de experiencia de uso del 31 de diciembre de 2026. Los dos diagramas representan el comportamiento de la base reconstruido sobre la [versión 947162c](https://github.com/cachi001/inmo-rural/commit/947162c524a6f2394bc5421489e43ada70b51a20). Las recomendaciones aparecen por separado. Se usaron datos de ensayo.

## 1. Cuándo se puede agregar el permiso de difusión

El caso corresponde a una ficha nueva con información completa, sin bloqueo del propietario y sin restricciones de visibilidad. La revisión se puede enviar sin permiso, pero el encargado solo lo puede registrar mientras es borrador. El circuito inferior explica una devolución evitable.

```mermaid
flowchart TD
    A["Borrador con datos completos"] --> B{"¿Tiene permiso de difusión?"}
    B -->|Sí| C["Enviar a revisión"]
    B -->|Todavía no| D["El encargado registra el permiso en el borrador"]
    D --> C
    C --> E["El encargado verifica la ficha y las fotos"]
    E -->|Todo en regla| F["Aprobar y publicar"]
    B -->|Se envía sin permiso| G["En revisión sin posibilidad de aprobar"]
    G --> H["Devolver con motivo"]
    H --> I["Corregir y guardar como borrador"]
    I --> A
```

**Recomendación original de la auditoría.** Mientras falte la autorización, ofrecer «Pedir permiso al encargado» y mantener la ficha editable. Si la decisión del propietario fue negativa, indicar el bloqueo y evitar el envío. El pedido por sí mismo nunca equivale a permiso. Cualquier cambio de la regla de envío requiere acuerdo de producto y del responsable de permisos.

Fuentes del recorrido en [Revisión](../../apps/web/revision/Revision.tsx), [controles de publicación](../../apps/api/inmorural_api/revision/faltantes.py) y [acciones del servidor](../../apps/api/inmorural_api/revision/rutas.py).

## 2. Cuándo una foto queda en la ficha

En una oferta abierta con borrador editable, el archivo se sube primero. Para incorporarlo hay que preparar la copia, autorizar, elegir y guardar el orden. La primera foto elegida es la portada. El permiso de una foto y la autorización de difusión de la ficha tienen alcances distintos.

```mermaid
flowchart TD
    A["Elegir JPG o PNG en Fotos"] --> B["Subida aceptada · Pendiente"]
    B --> C{"¿Se preparó la copia?"}
    C -->|Falló| D["Informar el error y volver a subir"]
    D --> A
    C -->|Sí| E["Lista · Falta permiso"]
    E --> F["El encargado registra la constancia"]
    F --> G["Autorizada · Disponible para usar"]
    G --> H["Usar y ordenar en el borrador"]
    H --> I["Guardar fotos"]
    I --> J{"¿Corresponden a la oferta y siguen autorizadas?"}
    J -->|Sí| K["Selección guardada · La primera es la portada"]
    J -->|No| L["El servidor rechaza la asociación"]
    L --> H
```

**Recomendación original de la auditoría.** Restringir la galería desde el origen a la oferta activa, mostrar el próximo paso para cada archivo y separar «Quitar de esta ficha» de «Revocar permiso». Al cancelar o cambiar de archivo, borrar la constancia anterior. No incorporar ni publicar automáticamente una foto subida.

Fuentes del recorrido en [Fotos](../../apps/web/fotos/Fotos.tsx), [estados de archivo](../../apps/web/fotos/datos.ts), [listado de agencia](../../apps/web/fotos/api.ts) y [reglas de asociación](../../apps/api/inmorural_api/fotos/asociar.py).

## Cómo verificar el cambio con el equipo

- Un vendedor guarda una ficha, la vuelve a abrir y explica qué falta para enviarla.
- Un encargado registra la constancia para la foto correcta. El vendedor selecciona la portada, guarda y vuelve a abrir para comprobar el resultado.
- Con datos completos, un vendedor que aún necesita permiso de difusión encuentra al responsable y conserva la ficha en borrador. Cuando el encargado registra el permiso, el vendedor la envía y el encargado verifica la versión a aprobar.
- El equipo de calidad comprueba que un rechazo explícito, una ubicación exacta sin permiso vigente o una foto ajena a la oferta jamás se resuelvan mediante un valor automático.
