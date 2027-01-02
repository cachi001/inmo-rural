## Context

> Registro de la etapa original. Consultá el [índice de UX-01](../../../knowledge-base/entrega/UX-01.md) para distinguir la versión integrada, los cambios en revisión y las tareas abiertas.

Reensayo de T23 de [UX-04](../../../knowledge-base/entrega/UX-04/README.md). El panel mostraba un error ante cualquier respuesta perdida y después actualizaba la galería. El guardado y la navegación tenían duraciones distintas sin aviso de espera al cambiar de pantalla.

## Goals / Non-Goals

Priorizar que una persona sin experiencia sepa si ya se recibió la imagen y cómo abrir la revisión. Evitar duplicados y nuevas escrituras al recuperar la navegación. No cambiar las condiciones de publicación ni habilitar un piloto.

## Decisions

- Extender la lectura E07_02 con consulta opcional por clave y revisión en cabeceras. El comando E07_01 confirmado identifica el archivo de la misma agencia, persona y revisión. Un cliente nuevo no debe interpretar un listado corriente como acuse. Sin exponer claves ni correlacionar por nombre, orden, tamaño o fecha.
- Verificar después de una respuesta incierta y al reintentar. Limitar la espera. Conservar la clave original y no reenviar automáticamente el archivo. El procesamiento y la autorización de cada imagen son posteriores a la recepción.
- Guardar la selección con control de versión. Solo abrir Revisión tras confirmar o si no hay cambios. Mostrar progreso, impedir dobles clics y recuperar una apertura demorada mediante lectura directa.
- Usar dos escenarios locales separados para facilitar una prueba moderada, sin identidades reales ni datos de producción.

```mermaid
flowchart TD
  U[Subir una foto] -->|Respuesta incierta| C[Consultar el mismo intento]
  U -->|Confirmada| F[Foto recibida]
  C -->|Confirmada| F
  C -->|Sin confirmar| T[Reintentar con la misma clave]
  T --> C
  F --> P[Procesamiento, permiso y selección]
  P --> G[Guardar cambios en el borrador]
  G -->|Confirmado| R[Abrir Revisión]
  G -->|Sin confirmar| D[Conservar selección y reintentar]
  R -->|Demora| L[Volver a abrir sin guardar otra vez]
```

## Risks / Trade-offs

Una desconexión puede impedir la consulta. Conservar el intento y distinguirlo de un rechazo de formato. Mantener el estado del equipo hasta resolver. Probar con el servicio anterior, con pérdidas repetidas y con la revisión lenta.

## UI Mockups

