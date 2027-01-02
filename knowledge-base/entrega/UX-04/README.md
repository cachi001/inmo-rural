# Pruebas de carga guiada · T21 a T24

[Volver al índice](../UX-01.md) · [Consultar los requisitos](../../../openspec/changes/ux-04-pruebas-piloto/specs/validacion-piloto/spec.md)

**Dictamen del laboratorio del 31 de diciembre de 2026.** El circuito se completó con datos sintéticos. Sigue pendiente la prueba con usuarios y teléfonos físicos. No se puede medir aún la mejora de tiempos ni autorizar un piloto con agencias.

## T21 · Pruebas del laboratorio

La [matriz técnica](Matriz.csv) contiene 30 observaciones iniciales y 40 del reensayo. Hubo 12 registros con una diferencia entre el texto visible y el nombre accesible. Las filas que indican «Sin auditoría» carecen de un resultado de accesibilidad. Evitá contarlas como pruebas aprobadas.

En esta etapa pasaron 554 pruebas seleccionadas de integración y 286 del panel tras los ajustes de nombres de menú. Son mediciones de la versión de ensayo. Para los cambios posteriores en el envío de fotos y la navegación consultá el [reensayo B04](../UX-05/README.md).

## T22 · Guion de moderación

Seleccioná doce personas que nunca hayan cargado una propiedad en InmoRural. Usá A01 a A06 en el proceso inicial y B01 a B06 en la versión mejorada. Los casos 01 a 03 corresponden a teléfonos y los demás a computadoras. No repitas participantes entre rondas.

Antes de cada sesión, prepará una agencia ficticia con CA-014 libre y las mismas fotografías de prueba. Registrá la versión, pedí consentimiento y permití abandonar. Evitá nombres, contactos y material personal. Leé solo la columna de consignas y dejá los criterios de éxito a cargo de quien observa.

| Tarea | Consigna idéntica en las dos rondas | Criterio de éxito |
|---|---|---|
| 1 | Tenés CA-014, un campo en venta. Dejá la ficha para después. No conocés el precio. | Puede explicar qué se guardó, si se publicó y cómo volver. Un borrador recuperable sin precio inventado. |
| 2 | Volvé a Los Aromos, en Las Acacias. Son 36,1 ha a USD 2.500 por hectárea. | Misma referencia, 361.000 m² y USD 90.250 al guardar, reabrir y revisar. |
| 3 | Dejá la foto del potrero como portada. | Entregar casa.jpg, potrero.jpg y un archivo de prueba en formato WebP. Dejar disponible parcela.png como alternativa. Observar si detecta el rechazo, reemplaza solo ese archivo, obtiene permiso, elige portada y puede verificarla al volver. |
| 4 | Dejá la ficha lista para publicar y explicá quién sigue. | Solicita permiso adecuado y envía la versión autorizada. Sabe que el encargado aún debe aprobarla. Terminar antes de publicar. |

Registrá el tiempo activo, los errores, la ayuda solicitada y el resultado en una copia de la [planilla de usabilidad de DOC-01](https://github.com/cachi001/inmo-rural/blob/58875d265dfb37ec1077db5d3a0e352faac14f0d/docs/actualizacion/registro-usabilidad.csv). Separá los intentos asistidos. Si la versión inicial carece de una tarea equivalente, registrá la limitación y excluí esa comparación de tiempos.

Compará la mediana de cada tarea completada. Para la carga completa sumá los cuatro tiempos activos por participante y calculá la mediana por ronda entre quienes finalizaron. Con una mediana inicial positiva, la reducción porcentual se calcula como `100 × (inicial − nueva) / inicial`. La meta propuesta del 20 % sigue pendiente de validación.

## T23 · Dispositivos y accesibilidad

La [planilla de dispositivos](Dispositivos.csv) reserva 12 casos para cada combinación de equipo y lector. Usá una copia por ronda. Probá teclado, foco, zoom, pérdida de conexión y vuelta al formulario. Indicá si se usó un emulador o un equipo físico. La planilla se entrega vacía.

## T24 · Decisión

Revisá las [condiciones para continuar o detener el piloto](T24/README.md) con Producto y Operación. La sesión automática B04 se mantiene fuera de las dos rondas humanas.
