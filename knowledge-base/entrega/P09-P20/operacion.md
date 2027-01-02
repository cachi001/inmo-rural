# P16 y P18 · Atención de incidentes de ensayo

[Resumen de P09 a P20](README.md) · [Cómo repetir los controles](repetir.md) · [Plantilla de incidentes en DOC-01](https://github.com/cachi001/inmo-rural/blob/58875d265dfb37ec1077db5d3a0e352faac14f0d/docs/actualizacion/incidentes.csv)

## Registro y guardia

Usá una copia de la planilla por ensayo. Identificá la agencia ficticia, la referencia y la versión. Anotá la hora, el paso afectado y el resultado que se esperaba. Omití teléfonos, identidades, imágenes privadas y credenciales. Registrá quién recibe el aviso, la respuesta y la comprobación de recuperación. La recepción local en el laboratorio no demuestra que una guardia real haya recibido una notificación.

## P16 · Respuesta a los avisos

### PocoEspacio

Propuesta solo para el laboratorio. Una única instancia ficticia y el volumen de ejemplo `/datos`. Se propone avisar tras cinco minutos por debajo de 10 % libre o sin una pareja válida de tamaño y disponibilidad. Validar el umbral, el volumen real y la fuente de métricas antes de adoptarla. Las [reglas de ejemplo](disco.yml) no se cargan en la aplicación. Comprobar crecimiento, detener cargas de ensayo si corresponde y gestionar capacidad. No borrar originales, registros, copias ni segmentos WAL por esta alerta. Comprobar de nuevo la disponibilidad, la cola y los respaldos antes de reanudar.

Las reglas se prueban con [series sintéticas](prueba-disco.yml). Al comprobar las dos alertas, distinguí un volumen lleno de una falta de medición. Los tiempos y umbrales pertenecen al ejemplo. La instalación de reglas en servidores queda fuera de este ensayo.

## P18 · Tareas en revisión

Si una tarea queda pendiente, conservá su referencia y comprobá si ya hubo un resultado antes de repetirla. Cuando falte la constancia de recepción de una foto, usá la consulta de estado. Evitá volver a enviarla a ciegas.

Ante una pérdida de acceso, una ubicación expuesta o una publicación inesperada, detené la prueba y registrá la incidencia sin difundir información privada. Acordá con la persona responsable cuándo retomar. Si una recuperación no demuestra consistencia y conciliación de bajas, mantené el servicio cerrado.

[Guía general de soporte de DOC-01](https://github.com/cachi001/inmo-rural/blob/58875d265dfb37ec1077db5d3a0e352faac14f0d/docs/actualizacion/soporte.md)
