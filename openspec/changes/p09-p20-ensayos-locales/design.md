## Context

> Registro de la etapa original. Consultá el [índice de UX-01](../../../knowledge-base/entrega/UX-01.md) para distinguir la versión integrada, los cambios en revisión y las tareas abiertas.

La rama local incorpora P04–P08 sobre 947162c. El plan no se publicó en ClickUp. Se conserva la entrega local independiente y las evidencias previas.

## Goals / Non-Goals

Usar PostgreSQL real y entornos descartables con datos inventados. Registrar las diferencias entre la candidata de laboratorio y el servicio instalado. No contactar personas, cambiar configuraciones públicas, altas, accesos, secretos o reglas de permisos.

## Decisions

Mantener pruebas reproducibles y evidencia agregada sin datos sensibles. Separar ensayo de restauración de autorización para reabrir. Mientras falte evidencia crítica, P20 sigue bloqueada. Reutilizar controles del repositorio y documentar las diferencias de entorno.

## Risks / Trade-offs

La lectura del código no demuestra acceso del proveedor, titularidad de los recursos, notificación humana ni equivalencia con el servidor. Consignar estos límites por tarea.

## Continuidad y duración en Compose local

Decision: no (no UI). El 01/01/2027 se retoman P12 y P20. La entrada puede permanecer si coinciden la imagen efectiva y la configuración. Solo se desvía el tráfico cuando las candidatas están sanas, con un trabajador de prueba sin tareas. El cambio de destinos debe ser reversible y conservar los controles de la entrada. La migración sigue siendo aditiva. Se miden ambos sentidos desde el equipo y el tiempo de cada grupo hasta completar su limpieza. Se conserva el límite del flujo de integración. EasyPanel queda fuera.

## Validación de P20 en GitHub Actions

Decision: no (no UI). El 01/01/2027 el usuario autorizó publicar el código y los insumos de validación en una rama nueva y abrir un PR en borrador hacia develop. La copia original conserva los documentos de trabajo. Contrastar el árbol del commit local con el de la integración temporal que prueba GitHub y verificar los ocho trabajos, incluidos ambos grupos de plataforma. La repetición de develop se identifica por separado. Sin fusión, despliegue ni intervención en EasyPanel.

## Revisión técnica de la candidata del PR 69

Decision: no (no UI). El 01/01/2027 se contrasta el PR con develop. Un acuse individual no puede ser una página de galería. Verificar la identidad del archivo y el tamaño original antes de sacar el intento de la cola. Una consulta incompleta deja el intento sin confirmar. Detener la galería ante cursores repetidos. En el relevo exigir la API lista y la portada útil tanto al entrar como al volver. Comprobar la restauración exacta de las rutas y repetir los ocho controles en GitHub. La revisión técnica no sustituye la aprobación de otro integrante. Sin fusión, despliegue ni cambios en EasyPanel.

## UI Mockups

### PR 69 · Ubicación exacta y total de referencia · revisión 1

- Design system revision: 7
- Decision: yes (2027-01-01, solo la aclaración de ubicación y el total de la vista previa)
- Mockups: [PR 69](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/ubicacion-precio.html) y [fuentes](mockups/README.md)
- Approval: approved (2027-01-01, by user)
- Preview: rendered (2027-01-01, [390](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/ubicacion-precio-390.png) y [1440](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/ubicacion-precio-1440.png))
- Visual verify: differences (2027-01-01, [Resultados de la comprobación](mockups/verify/README.md#ubicación-y-precio)). Ubicación exacta verificada en ambos tamaños con y sin llegada. El panel usa el mapa existente y se simularon los fondos del laboratorio. El precio cumplió la revisión 1, pero al verificar Datos apareció un aviso de superficie faltante aun con área válida. Véase la revisión 2.

### PR 69 · Aviso de precio por hectárea · revisión 2

- Design system revision: 7
- Decision: yes (2027-01-01, solo el aviso por debajo del centavo)
- Mockups: [Precio](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/precio.html) y [fuentes](mockups/README.md)
- Approval: approved (2027-01-01, by user)
- Preview: rendered (2027-01-01, [390](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/precio-390.png) y [1440](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/precio-1440.png))
- Visual verify: passed (2027-01-01, [Resultados de la comprobación](mockups/verify/README.md#aviso-de-precio)). Se inspeccionaron Datos y el resumen en 390 × 844 y 1440 × 900 con componentes del panel y datos ficticios. En 1 m² a USD 50/ha se mantiene el precio unitario sin pendientes falsos. En 2 m² se muestra USD 0,01. Al quitar la superficie se solicita solo la medida. Sin desbordes ni errores de consola o de solicitudes en los casos probados. No hubo pruebas en teléfonos físicos.

### P09 · Créditos

Para el reensayo del cargador, los servicios y la vuelta de versión del 31/12/2026, Decision: no (no UI). Se utilizan datos sintéticos, proyectos efímeros y sin cambios en los permisos reales. La aprobación siguiente corresponde a P09.

- Design system revision: 7
- Decision: yes (2026-12-31, solo la atribución de P09)
- Mockups: [Inicio](https://cortezalberto.github.io/inmorural-maquetas/creditos/index.html) y [Nosotros](https://cortezalberto.github.io/inmorural-maquetas/creditos/nosotros.html). [Fuentes](../../../knowledge-base/entrega/P09-P20/fuentes.md).
- Approval: approved (2026-12-31, by user)
- Preview: rendered (31/12/2026, [cuatro capturas](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/resumen.png))
- Visual verify: passed (31/12/2026, [Inicio y Nosotros en las dos medidas](mockups/verify/README.md), capturas)

Quienes visitan el sitio deben poder identificar la autoría de cada foto de muestra y las condiciones de la versión recortada. Añadir créditos antes del pie sin cambiar el contenido de las ofertas, mapas ni la navegación existente. Inicio usa dos fotos y Nosotros una. Revisar textos, foco, enlaces y saltos de línea a 390 × 844 y 1440 × 900 con los tonos y el espaciado aprobados. Se reutilizan los JPEG de ejemplo y el logotipo. Los demás ensayos no cambian la interfaz.

## Preparación de la revisión formal del PR 69

Decision: no (no UI). El 01/01/2027 se actualizó la descripción del PR y se marcó listo para revisión. Se conserva la versión probada. La [Guía de revisión](../../../knowledge-base/entrega/P09-P20/README.md#orden-de-revisión) distingue el dictamen independiente, la integración previa del contrato y la validación operativa. La preparación no implica fusión, nueva rama ni despliegue.

## Contrato de P20 y dependencia del PR 69

Decision: no (no UI). El 01/01/2027 se separaron OpenAPI y su cliente generado. Ambas ramas apuntan a develop, como requiere el proyecto. La rama del 69 registra como antecedente el commit del 70 y conserva el contenido probado en 874686c. La [Contrato e implementación](../../../knowledge-base/entrega/P09-P20/README.md#orden-de-revisión) distinguen la implementación de la dependencia. Al cambiar la base se debe volver a verificar. Sin fusión ni despliegue.
