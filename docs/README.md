# Documentación de InmoRural

**Edición del 2 de enero de 2027.** Consultá el [estado del proyecto](actualizacion/estado.md) o el [informe de situación en Word](actualizacion/Estado-de-InmoRural-2027-01-02.docx) para decidir qué falta antes del piloto.

## Recorrer las pantallas

[Abrir el índice de maquetas](https://cortezalberto.github.io/inmorural-maquetas/) desde el navegador. Usá datos ficticios. El sitio muestra 52 pantallas y estados con 120 capturas. Los cambios de perfil, el envío a revisión y las respuestas son simulaciones.

| Recorrido | Qué probar |
|---|---|
| [Catálogo](https://cortezalberto.github.io/inmorural-maquetas/#catalogo) | Buscar por zona, quitar un filtro, volver desde el mapa y consultar una ficha. |
| [Carga de propiedades](https://cortezalberto.github.io/inmorural-maquetas/#carga) | Empezar con la referencia CA-014, guardar y retomar el borrador. |
| [Fotos y revisión](https://cortezalberto.github.io/inmorural-maquetas/#fotos) | Comparar una imagen pendiente, una recibida y una que necesita autorización. |
| [Ubicación y precio](https://cortezalberto.github.io/inmorural-maquetas/#detalles) | Distinguir el punto privado de la ubicación visible e interpretar el aviso de importe mínimo. |
| [Respuestas comerciales](https://cortezalberto.github.io/inmorural-maquetas/#respuestas) | Comparar la copia correcta con el bloqueo de una propiedad modificada. |
| [Créditos de fotografías](https://cortezalberto.github.io/inmorural-maquetas/#creditos) | Identificar los autores y las licencias de las imágenes de muestra. |

## Qué versión estás consultando

`main` y `develop` coinciden en `947162c`. Siguen abiertos el [PR 70](https://github.com/cachi001/inmo-rural/pull/70) de contrato, el [PR 69](https://github.com/cachi001/inmo-rural/pull/69) de carga y operación y el [PR 71](https://github.com/cachi001/inmo-rural/pull/71) de catálogo. Los controles de integración se verificaron en cada versión. La revisión humana y la identificación de la versión instalada siguen pendientes.

## Documentos por tarea

| Necesito | Material para usar | Registro o referencia |
|---|---|---|
| Dar de alta y enviar una propiedad | [Guía del vendedor y el encargado](actualizacion/carga.md) | [Propuesta inicial de carga y estado actual](propuestas/flujo-carga-propiedad.md) |
| Revisar los resultados del proyecto | [Versiones y resultados por rama](actualizacion/versiones.md) | [Evidencia de GitHub](actualizacion/evidencia/controles-2027-01-02.json) |
| Organizar pruebas de usabilidad | [Protocolo y tareas T01–T24](actualizacion/usabilidad.md) | [Seguimiento editable](actualizacion/Seguimiento-T01-T24.csv) y [registro por sesión](actualizacion/registro-usabilidad.csv) |
| Preparar el piloto | [Plan de producción](actualizacion/produccion.md) | [Seguimiento de P01 a P30](actualizacion/Seguimiento-P01-P30.csv) |
| Atender un incidente | [Soporte y contingencia](actualizacion/soporte.md) | [Incidentes](actualizacion/incidentes.csv) y [servicios por verificar](actualizacion/servicios.csv) |
| Conciliar reservas y bajas | [Control de canales](operacion/canales.md) | [Registro manual vacío](operacion/registro-manual-en-blanco.csv) y [planilla por canal vacía](operacion/planilla-de-control-en-blanco.csv) |
| Entender la aplicación | [Manual técnico y funcional en Word](manual/Manual-Tecnico-y-Funcional-InmoRural.docx) | [Ocho capítulos en Markdown](manual/README.md) y [15 temas de la base de conocimiento](../knowledge-base/README.md) |
| Revisar la API, los datos y la navegación | [Inventario técnico](actualizacion/referencia.md) | [Operaciones](actualizacion/operaciones-api.csv), [migraciones](actualizacion/migraciones.csv) y [pantallas](actualizacion/pantallas.csv) |
| Preparar una copia de ensayo | [Infraestructura](../infra/README.md) y [pruebas](manual/07-plan-de-pruebas.md) | [Procedimiento de EasyPanel por verificar](../infra/easypanel.md) |

Las planillas CSV usan punto y coma y codificación UTF-8. Conservá las plantillas y trabajá sobre una copia por ensayo. No incluyas información personal en las observaciones.

## Alcance de esta edición

Los informes históricos y las capturas de laboratorio se conservan por separado. Para revisar las decisiones y los resultados, consultá las [versiones contrastadas](actualizacion/versiones.md), el [estado de las pruebas con personas](actualizacion/usabilidad.md) y el [plan de producción](actualizacion/produccion.md). Las fechas originales de ensayos y decisiones se mantienen.

La [propuesta de dominio por inmobiliaria](propuestas/dominio-propio-por-inmobiliaria.md) también está disponible [en Word](propuestas/Propuesta-dominio-propio-por-inmobiliaria.docx). Sigue pendiente de decisión. [Volver al proyecto](../README.md).