- Design system revision: 7
- Decision: yes (2026-12-31)
- Mockups: [revisión 1](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/index.html) y [Capturas de la propuesta](mockups/README.md#capturas-de-la-propuesta). Base UX-02 y UX-03, con el panel real y las imágenes locales.
- Approval: approved (2026-12-31, by user) · revisión 1 de Fotos y Revisión
- Preview: rendered (2026-12-31, [móvil](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/previews/resumen-movil.png) y [escritorio](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/previews/resumen-escritorio.png))
- Visual verify: differences (2026-12-31) · [Inspección de los cinco estados en dos tamaños](mockups/verify/README.md). Diferencias menores propias del panel, datos de prueba y controles nativos.

## Decisiones verificadas

El selector solo acepta archivos cuando el panel está listo para procesarlos. Una respuesta incierta inicia una lectura con plazo de 12 segundos. Si se pierde esa consulta, Reintentar vuelve a comprobar el mismo intento antes de retransmitir. La subida tiene un plazo de 45 segundos. Los permisos de cada imagen y la selección son decisiones separadas.

La navegación a Revisión comienza al confirmar el orden o si no hay cambios. Tras siete segundos se ofrece un enlace de lectura. La protección del editor se mantiene durante la escritura y deja de bloquear el enlace después de confirmarla. El [laboratorio de escritorio](../../../knowledge-base/entrega/UX-05/README.md) usa perfiles de prueba y una base efímera por sesión.

## Actualización de datos entre sesiones · B04

Decision: no (no UI). Se reutilizan los estados y controles de la revisión 1 aprobada. Se corrige la vigencia de los datos, sin modificar la API ni conceder permisos.

En una pestaña visible y conectada, volver a leer la ruta cada seis segundos mientras haya trabajo pendiente. Retomar al volver a la pestaña o recuperar la conexión. Evitar consultas simultáneas y pausar durante escrituras y conflictos. Mantener la actualización manual. La selección local de Fotos pertenece a la revisión y la validación de cada acción sigue en la API.

```mermaid
flowchart TD
    A[Foto en proceso o en espera de autorización] --> C{¿Consulta habilitada?}
    B[Pedido de difusión sin resolver] --> C
    C -->|Sí| D[Volver a leer la ruta con la sesión actual]
    C -->|No| E[Esperar a que se reanude la consulta]
    E --> C
    D --> F{¿Sigue pendiente?}
    F -->|Sí| G[Esperar el próximo intervalo]
    G --> C
    F -->|No| H[Mostrar el resultado y detener la consulta]
```

## Nombres visibles tras actualizar Fotos · B04

Decision: no (no UI). Se conserva la etiqueta original prevista en la revisión 1, sin nuevos elementos ni cambios en los controles.

La recepción confirmada asocia el nombre original al identificador del archivo, tanto para el primer envío como para la recuperación. En la primera solución, el listado de la API omitía los nombres. Una recarga completa del documento reiniciaba el estado del componente aunque la ficha fuera la misma.

En el primer ajuste, la galería conservaba en memoria la primera etiqueta confirmada para cada identificador. Se reiniciaba al cambiar de membresía o revisión. Al autorizar o reordenar una imagen se mantenían las etiquetas. La persistencia para nuevas subidas se describe a continuación.

El lanzador local reconoce las dos rutas del servidor de desarrollo, `/_next/hmr` y `/_next/webpack-hmr`. Deja pasar el inicio de la conexión, los mensajes binarios y los diagnósticos. Omite los avisos de recompilación que recargarían el documento durante el ensayo. Durante una prueba no se cambian los archivos de la aplicación. La actualización de datos de la ficha por la vía habitual sigue habilitada. Una recarga completa voluntaria o salir del editor descarta los nombres temporales.

## Reapertura de Fotos · B04

Decision: no (no UI). La etiqueta existente se completa desde la respuesta privada, sin cambiar los controles. Esta ampliación sustituye el límite de memoria de la primera solución para las nuevas subidas.

El panel envía el nombre base codificado en UTF-8 en un encabezado opcional de la subida. La API lo valida y lo registra con la membresía original en la misma transacción del archivo. La autorización puede cambiar el último actor y no altera la atribución del nombre. La API solo proyecta el nombre propio en la agencia correspondiente, salvo revocación. No se usa como clave, ruta, evidencia de autorización ni identificador de reintentos.

La migración 0025 es aditiva y admite filas anteriores sin nombre. Esas imágenes conservan la etiqueta corta. No se infieren nombres antiguos ni se modifica el almacenamiento de imágenes. El despliegue, las bases reales y el archivo del cambio quedan fuera de este ensayo local.

### Visibilidad del nombre al reabrir

```mermaid
flowchart TD
  A[Recargar o volver a abrir Fotos] --> B[Consultar imágenes disponibles en la agencia]
  B --> C{¿Nombre registrado y misma membresía de origen?}
  C -->|Sí| D{¿Foto revocada?}
  D -->|No| E[Devolver nombre privado e identificador]
  D -->|Sí| F[Omitir el nombre]
  C -->|No| F
  E --> G[Mostrar el nombre de cada miniatura por identificador]
  F --> H[Usar código corto si la foto sigue visible]
```

## UI Mockups · Referencias y estados · Revisión 2

- Design system revision: 7
- Decision: yes (2026-12-31)
- Mockups: [Borradores y Fotos](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/borradores-fotos.html). Fuentes locales de Cartera, Fotos, material UX-04 y recorrido comparativo de B04.
- Approval: approved (2026-12-31, by user) · revisión 2
- Preview: rendered (2026-12-31, [escritorio](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/previews/borradores-fotos-escritorio.png), [móvil](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/previews/borradores-fotos-movil.png))
- Visual verify: passed (2026-12-31). [Comparación y corrección de la hora de guardado](mockups/verify/README.md#borradores-y-estados-de-las-fotos--revisión-2).

Para vendedores que retoman borradores parecidos y eligen fotos. Mostrar primero la referencia del borrador y preservar el nombre o la descripción de tipo y operación. Evitar repetir el código en la línea de ubicación. Distinguir una foto recibida que espera permiso, una autorizada sin agregar y una guardada. Dejar claro que se puede revisar sin elegir fotos. Mantener rutas, permisos, carga y envío sin cambios. La maqueta agrupa extractos de dos pantallas y una variante vacía. Los controles de la maqueta son ilustrativos. No modifica la revisión 1.

### Estados de la foto en el borrador editable

```mermaid
flowchart TD
  A[Foto recibida] --> B[Procesando la copia]
  B -->|Procesamiento correcto| C[Esperando permiso]
  B -->|Error| X[No se pudo procesar]
  C -->|El encargado autoriza| D[Autorizada y sin agregar]
  D -->|Agregar a la ficha| E[Foto elegida · Falta guardar]
  E -->|Se confirma el guardado| F[Guardada en la ficha]
  F -->|Cambiar el orden| G[Posición sin guardar]
  G -->|Se confirma el guardado| F
  F -->|Quitar de la ficha| H[Se quitará al guardar]
  H -->|Se confirma el guardado| D
```

La portada es la primera foto elegida. El permiso de la imagen y el de difusión de la propiedad son decisiones independientes. El flujo representa imágenes vigentes de una ficha editable. Al alcanzar el máximo de 30 o en modo de solo lectura se omite la invitación a agregar.

## UI Mockups · Ajustes móviles de T23 · Revisión 3

- Design system revision: 7
- Decision: yes (2026-12-31)
- Mockups: [Selección, controles y envío](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/movil.html). Fuente local UX-04, ensayo móvil del 31 de diciembre, panel UX-05 revisión 2.
- Approval: approved (2026-12-31, by user) · revisión 3
- Preview: rendered (2026-12-31, [390 × 844](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/previews/movil-r3-movil.png), [1440 × 900](https://cortezalberto.github.io/inmorural-maquetas/carga/fotos/previews/movil-r3-escritorio.png)).
- Visual verify: passed (2026-12-31). [Capturas y comparación](mockups/verify/README.md#t23--revisión-3-en-celulares).

Para vendedores desde el celular. Localizar el borrador por nombre o código, conocer los resultados filtrados, tocar Guardar y salir o Editar con al menos 44 × 44 px, identificar y guardar las fotos elegidas y leer el resultado del envío. En móvil, conservar el avance a mano durante la edición en Fotos y Revisión. Respetar el espacio del navegador y el foco. La barra debe dejar accesible el último control. La confirmación se muestra tras el envío exitoso, sin repetirlo. Se mantienen la distribución de escritorio, el mapa actual con su alternativa textual y los permisos de la API.

### Controles y cambio de versión en T23

El filtro móvil usa el mismo orden para lectura, teclado y vista. Hasta que el navegador aplique ese orden, el buscador y los filtros de estado y tipo permanecen deshabilitados para que no se pierdan acciones durante el arranque. La cantidad de resultados se calcula con los filtros de texto y tipo dentro del estado elegido. La barra de Fotos y la de Revisión pertenecen a la ficha editable y dejan paso a la vista previa al terminar el formulario. En horizontal de poca altura se conserva el botón sin repetir la cantidad de fotos.

La confirmación recibe el foco tras un envío propio cuando llega el estado «en revisión». La versión de la oferta sigue reiniciando el formulario. La revisión conserva la intención de enfocar, sin escribir en el navegador ni cambiar los permisos. Entrar en una ficha ya enviada no mueve el foco.

#### Permiso registrado entre dos lecturas

```mermaid
flowchart TD
  A[El vendedor espera el permiso] --> B[Consultar oferta, revisión y ubicación]
  B --> C{Coinciden las versiones}
  C -->|Sí| D[Aplicar las comprobaciones de envío existentes]
  C -->|No| E[Impedir el envío]
  E --> F{Permiso registrado y primera discrepancia en el borrador del vendedor}
  F -->|Sí| G[Volver a leer una vez, sin guardar ni enviar]
  F -->|No| H[Ofrecer Reintentar]
  G --> I{Lectura coherente}
  I -->|Sí| D
  I -->|No| H
  D --> J{La API confirma datos y permiso}
  J -->|Sí| K[Mostrar Enviar a revisión]
  J -->|No| L[Mostrar los pendientes o el reintento]
```

El laboratorio local prepara la ruta de Ubicación para incluir el constructor de URL del worker de MapLibre antes de abrir las ventanas. No cambia el origen del mapa en la aplicación. La copia de prueba usa imágenes de mapa locales y no valida la disponibilidad del servicio real.
